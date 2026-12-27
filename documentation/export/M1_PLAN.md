# Milestone 1 implementation plan

Architecture: source PDF ? page-local passages ? SQLite FTS5 (baseline), or FTS5 + BGE vectors fused with RRF ? local llama.cpp CPU ? evidence validation ? loopback FastAPI UI. The eligibility route evaluates curated rules without inference.

| Files | Acceptance criteria |
| --- | --- |
| configs/assets.json, scripts/setup.ps1, scripts/start.ps1, pyproject.toml, uv.lock | Pin versions/asset hashes; rerunnable setup and launch from different Windows paths (including spaces); offline launch never downloads; time fresh install through first usable answer on each laptop. |
| src/offline_ai/ingest.py, data/documents/, data/indexes/ | Verify official PDF, SHA-256, at least 40 pages; inspect extraction on regulation and curriculum pages; preserve physical pages and rebuild index when source changes. |
| src/offline_ai/retrieval.py | Parameterized FTS5 queries with BM25; optional normalized BGE embeddings and deterministic RRF; no cross-page passage IDs. |
| src/offline_ai/inference.py, src/offline_ai/answers.py | Local GGUF, no GPU dependency; structured abstention or evidence references; reject missing/invalid references; evidence references alone do not prove semantic correctness. |
| src/offline_ai/eligibility.py, configs/eligibility.json | Cite verified clauses; test threshold boundaries and missing inputs; do not infer decisions outside covered scenarios. |
| src/offline_ai/web.py, src/offline_ai/static/ | Loopback-only UI, no remote resources, linked page evidence, useful setup and runtime errors. |
| evaluation/pilot/, scripts/benchmark.ps1 | Compare candidate licenses, support, RAM, latency, answer/citation quality and abstention; keep pilot out of owner-authored evaluation. |
| evaluation/questions/, evaluation/results/, documentation/export/EVALUATION.md | Freeze owner-authored 10/10/5 dataset; run both arms on same hardware without changing anything except retrieval; preserve failures, raw measurements, scores and top three failure analyses. |
| tests/, README.md, documentation/export/MILESTONES.md | Validate citation rejection, eligibility, clean first run, offline end-to-end, reproducibility and milestone review evidence. |

No Milestone 2 work or publication before approval.
