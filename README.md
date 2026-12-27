# offlineAI

**A Windows CPU-first assistant for finding and checking academic regulations.** Ask a question about the GRIET GR24 B.Tech CSE (AI & ML) regulations and syllabus, then inspect the physical PDF pages and excerpts behind the answer. If the model cannot produce acceptable evidence, the app reports that it found insufficient evidence. The separate Academic Eligibility Navigator applies the published semester attendance rules; it does not determine complete exam or degree eligibility.

This is an assignment prototype, **not a substitute for academic advice**. Both official benchmarks are complete and accepted as measured. Neither milestone has been accepted, and the repository has not been pushed or published.

[Demo video](documentation/export/demo-pitch.mp4) · [One-page project note](documentation/export/project-note.pdf) · [Submission checklist](documentation/export/SUBMISSION.md)

## Deliverables

| Part | What to review |
| --- | --- |
| A — Local assistant | [Assignment requirements](documentation/export/REQUIREMENTS.md), [first-install and model qualification evidence](documentation/export/M1_QUALIFICATION.md), [second-device and network-off procedure](documentation/export/SECOND_DEVICE.md) |
| B — Official evaluation | [BM25 grades CSV](documentation/export/evaluation-official/baseline.csv), [hybrid grades CSV](documentation/export/evaluation-official/hybrid.csv), [summary CSV](documentation/export/evaluation-official/summary.csv), [benchmark comparison](documentation/export/OFFICIAL_EVALUATION.md), [three worst failures and proposed fixes](documentation/export/OFFICIAL_EVALUATION.md#three-worst-failures-and-proposed-fixes) |
| C — University shortlist | [25-university scoring CSV](documentation/export/university-scoring.csv), [approved scoring methodology, evidence sources, limitations and top five](documentation/export/RESEARCH.md) |
| D — Pitch and project note | [Three-minute demo video (MP4)](documentation/export/demo-pitch.mp4), [demo transcript](documentation/export/DEMO_SCRIPT.md), [one-page project note (PDF)](documentation/export/project-note.pdf), [editable project note](documentation/export/PROJECT_NOTE.md) |

## Start on Windows

Prerequisites: Windows x64, a writable checkout, Git, uv and internet access for the initial setup. The application was measured on an Intel Core i7-11390H laptop with approximately 16 GB RAM. It uses the CPU, not the laptop’s MX450. The Core 7 150U laptop is an intended second device, not a verified target.

From PowerShell in the checkout:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/setup.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/start.ps1
```

1. Open `http://127.0.0.1:8080` after the local server is ready. The first launch may need to build the document index.
2. Ask **Which institution confers the undergraduate B.Tech degree?** The measured i7 smoke check returned JNTUH with citations to physical PDF page 6. Click the evidence link to inspect the source.
3. In the attendance navigator, enter **65%** with condonation **Unknown**. The measured smoke check returned an undetermined outcome and pointed to PDF page 7. Press Ctrl+C in the launch terminal to stop the application.

Default setup downloads the pinned Windows CPU runtime, the approximately 2.1 GB Granite GGUF, the source PDF from GRIET, and the locked Python environment. Add `-Hybrid` to **both** commands if you want the BGE embedding model and hybrid index. Setup verifies asset SHA-256 hashes against the [asset manifest](configs/assets.json). Startup does not download assets; local launch and inference were verified on the i7, but an OS-network-disabled repeat is still pending. Model, PDF, index, environment and cache files stay in the checkout and are not submitted as Git content.

**First install:** 306.5 s for clean setup on the i7, then 42.0 s to UI readiness and 94.8 s from launch to the first cited answer. Setup plus launch through that answer was **401.4 s (6 min 41 s)**, excluding preinstalled Git/uv and the handoff between setup and launch. UI readiness is included in the 94.8 s, not added to it. This is one measured baseline install, not a guarantee for another network or device. The separate checkout-path-with-spaces check also used the i7 and cached assets.

If setup fails, check the reported asset or dependency before retrying. For startup failures, check the corresponding server log under `.local/`. See the [second-device and offline verification procedure](documentation/export/SECOND_DEVICE.md) before recording those checks.

## How it works

1. **Extract and index.** [Ingestion](src/offline_ai/ingest.py) checks the source hash and extracts text with pypdf. The downloaded GRIET document has 263 physical pages and produced 518 page-local indexed passages. Citations use one-based physical PDF page numbers, not printed folios.
2. **Retrieve.** [Retrieval](src/offline_ai/retrieval.py) uses SQLite FTS5 BM25 by default. Hybrid fuses up to 20 lexical and 20 BGE-small-en-v1.5 dense hits using reciprocal rank fusion. Either mode passes at most five passages to the chat model.
3. **Generate and verify.** [Inference](src/offline_ai/inference.py) calls local llama.cpp with Granite 4.1 3B Q4_K_M. [Answer validation](src/offline_ai/answers.py) checks that quoted evidence matches a retrieved passage and returns the associated page. This is an exact-text check, not a test that the excerpt proves the answer.
4. **Serve locally.** [FastAPI](src/offline_ai/web.py) serves the bundled browser interface and PDF over loopback. The [attendance navigator](src/offline_ai/eligibility.py) evaluates attendance and supplied condonation status without using the chat model. The application is intended for local use, not a public or multi-user deployment.

The [qualification report](documentation/export/M1_QUALIFICATION.md) documents the pilot model comparisons and declared asset licenses. The [asset manifest](configs/assets.json) pins model and runtime revisions; [uv.lock](uv.lock) pins Python dependencies. The public source PDF is downloaded, not redistributed.

## Official benchmark results

Both configurations were evaluated on the **same frozen 25 questions** (10 easy, 10 hard, 5 unanswerable) on the same i7-11390H host, CPU-only. BM25 ran first; hybrid ran second. Retrieval mode was the only intentional change. Questions originated from an **AI-assisted draft reviewed and supplied by the project owner**. The reference answers and physical PDF pages were checked directly against the original document without using the evaluated model, then approved by the owner. See the [reference review](documentation/export/OFFICIAL_REFERENCE_REVIEW.md) and [frozen dataset](evaluation/questions/official.json). The separate [qualification pilot](evaluation/pilot/cases.json) is not part of these results.

| Measured metric | BM25 | Hybrid |
| --- | ---: | ---: |
| Accuracy | 9/25 (36.0%) | 12/25 (48.0%) |
| Correct easy / hard answers | 3/10 / 1/10 | 4/10 / 3/10 |
| Correct abstentions | 5/5 | 5/5 |
| False abstentions on answerable questions | 15/20 | 11/20 |
| Mean response time | 48.57 s | 40.23 s |
| Citation accuracy: supportive / displayed citations | 5/10 (50.0%) | 7/16 (43.8%) |
| Hallucination measurement: displayed responses with a wrong or unsupported factual claim | 0/25 (0.0%) | 1/25 (4.0%) |
| Chat process peak working set | 4.07 GiB | 4.21 GiB |
| Embedding process peak working set | Not used | 92.1 MiB |

**How to read the numbers.** Response time includes retrieval, inference and answer validation; it excludes startup, index preparation and human grading. Memory is the Windows peak working set reported **separately for each model process**, not the size of its GGUF, total app/system memory or a simultaneous combined peak. Citation accuracy measures whether each displayed excerpt supports the claim in the correct regulatory context, not merely whether it occurs in the PDF. The hallucination measure is per user-visible response and includes a fact drawn from the wrong programme scope; suppressed raw drafts are preserved but are not counted as displayed claims.

Hybrid produced three more correct answers and was 8.34 s faster on average in this run, but a smaller share of its citations supported the answers. It displayed one wrong-scope claim, giving the lateral-entry credit total for a regular student. The small fixed sample and sequential, non-counterbalanced run do not establish a general speed or quality advantage.

The pair started at **21:25:17 IST on 27 December 2026** and finished at approximately **22:04:02 IST**, after the 22:00 deadline. The [deadline record](documentation/export/DEADLINE_STATUS.md) distinguishes the completed baseline from the still-running hybrid arm at the cutoff. Raw per-case responses, memory sidecars and run metadata are linked from the [official comparison](documentation/export/OFFICIAL_EVALUATION.md). The [evaluation protocol](documentation/export/EVALUATION.md) documents the paired runner and grading procedure; no rerun was used for this packaging.

## Known limitations and approval status

- The assistant is pinned to one PDF edition. It does not establish current campus facts or policy changes. Extracted tables can lose column meaning and otherwise genuine evidence can apply to the wrong programme. The original PDF is authoritative.
- Both modes frequently abstained on answerable questions. Exact-text validation can reject an otherwise correct draft or accept a quote that is irrelevant to the claim. Neither mode should be used for unattended decisions about graduation, promotion or exam eligibility. The [failure analysis](documentation/export/OFFICIAL_EVALUATION.md#three-worst-failures-and-proposed-fixes) records proposed fixes, not implemented changes.
- **Pending: Core 7 150U verification and OS-network-disabled verification.** No reports for either check were supplied for this package. A browser proxy that rejected external traffic did not establish that the server processes worked with networking disabled.
- The university shortlist uses the approved evidence-snapshot rubric; it is not an exhaustive market ranking or a claim of institutional AI readiness. See the [scoring methodology](documentation/export/RESEARCH.md) for source access, missing evidence, coverage and tie handling.
- **Pending: Milestone 1 acceptance, Milestone 2 acceptance and publication authorization.** Acceptance of the measured results is not acceptance of either milestone. Review the [submission checklist](documentation/export/SUBMISSION.md) and [task register](TASKS.md) before approving publication.

## Repository map

| Area | Contents |
| --- | --- |
| [Application](src/offline_ai/) | PDF ingestion, retrieval, local inference, quote validation, eligibility logic and browser UI |
| [PowerShell scripts](scripts/) | Setup, launch, paired benchmark and network-disabled verification |
| [Evaluation](evaluation/) | Pilot cases, frozen questions, raw responses, memory sidecars and grade exporter |
| [Submission documents](documentation/export/) | Reports, scored CSVs, demo, project note and reviewer procedures |
| [Engineering log](documentation/logs/PROJECT_LOG.md) | Decisions, verification evidence, run history and blockers |
