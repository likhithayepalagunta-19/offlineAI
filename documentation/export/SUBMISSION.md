# Submission index | 27 December 2026

Both milestones are **pending acceptance**. The owner accepted the official benchmark results as measured, not either milestone. Research and submission preparation overlapped as authorized. No repository was pushed or published. The full evaluation finished after 22:00 IST; see the [deadline snapshot](DEADLINE_STATUS.md).

| Requirement | Evidence | State |
| --- | --- | --- |
| Part A: local model, public 40+ page source, evidence | [README](../../README.md), [qualification](M1_QUALIFICATION.md) | Verified on i7 with local loopback; Granite 4.1 3B, 263-page PDF, cited page-6 answer. |
| Network-disabled repeat and Core 7 check | [second-device and offline procedure](SECOND_DEVICE.md) | Open: Ethernet was active; no evidence from the second laptop. Browser demo used a rejecting external proxy, which does not prove server isolation. |
| Part B: 25 paired cases, answers, scores, metrics, single-variable comparison | [Official comparison](OFFICIAL_EVALUATION.md), [BM25 grades](evaluation-official/baseline.csv), [hybrid grades](evaluation-official/hybrid.csv), [summary](evaluation-official/summary.csv) | Runner validated structurally. Owner approved the [verified references](OFFICIAL_REFERENCE_REVIEW.md); both arms completed and were graded after the deadline. BM25 9/25, hybrid 12/25; no claim of readiness for unattended use. |
| Part B: three worst failures and fixes | [Official three worst failures](OFFICIAL_EVALUATION.md#three-worst-failures-and-proposed-fixes) | Complete. Pilot notes remain archived separately. |
| Part C: 25 private universities, scoring, top five | [scoring sheet](university-scoring.csv), [method and top five](RESEARCH.md) | Final 25-university shortlist under the owner-approved rubric. UGC snapshot, source access, coverage and tie limitations remain documented. |
| Part D: three-minute demo and privacy pitch | [demo video](demo-pitch.mp4), [transcript](DEMO_SCRIPT.md) | Recorded from the running local UI, narrated, and checked at 180 seconds. |
| One-page project note | [one-page PDF](project-note.pdf), [editable note](PROJECT_NOTE.md) | Available; distinguishes measured elapsed time and pilot results from official results. |
| Setup within ten minutes | [qualification](M1_QUALIFICATION.md), [second-device procedure](SECOND_DEVICE.md) | 6 min 41 s measured on i7; not independently measured on Core 7. |
| GitHub submission and milestone approvals | Local Git commits | Publication blocked until explicitly approved; final submission not accepted. |

## Final approval checklist

- [x] Comprehensive README and direct artifact links checked, including local Markdown fragments.
- [x] Graded 25 cases per configuration; frozen inputs, raw results, grades, latency and memory sidecars cross-checked without rerunning the application.
- [x] Comparison and three failure analyses included; AI-assisted question provenance and deadline overrun preserved.
- [x] Approved 25-university scoring sheet, rubric and shortlist explanations included.
- [x] Demo audio and video decode successfully (180.02 s); one-page PDF is readable and reports both official scores.
- [ ] OS-network-disabled verification evidence received.
- [ ] Core 7 150U second-device verification evidence received.
- [ ] Milestone 1 acceptance.
- [ ] Milestone 2 acceptance.
- [ ] Explicit approval to push or publish.
