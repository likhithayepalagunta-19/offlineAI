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

From the checkout, after verification of the model and assets:

    powershell -ExecutionPolicy Bypass -File scripts/start.ps1 -Official -Dataset evaluation/questions/official.json -Output evaluation/results/baseline.jsonl
    powershell -ExecutionPolicy Bypass -File scripts/start.ps1 -Official -Hybrid -Dataset evaluation/questions/official.json -Output evaluation/results/hybrid.jsonl

Output paths must be new. Each JSONL keeps the returned result and raw model content for every case, including failures. Cold model startup and process working sets are recorded separately in the memory sidecar. Process peaks are not simultaneous system RAM measurements. Per-question seconds include retrieval, inference and evidence validation but not index creation. Use the same hardware, pinned model/configuration and power conditions; record them before running.

Grade the user-visible answers against the frozen reference, checking each quote against its PDF page and assessing whether it supports the claim. A string-matching quote is not proof that it entails the answer. Record failures, including malformed output and false abstentions, in the evaluation sheet. Do not put pilot diagnostics in the official sheet.
