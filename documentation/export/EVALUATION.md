# Evaluation Protocol

## Dataset

- 10 easy questions.
- 10 hard questions.
- 5 questions not answerable from the document.
- User-authored questions and reference answers.
- Expected page or passage evidence where applicable.

Freeze the dataset before the baseline run.

## Per-question evidence

Record:

- Question ID and category.
- Question and expected answer.
- Expected supporting pages.
- Model answer and retrieved citations.
- Answer correctness.
- Citation correctness.
- Unsupported or fabricated claims.
- Response latency.
- Failure notes.

## Aggregate metrics

- Accuracy = correct answers / 25.
- Hallucination rate = responses containing unsupported
  factual claims / 25.
- Citation accuracy = valid citations / citations evaluated.
- Average response time = total response time / 25.
- Memory usage = measured peak memory footprint,
  with idle and workload measurements documented.
- Unanswerable-question accuracy = correct abstentions / 5.

Report counts as well as percentages.
Define whether response timing includes retrieval and inference.
Record cold start separately from warmed-up response latency.

## Experiment

Run A: baseline configuration.
Run B: change exactly one variable.

Keep hardware, document, model settings and evaluation
conditions unchanged except for the selected variable.

Record the model identifier, version, document hash,
retrieval settings and test environment.

Do not choose or report performance targets as actual results.

## Run procedure

The separate [pilot set](../../evaluation/pilot/cases.json) is for technical qualification only. Do not merge it into the official set. The project owner supplies a JSON array containing unique id, category, question, expected and pages fields. Use null and an empty pages array for an unanswerable case. Record and retain the SHA-256 before either run.

For owner-supplied questions, verify each proposed answer and its physical PDF pages directly against the source without using the model under evaluation. Record no answer and no pages for a verified unanswerable case. Present all 25 references for owner confirmation before treating the set as official. Save the confirmed set as evaluation/questions/official.json. Use the same plugged-in i7 host for both arms, and close any other local assistant instance first. The single command validates the counts and references, copies the input bytes to a dated results folder, checks the SHA-256 before each arm, and runs BM25 followed by hybrid. The only experimental factor is retrieval configuration.

    powershell -NoProfile -ExecutionPolicy Bypass -File scripts/benchmark.ps1 -CheckOnly
    powershell -NoProfile -ExecutionPolicy Bypass -File scripts/benchmark.ps1

The check-only command does not start inference. Fifty responses at the pilot mean of 64.7 seconds would take about 54 minutes before grading; official timing may differ. Do not change model, context, prompts, hardware, corpus, thresholds or token settings to meet a deadline.

To create grading CSVs after a completed or interrupted pair, point the exporter at the dated run folder and a new output folder:

    .venv/Scripts/python.exe evaluation/export_scores.py --run evaluation/results/official-<timestamp> --output evaluation/results/grades-<timestamp>

Output paths must be new. Each JSONL keeps the returned result and raw model content for every case, including failures. Cold model startup and process working sets are recorded separately in the memory sidecar. Process peaks are not simultaneous system RAM measurements. Per-question seconds include retrieval, inference and evidence validation but not index creation. Use the same hardware, pinned model/configuration and power conditions; record them before running.

Grade the user-visible answers against the frozen reference, checking each quote against its PDF page and assessing whether it supports the claim. A string-matching quote is not proof that it entails the answer. Record failures, including malformed output and false abstentions, in the evaluation sheet. Do not put pilot diagnostics in the official sheet.

After grading both generated CSVs, keep the original JSONL unchanged and point the exporter at the reviewed CSV folder with `--review`. Fill correctness and hallucination as 0 or 1, and fill the two citation counts, using 0 and 0 when no citations were displayed. The exporter verifies the match to recorded IDs and displayed citation counts, then produces aggregate accuracy, hallucination, citation accuracy and correct-abstention rates. Read the sidecars for per-process peak memory and distinguish them from total system memory.
