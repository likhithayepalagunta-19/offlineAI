# offlineAI

A CPU-first document assistant for the GRIET GR24 B.Tech CSE (AI & ML) regulations and syllabus. Answers show PDF pages and matching excerpts. The Academic Eligibility Navigator checks the semester attendance condition (§6), not overall exam eligibility.

## Windows setup

Install uv and Git first. Use a writable checkout on either Windows x64 laptop: i7-11390H / MX450 or Core 7 150U (16 GB RAM). The MX450 is not used. Paths are resolved from the checkout; you do not need the original drive letter.

From the checkout in PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/setup.ps1
powershell -ExecutionPolicy Bypass -File scripts/start.ps1
```

Visit http://127.0.0.1:8080. Use Ctrl+C to stop. Setup requires internet; start does not download anything. Default setup downloads Granite 4.1 3B Q4_K_M (about 2.1 GB). Add `-Hybrid` to setup and launch to enable BGE + reciprocal rank fusion. Allow time for first-time indexing before the page opens. To reproduce technology qualification rather than normal setup, use `-Pilot` during setup and `-Model` during launch.

Assets, uv-managed Python 3.12, the venv, indexes and caches remain in the checkout. If a model fails to start, check the matching server log under `.local/`. On networks with restricted downloads, copy the pinned assets from a previously set up checkout into their manifest locations, then run setup to verify the hashes.

## Verified first run

A clean baseline install on the i7 took 6 min 41 s through the first cited answer with Git and uv already installed. Speed depends on download bandwidth and CPU load. A second path containing a space was also tested on that laptop. Core 7 150U and external-network-disabled verification are still pending. See [qualification results](documentation/export/M1_QUALIFICATION.md).

## Evaluation

The technology-selection cases under `evaluation/pilot/` are not assignment results. The project owner authors the official 25 questions. See [protocol](documentation/export/EVALUATION.md) and [Milestone 1 plan](documentation/export/M1_PLAN.md).

## Submission materials

See the [submission index](documentation/export/SUBMISSION.md) and [second-device setup](documentation/export/SECOND_DEVICE.md).
