# Official evaluation | BM25 versus hybrid retrieval

Both arms completed 25/25 on the i7-11390H, CPU-only, using the owner-confirmed dataset and the same pinned Granite 4.1 3B Q4_K_M, llama.cpp runtime, source PDF and application settings. BM25 ran first, then BM25 + BGE-small-en-v1.5 + reciprocal rank fusion. Retrieval mode was the only intentional change. The AI-assisted question draft was reviewed and supplied by the owner; references were independently verified against the PDF without the evaluated model, then approved by the owner. The [review and limitations](OFFICIAL_REFERENCE_REVIEW.md) are retained. Dataset SHA-256: `2dc44d619ee14f858ec6fe70a4f6e204db00616abbe04d7cda84c2bd9dda22f1`.

The run started at 21:25:17 IST on 27 December 2026 and finished at about 22:04:02 IST. The [deadline snapshot](DEADLINE_STATUS.md) records why there was no complete paired comparison at 22:00 IST.

## Results

| Metric | BM25 | Hybrid |
| --- | ---: | ---: |
| Correct, all cases | 9/25 (36%) | 12/25 (48%) |
| Correct, easy | 3/10 | 4/10 |
| Correct, hard | 1/10 | 3/10 |
| Correct abstentions | 5/5 | 5/5 |
| False abstentions on answerable cases | 15/20 | 11/20 |
| Responses with a wrong or unsupported factual claim visible to user | 0/25 (0%) | 1/25 (4%) |
| Supportive citations out of citations displayed | 5/10 (50.0%) | 7/16 (43.8%) |
| Mean response time, all 25 | 48.57 s | 40.23 s |
| Chat process peak working set | 4.07 GiB | 4.21 GiB |
| Embedding process peak working set | Not used | 92.1 MiB |
| Startup to local model readiness, excluding index preparation | 11.77 s | 6.37 s |

Hybrid gained 3 correct cases (+12 percentage points): **E06, H02 and H09**. No BM25-correct case became incorrect. Hybrid also reduced mean latency by 8.34 s (17.2%) in this sequential single run. It added six displayed citations, but only two additional supportive citations, and delivered a wrong-scope answer that BM25 had suppressed. **Hybrid answered more questions correctly, but neither configuration is reliable enough for unattended academic advice.** No causal latency claim is made beyond this pair: run order was not counterbalanced, and timing may vary with cache state or host load.

Timing includes retrieval, inference and validation; excludes startup, index construction and human grading. Memory is the peak working set of each model process separately (not total application or host memory and not a simultaneous combined peak). Per-case grading is based on what the user saw. A response is correct if it covers the question's requested facts, or explicitly abstains for an unanswerable case. Citation scores are independent: a genuine quote must support the requested claim under the correct regulation and scope. Unsupported-claim counts are per response; a wrong-scope sourced claim counts even if its quote is authentic. Suppressed raw drafts are diagnostic evidence, not counted as user-visible hallucinations. Zero displayed unsupported claims in BM25 does not imply safe raw generation or strong accuracy.

Graded sheets: [BM25](evaluation-official/baseline.csv), [hybrid](evaluation-official/hybrid.csv), [summary](evaluation-official/summary.csv). Preserved logs: [BM25 JSONL](../../evaluation/results/official-20261227-212517-638/baseline.jsonl), [hybrid JSONL](../../evaluation/results/official-20261227-212517-638/hybrid.jsonl), [run metadata](../../evaluation/results/official-20261227-212517-638/run-info.json).

## Three worst failures and proposed fixes

1. **E01 — hybrid answered 120 credits for the regular B.Tech programme.** The cited line is genuine, but p. 20 governs lateral entry; p. 6 requires 160 for regular entry. The second quote gave nominal programme duration, not the credit count. BM25's raw draft also chose 120 but was suppressed. This is the highest-priority failure because hybrid displayed a wrong degree-completion requirement. **Proposed:** retain section and programme-scope metadata and reject evidence from a conflicting entry scheme; add a regular-versus-lateral regression case.
2. **H01 — both raw drafts said a student with CGPA 4.8 qualifies.** Page 6 independently requires CGPA at least 5 as well as all credits. Both displayed answers abstained, so neither gave incorrect eligibility advice to the user, but the underlying reasoning reversed a consequential decision. **Proposed:** evaluate the conjunction of credits and CGPA deterministically from a verified rule, and test the boundary (4.8 versus 5.0); keep abstention for unknown conditions.
3. **H10 — neither arm answered the Phase-II project evaluation breakdown.** BM25 returned malformed JSON and its draft put the road show and eligible project activity on the external side. Hybrid's draft imported mid-semester exams and mini-project evidence. Pages 11–12 specify 40 internal marks (20 supervisor, 10 road show, 10 eligible project activity) and 60 external. **Proposed:** index table rows with their section and phase headers, retrieve the table as a unit, and validate that the internal subcomponents sum to 40 before rendering the structured answer.

These are follow-up proposals only. The architecture, prompts, model and retrieval configuration used in this run were not changed.
