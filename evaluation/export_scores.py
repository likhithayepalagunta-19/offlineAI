"""Export review-ready CSVs from the frozen inputs and unmodified run records."""

import argparse
import csv
import hashlib
import json
import statistics
from pathlib import Path


def write_rows(path, rows):
    with path.open("x", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerows(rows)


def spreadsheet_text(value):
    # Imported model text must never be executed as a spreadsheet formula.
    if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + value
    return value


def read_arm(path, digest, retrieval, cases):
    if not path.exists():
        return {}
    records = path.read_text(encoding="utf-8").splitlines()
    metadata = json.loads(records[0])
    if (
        metadata["dataset_sha256"].lower() != digest
        or metadata["retrieval"] != retrieval
        or metadata["model"] != "granite"
    ):
        raise ValueError(f"Unexpected provenance in {path}")
    rows = [json.loads(line) for line in records[1:]]
    indexed = {}
    for row in rows:
        case = row["case"]
        if case["id"] in indexed or cases.get(case["id"]) != case:
            raise ValueError(f"Duplicate or mismatched case in {path}: {case['id']}")
        indexed[case["id"]] = row
    return indexed


def grade_arm(path, results):
    if len(results) != 25:
        raise ValueError(f"Cannot score incomplete arm: {path}")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        grades = list(csv.DictReader(stream))
    sheet_ids = {spreadsheet_text(case_id): case_id for case_id in results}
    if len(grades) != 25 or {row["id"] for row in grades} != sheet_ids.keys():
        raise ValueError(f"Grades do not match the frozen case IDs: {path}")
    correct = hallucinations = correct_citations = citations = correct_abstentions = 0
    for grade in grades:
        record = results[sheet_ids[grade["id"]]]
        result = record["result"]
        expected_citations = len(result.get("evidence", []))
        is_correct = int(grade["correct 0/1"])
        has_hallucination = int(grade["hallucination 0/1"])
        valid = int(grade["correct citations"])
        evaluated = int(grade["evaluated citations"])
        if (
            is_correct not in (0, 1) or has_hallucination not in (0, 1)
            or evaluated != expected_citations or not 0 <= valid <= evaluated
            or (result["status"] == "error" and is_correct)
        ):
            raise ValueError(f"Invalid or incomplete grading for {grade['id']}")
        correct += is_correct
        hallucinations += has_hallucination
        correct_citations += valid
        citations += evaluated
        if result["status"] == "unsupported" and record["case"]["category"] == "unanswerable":
            correct_abstentions += is_correct
    return [
        f"{correct}/25 ({correct / 25:.1%})",
        f"{hallucinations}/25 ({hallucinations / 25:.1%})",
        f"{correct_citations}/{citations} ({correct_citations / citations:.1%})" if citations else "N/A (0 citations)",
        f"{correct_abstentions}/5 ({correct_abstentions / 5:.1%})",
    ], {sheet_ids[row["id"]]: row for row in grades}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, help="Folder created by the official benchmark")
    parser.add_argument("--review", type=Path, help="Folder with manually graded baseline.csv and hybrid.csv")
    parser.add_argument("--output", type=Path, required=True, help="New directory for CSVs")
    args = parser.parse_args()
    if args.review and not args.run:
        parser.error("--review requires the original --run folder")
    root = Path(__file__).resolve().parents[1]
    if not args.output.resolve().is_relative_to(root):
        parser.error("Output must stay inside the project workspace")
    digest = ""
    cases = [
        {"id": "", "category": group, "question": "", "expected": "", "pages": []}
        for group, count in (("easy", 10), ("hard", 10), ("unanswerable", 5))
        for _ in range(count)
    ]
    if args.run:
        raw = (args.run / "frozen-questions.json").read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        cases = json.loads(raw)
    by_id = {case["id"]: case for case in cases}
    args.output.mkdir(parents=True, exist_ok=False)
    summary = [["arm", "state", "recorded", "mean recorded seconds", "chat peak bytes",
                "encoder peak bytes", "accuracy", "hallucination rate", "citation accuracy",
                "correct abstentions", "dataset sha256"]]
    for arm, retrieval in (("baseline", "bm25"), ("hybrid", "hybrid")):
        results = read_arm(args.run / f"{arm}.jsonl", digest, retrieval, by_id) if args.run else {}
        memory = {}
        if args.run:
            sidecar = args.run / f"{arm}.jsonl.memory.json"
            if sidecar.exists():
                memory = json.loads(sidecar.read_text(encoding="utf-8-sig"))
        state = "Pending owner dataset" if not args.run else (
            "Ready for grading" if len(results) == 25 else "Incomplete; not scored"
        )
        scores = ["Not scored"] * 4
        reviewed = {}
        if args.review:
            scores, reviewed = grade_arm(args.review / f"{arm}.csv", results)
            state = "Owner-set results graded"
        summary.append([
            arm, state, len(results),
            statistics.mean(row["seconds"] for row in results.values()) if results else "",
            memory.get("chatPeakWorkingSetBytes", ""), memory.get("encoderPeakWorkingSetBytes", ""),
            *scores, digest
        ])
        sheet = [["slot", "id", "category", "question", "reference", "reference PDF pages",
                  "status", "returned answer", "citation pages and quotes", "error", "seconds",
                  "correct 0/1", "hallucination 0/1", "correct citations", "evaluated citations", "notes"]]
        for slot, case in enumerate(cases, 1):
            row = results.get(case["id"], {})
            result = row.get("result", {})
            grade = reviewed.get(case["id"], {})
            evidence = " | ".join(f"p. {cite['page']}: {cite['quote']}" for cite in result.get("evidence", []))
            sheet.append([
                slot, case["id"], case["category"], case["question"],
                case["expected"] if case["expected"] is not None else "Unanswerable",
                ", ".join(map(str, case["pages"])), result.get("status", "Not run"),
                result.get("answer", ""), evidence, result.get("error", ""), row.get("seconds", ""),
                *(grade.get(field, "") for field in sheet[0][-5:]),
            ])
        write_rows(args.output / f"{arm}.csv", ([spreadsheet_text(v) for v in row] for row in sheet))
    write_rows(args.output / "summary.csv", summary)


if __name__ == "__main__":
    main()
