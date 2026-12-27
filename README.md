# offlineAI

A CPU-first document assistant for the GRIET GR24 B.Tech CSE (AI & ML) regulations and syllabus. Answers show PDF pages and matching excerpts. The Academic Eligibility Navigator checks the semester attendance condition (§6), not overall exam eligibility.

## Windows setup

Install uv and Git first. Use a writable checkout on either Windows x64 laptop: i7-11390H / MX450 or Core 7 150U (16 GB RAM). The MX450 is not used. Paths are resolved from the checkout; you do not need the original drive letter.

From the checkout in PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/setup.ps1 -Pilot
powershell -ExecutionPolicy Bypass -File scripts/start.ps1 -Model qwen
```

Visit http://127.0.0.1:8080. Use Ctrl+C to stop. Setup requires internet; start does not download anything. Pilot setup fetches three candidate weights, so it is not representative of single-model setup time. For hybrid pilot setup and launch add `-Hybrid` to both commands. Allow time for first-time indexing before the page opens. Status and the single-model setup path will be updated after qualification.

Assets, uv-managed Python 3.12, the venv, indexes and caches remain in the checkout. If a model fails to start, check the matching server log under `.local/`. On networks with restricted downloads, copy the pinned assets from a previously set up checkout into their manifest locations, then run setup to verify the hashes.

## Evaluation

The technology-selection cases under `evaluation/pilot/` are not assignment results. The project owner authors the official 25 questions. See [protocol](documentation/export/EVALUATION.md) and [Milestone 1 plan](documentation/export/M1_PLAN.md).
