# Milestone 1 qualification

## Source and index

- Publisher: Gokaraju Rangaraju Institute of Engineering and Technology; [official GR24 CSE (AI & ML) PDF](https://griet.ac.in/syllabus/ug/gr24/cse-ai-and-ml.pdf), effective for admissions from 2024–25; downloaded 2026-12-27.
- SHA-256: dccb3bc39305473e53eb20d594e8ba6f034c73295c51f02a9f7983c60b9fc871. Publicly downloadable; no redistribution license established. Setup retrieves the copy directly from the publisher.
- 263 physical PDF pages, all with extractable text; 518 page-local indexed passages covering pages 1–263. SQLite integrity check passed. Manual text checks covered the cover, regulations (including attendance on physical page 7, printed iv), and the first-semester table on physical page 22. Pages 7 and 22 were also rendered with Poppler and checked against the extracted text.
- The extractor retains physical page boundaries. The text layer has split words and replacement characters in places, and flattened tables are not guaranteed to preserve column semantics. The source PDF is authoritative.

## Pinned model candidates

All three model cards declare Apache-2.0. Consult the linked repositories for license text and model-use particulars. Candidate GGUF downloads and runtime are pinned by exact revision and SHA-256 in the [asset manifest](../../configs/assets.json). Weights are not committed.

| Candidate | Q4_K_M size (GB, decimal) | Published source |
| --- | ---: | --- |
| SmolLM3-3B | 1.915 | [GGUF publisher](https://huggingface.co/ggml-org/SmolLM3-3B-GGUF) |
| Granite 4.1 3B | 2.100 | [IBM GGUF publisher](https://huggingface.co/ibm-granite/granite-4.1-3b-GGUF) |
| Qwen3.5-2B | 1.396 | [Qwen base model](https://huggingface.co/Qwen/Qwen3.5-2B), [third-party GGUF](https://huggingface.co/bartowski/Qwen_Qwen3.5-2B-GGUF) |

The BGE-small-en-v1.5 model and the pinned F16 GGUF declare MIT. llama.cpp Windows CPU build b13732 (c75707e2f) operates with zero GPU layers, four chat threads, one slot and a 4096-token context. These are not measurements of model working-set memory.

## Qualification procedure

Run the separate four-case pilot using BM25 and the same prompt, runtime, settings and hardware. Compare correct answers, exact evidence and whether every cited passage supports the answer, false answers to the unanswerable prompt, latency, and measured process working sets. It is a technology-selection smoke check, not a statistical estimate. If no candidate can answer at least two of the three supported questions with relevant citations and abstain on the unanswerable case, do not claim successful model qualification.

On the available i7 laptop, all three supported pilot references occur in the top five BM25 hits. An early Qwen pilot with the original JSON-only prompt abstained on all four cases (three false abstentions, one correct). An earlier attempt before the index finished was invalid and excluded from model comparison. Both attempts were preserved locally. The controlled pilot uses the later structured-output schema and explicit no-reasoning startup.

## Relocatable setup check

A second installation path containing a space was created inside the workspace on the i7 laptop. With dependency caches copied and all pinned assets pre-positioned, `UV_OFFLINE=1` setup created a new Python 3.12.16 virtual environment, verified asset hashes, unpacked Windows llama.cpp, and completed in 25.4 seconds. Its interpreter resolved both the application root and PDF to the alternate path and verified SQLite FTS5. This was a warm-assets setup check, not a clean internet download timing or a test of the Core 7 150U laptop.

## Model decision

Selected **IBM Granite 4.1 3B Q4_K_M**. It alone met the pilot quality threshold. The others were faster/lighter but exposed no correct, cited answer to the three supported pilot cases.

| Model | Supported cases correctly answered | Correct abstentions | Mean seconds (4 cases) | Peak model working set |
| --- | ---: | ---: | ---: | ---: |
| Granite 4.1 3B | 2/3 | 1/1 | 64.69 | 3.90 GiB |
| Qwen3.5-2B | 0/3 | 1/1 | 31.89 | 2.31 GiB |
| SmolLM3-3B | 0/3 | 1/1 | 59.72 | 3.65 GiB |

Measured sequentially on the i7-11390H host. Mean times include retrieval, inference, and validation, but not setup or cold model load. Peak memory is the chat process working set, not total system memory. Background load was not controlled. All three candidates missed the attendance question despite retrieving page 7. Granite's raw output on that question exhausted the 250-token generation limit before closing JSON. Qwen and SmolLM3 sometimes supplied non-verbatim excerpts; strict validation produced false abstentions rather than displaying them. Granite included one irrelevant but textually valid excerpt on the language question: three of its four displayed citations directly supported the corresponding answer. The small pilot does not establish official accuracy, hallucination frequency, or a hybrid improvement.

Raw runs and working-set sidecars are in the workspace's ignored `.local/` area (`pilot-*-final.jsonl` and `*.memory.json`).

## End-to-end smoke checks

- Alternate-path hybrid launch with cached assets: **129.3 s** through HTTP readiness, including its first index build. The SQLite integrity check passed and it stored **518 embeddings of 384 dimensions**. In one hybrid question, Granite abstained on the answerable English-language prompt after **59.4 s**. Hybrid wiring is verified; an accuracy improvement is not.
- The PDF endpoint served a byte-range request (HTTP 206). The navigator tested 65% aggregate attendance with no condonation decision, returned unknown, and linked PDF page 7. Three targeted regression tests covered source citation validation and attendance thresholds.
- Loopback UI and inference behavior were verified with networking still available. The full network-disabled check and the Core 7 150U laptop check remain open.
- Clean default install on the i7: **306.5 s** to install managed Python/dependencies and fetch/verify the pinned assets in a new checkout path; **42.0 s** from launch to UI readiness and **94.8 s** from launch to first cited answer. Setup plus launch through the answer was **401.4 s (6 min 41 s)**, excluding the test handoff and preinstalled Git/uv. The first baseline query returned JNTUH with two exact excerpts on PDF page 6. This is one measured run, not a guarantee across networks or laptops.
