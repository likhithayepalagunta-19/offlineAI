# Engineering Log

## 2026-12-27 — Pilot selection and review evidence

Ran the four-case pilot with `scripts/start.ps1 -Model <candidate> -Dataset evaluation/pilot/cases.json -Output <new JSONL>`. Selected Granite 4.1 3B: two of three supported cases correct and the absent fact correctly abstained. Qwen and SmolLM3 abstained on all four; raw evidence, output-limit and quote-validation failures are retained. See the export qualification report for latency, memory and citation scores. Added ephemeral per-launch authentication for llama.cpp loopback endpoints. The final three-model comparison did not use any official evaluation questions.

Ran setup and authenticated launches in alternate checkout paths, including a cached-assets hybrid launch and a fully fresh baseline install. Hybrid built 518 384-dimensional vectors and exercised the UI, source, navigator and QA endpoints; its answerable smoke query was a false abstention. The clean baseline finished setup and its first cited answer in 401.4 seconds combined. An initial instrumentation attempt redirected Windows PowerShell native stderr and prematurely stopped setup; the direct run succeeded. Separate network-disabled and Core 7 laptop runs are still outstanding. The official evaluation, failure sheet and acceptance gate are blocked; no Milestone 2 work started.

## 2026-12-27 — Source and implementation checks

Downloaded and hashed GRIET GR24 and the pinned llama.cpp CPU runtime. Inspected extracted regulation and curriculum text. The index contains 518 passages across all 263 PDF pages and passes SQLite integrity_check. Installed Python 3.12.16 and locked dependencies under the checkout; switched from PyMuPDF to the smaller pypdf wheel after a download stalled. Resolved an incomplete/overlapping SmolLM3 download by fetching to a separate temporary filename and verifying the manifest hash before replacement.

Implemented baseline, hybrid retrieval, GGUF CPU runtime, evidence checking, the localhost interface, attendance rules and a pilot/evaluation runner. Three targeted unit tests and the offline lockfile check passed. A Qwen startup and the web root HTTP 200 were observed on the i7 host. Early pilot failures are preserved; the final comparison and external-network-disabled check are not yet complete. No repository publication or Part C/D work.
## 2026-12-27 — Milestone 1 kickoff

Read governance, task register, README and export documentation. Recorded approved CPU-first architecture, relocatable workspace, pilot separation, acceptance criteria and owner-authored evaluation dependency. Document and model qualification are next; there are no benchmark results yet.
## Initial Setup

Task: Establish the project foundation for offlineAI.

Decision: Divide delivery into two review milestones.

Milestone 1 covers local AI engineering and evaluation.
Milestone 2 covers university research, the pitch and submission.

Reason: Verify technical feasibility and honest benchmark
evidence before preparing the final product pitch.

No model, framework or document has been selected yet.
No benchmark results exist yet.
