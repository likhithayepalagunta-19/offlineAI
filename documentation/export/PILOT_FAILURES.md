# Pilot failure analysis — not official benchmark results

Official failure ranking is blocked until both owner-authored runs are complete and their answers and citations are graded. The following observations use only preserved pilot and smoke artifacts; the proposals are for a future iteration, not changes to this submission.

| Observed failure | Evidence and impact | Proposed next step |
| --- | --- | --- |
| Attendance answer abstained on an answerable question | Granite P03: the retrieved context included page 7 but the raw structured output did not close within the generation budget. The app returned unsupported instead of a potentially misleading academic answer. | Ask for a shorter structured decision and cite only the necessary clauses. Measure malformed output before considering a budget adjustment. |
| Hybrid smoke test abstained on an answerable language question | The hybrid UI returned unsupported for the language-of-instruction prompt in 59.4 seconds. The separate BM25 pilot returned English for that question. Hybrid smoke did not retain raw generation, so its cause is not established. | In a later debugging run inspect both retrieval rank lists, fused passages and unmodified model response. Separate missing evidence from generation and validation failures before tuning. |
| Answer included a citation that did not help prove it | Granite P01 answered English and cited useful page-5 evidence, but also provided an unrelated exact excerpt from page 133. Exact text validation did not guarantee relevance. | Require the fewest passages needed and review claim-to-quote entailment; continue distinct accuracy and citation scoring. |
