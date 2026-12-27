# Engineering Log

## Final submission packaging

The owner accepted the official results as measured, not either milestone, and requested local packaging only. Replaced the README with the reviewer-oriented setup, implementation, results, artifact index and limitations. Checked all 43 README-relative links and fragments, 18 submission index links and eight official report links; cross-checked the approved dataset, 50 recorded responses, row-level grades, latency, working-set sidecars and 25 shortlist scores. Decoded the three-minute MP4 and checked both official scores on the readable one-page note. No application, benchmark or model was rerun or changed. No Core 7 or OS-network-disabled evidence was received. Local commit only; publication and both milestone acceptances are pending.

## 2026-12-27 22:04 IST - official pair completed

The unchanged paired runner exited 0. Both arms recorded 25 cases on the same host with matching approved dataset, source, model and runtime hashes. Graded displayed answers and their individual citations separately; independently matched all 26 displayed quotes to their physical PDF pages. BM25 9/25 correct, 48.57 s mean; hybrid 12/25, 40.23 s mean. Exported the two scored CSVs, summary and three-failure analysis. Completed after 22:00 IST; preserved the deadline snapshot and the raw outputs. No architecture change, push or milestone acceptance.

## 2026-12-27 21:25 IST - approved official pair started

The owner approved all 25 references, physical pages, and 10/10/5 categories. Copied the reviewed bytes to the read-only official dataset and ran the paired benchmark script without architecture or configuration changes. The dated run snapshot matches approved SHA-256 2dc44d619ee14f858ec6fe70a4f6e204db00616abbe04d7cda84c2bd9dda22f1. Preserved the AI-assisted draft and owner-review disclosure plus the documented limitations. BM25 starts first; hybrid follows using the same frozen snapshot and host.

## 2026-12-27 - official reference review prepared

Recorded provenance: AI-assisted draft reviewed and supplied by the owner. Verified references from the original 263 physical PDF pages using Poppler extraction and rendered table spot checks, without model inference. Checked absence candidates across all pages, and compared question intent with the four pilot cases. Draft and review are pending reference confirmation; no dataset freeze or benchmark execution occurred.

## 2026-12-27 - university rubric approved

The owner approved the existing scoring rubric and limitations. Finalized the shortlist status with scores, order, evidence, and ties unchanged. The evaluation message contained a question placeholder only; no official file was created and neither arm ran. The user requires direct PDF reference verification without the evaluated model and approval of the references before freezing.

## 2026-12-27 (deadline preparation) — frozen application; parallel packaging

- Switched priority to the 22:00 IST submission deadline and started preparation at approximately 20:53 IST. No changes to the deployed model, runtime, application, prompt, retrievers, eligibility rules or previous pilot evidence. Milestone 1 is not accepted.
- Added paired benchmark preflight and freeze, grading and export tools. A synthetic structure-only fixture outside the submission verified 10/10/5 validation and CSV metric round trip; the four-question pilot is correctly rejected by the official preflight. No fixture or software-generated case was used for official inference. Official dataset still pending.
- Verified the running local UI with an Edge browser configured with a rejecting external proxy and implicit loopback bypass. The degree query returned cited JNTUH on physical PDF page 6; attendance 65% with condonation unknown returned unknown and page 7. Assembled the captured screens into a narrated H.264/AAC pitch (180.02 seconds, ffprobe). Network remained available to the machine; the strict offline verifier refused the connected Ethernet configuration, as intended. Second-device and OS-network-disabled runs still need a test device or hands-on disconnect.
- Collected 25 campus-specific entries from the dated UGC State (Private) list and scored a provisional shortlist against NIRF 2025. NIRF direct fetch gave HTTP 403; used a public transcription plus primary-source and institutional spot checks for the leaders. Recorded rubric, rank bands, missing evidence, coverage, ties, and approval status.
- Prepared submission index, published no files externally, and left the official comparison/failure analysis explicitly incomplete. Visually verified one A4 page for the PDF note; verified 25 unique institution rows, two unscored 25-slot grading sheets and three passing application unit tests.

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
