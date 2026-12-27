# Milestone 1 qualification

## Source and index

- Publisher: Gokaraju Rangaraju Institute of Engineering and Technology; [official GR24 CSE (AI & ML) PDF](https://griet.ac.in/syllabus/ug/gr24/cse-ai-and-ml.pdf), effective for admissions from 2024–25; downloaded 2026-12-27.
- SHA-256: dccb3bc39305473e53eb20d594e8ba6f034c73295c51f02a9f7983c60b9fc871. Publicly downloadable; no redistribution license established. Setup retrieves the copy directly from the publisher.
- 263 physical PDF pages, all with extractable text; 518 page-local indexed passages covering pages 1–263. SQLite integrity check passed. Manual text checks covered the cover, regulations (including attendance on physical page 7, printed iv), and the first-semester table on physical page 22.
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
