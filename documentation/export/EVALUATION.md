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
