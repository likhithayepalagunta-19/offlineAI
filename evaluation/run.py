"""Record every case verbatim against a running local inference server."""

import argparse
import asyncio
import hashlib
import json
import os
import time
from collections import Counter
from pathlib import Path

from offline_ai.answers import answer_question
from offline_ai.ingest import ROOT, SOURCE_HASH
from offline_ai.inference import complete
from offline_ai.web import app, lifespan


async def prepare_index():
    async with lifespan(app):
        pass


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("dataset", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--model", required=True)
    parser.add_argument("--hybrid", action="store_true")
    parser.add_argument("--official", action="store_true")
    args = parser.parse_args()
    if not args.output.resolve().is_relative_to(ROOT):
        parser.error("Evaluation output must stay inside the project workspace.")
    raw = args.dataset.read_bytes()
    cases = json.loads(raw)
    if args.official and Counter(case["category"] for case in cases) != {
        "easy": 10, "hard": 10, "unanswerable": 5,
    }:
        parser.error("Official evaluation requires 10 easy, 10 hard and 5 unanswerable cases.")
    if len({case["id"] for case in cases}) != len(cases):
        parser.error("Question IDs must be unique.")
    asyncio.run(prepare_index())
    assets = json.loads((ROOT / "configs/assets.json").read_text(encoding="utf-8"))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as output:
        def record(row):
            output.write(json.dumps(row, ensure_ascii=False) + "\n")
            output.flush()

        record({
            "dataset_sha256": hashlib.sha256(raw).hexdigest(),
            "source_sha256": SOURCE_HASH,
            "model": args.model,
            "model_sha256": assets[args.model]["sha256"],
            "runtime_sha256": assets["llama"]["sha256"],
            "encoder_sha256": assets["bge"]["sha256"] if args.hybrid else None,
            "retrieval": "hybrid" if args.hybrid else "bm25",
            "host": os.environ.get("COMPUTERNAME"),
        })
        for case in cases:
            raw_responses = []

            def generate(messages):
                raw_response = complete(messages)
                raw_responses.append(raw_response)
                return raw_response

            start = time.perf_counter()
            try:
                result = answer_question(case["question"], args.hybrid, generate)
            except Exception as error:
                result = {"status": "error", "error": f"{type(error).__name__}: {error}"}
            record({
                "case": case, "result": result, "raw_responses": raw_responses,
                "seconds": time.perf_counter() - start,
            })


if __name__ == "__main__":
    main()
