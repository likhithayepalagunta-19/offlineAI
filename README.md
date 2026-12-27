# OfflineAI — Local, Document-Grounded AI Assistant

**An on-device AI assistant that answers questions from institutional documents, provides source evidence, and operates without an internet connection.**

## Overview

OfflineAI is a locally running question-answering system built for institutional and academic documents.

It uses a small language model running on the user's device and a document retrieval pipeline to generate answers grounded in a supplied PDF.

The system is designed to:
- Run AI inference locally without paid APIs or cloud model services.
- Answer questions about lengthy institutional documents.
- Retrieve relevant passages and provide page-level evidence.
- Handle questions whose answers are not supported by the document.
- Continue operating without an internet connection.

## Assessment Project

This project was developed for an AI and Data Science internship assessment covering on-device AI, evaluation, university research, and product pitching.

### Part A — On-device AI

| Component | Implementation |
|---|---|
| Language model | IBM Granite 4.1 3B |
| Model size | 3 billion parameters |
| Inference | Local, on-device |
| Source document | Public GRIET GR24 academic regulations |
| Document length | 263 pages |
| Indexed passages | 518 |
| Retrieval | BM25 and hybrid retrieval |
| Interface | Local web application |
| Evidence | Retrieved passages and PDF page references |

The application uses local model inference and document retrieval rather than a hosted AI API.

### How it works

1. The PDF is processed and divided into searchable passages.
2. The passages are indexed for retrieval.
3. A user's question is submitted through the local interface.
4. The retrieval pipeline identifies relevant document passages.
5. The local language model generates an answer using the retrieved context.
6. The application displays the answer with supporting document evidence.

### Part B — Evaluation

The system was evaluated using 25 questions:
- 10 easy questions.
- 10 hard questions.
- 5 questions whose answers are not present in the document.

Two retrieval configurations were compared.

| Metric | BM25 baseline | Hybrid retrieval |
|---|---:|---:|
| Accuracy | 36% | 48% |
| Average response time | 48.57 s | 40.23 s |
| Hallucination rate | 0% | 4% |
| Peak chat memory | 4.07 GiB | 4.21 GiB |
| Correct abstentions | 5/5 | 5/5 |

**Interpretation:** Hybrid retrieval improved measured accuracy by 12 percentage points and reduced average response time in this evaluation. It also produced a higher measured hallucination rate and used slightly more memory.

These results are specific to the test set and hardware used. They should not be interpreted as a guarantee of performance on all documents or questions.

See the evaluation directory for the complete test questions, outputs, scoring and comparison evidence.

### Part C — University research

A scored list of 25 private universities in India was prepared to identify institutions that may be suitable candidates for AI-enabled campus solutions.

The research uses publicly available information and a defined scoring methodology.

The accompanying university scoring sheet should contain:
- University name and location.
- Public-data sources.
- Features used for scoring.
- Scoring weights and rationale.
- Individual scores and final ranking.
- Explanation of the top five universities.

### Part D — Product demonstration

OfflineAI was demonstrated through:
1. Document-based question answering.
2. Display of supporting PDF evidence.
3. An academic eligibility query.
4. Operation with the laptop's Wi-Fi adapter disabled.

A second-device offline smoke test was successfully completed on 27 December 2026.

The resulting test evidence is saved as:

`evaluation/results/offline-20261227-225711-495.json`

The first-run evidence is saved as:

`evaluation/results/device2-first-run.json`

These files should be included in the repository before final submission.

## Architecture

```text
             User
              |
              v
       Local Web Interface
              |
              v
       Question Processing
              |
              v
       Document Retrieval
        (BM25 / Hybrid)
              |
              v
       Retrieved PDF Passages
              |
              v
       Local Granite 4.1 3B
              |
              v
       Answer + Source Evidence
```

All inference and retrieval operations are performed locally.

## Requirements

- Windows laptop
- Python environment supported by the project
- `uv`
- Local model assets
- Project dependencies
- Sufficient memory and disk space for the model and document

## Setup and Run

Clone the repository:

```powershell
git clone https://github.com/likhithayepalagunta-19/offlineAI.git
cd offlineAI
```

Run the setup script:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/setup.ps1
```

Start the application:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/start.ps1
```

Open the local application:

```text
http://127.0.0.1:8080
```

**Port note:** The standard configuration uses port 8080. On the second demonstration laptop, port 8081 was used because Jenkins already occupied port 8080. This was a local configuration change and did not require stopping Jenkins.

Actual first-run time depends on the device, dependency installation and model asset availability. The clean-machine setup should be tested against the assessment's under-10-minute requirement.

## Offline Verification

The second-device offline smoke test was performed after disabling the physical Wi-Fi adapter.

The verification covered:
- Network-disconnection checks.
- Local application availability.
- Document-grounded question answering.
- Eligibility endpoint response.
- PDF source access.

The test completed successfully and generated a JSON evidence file.

This verifies the tested configuration on the second device; it does not establish compatibility with every laptop or operating system.

## Repository Contents

The repository contains the application source, setup scripts, model configuration, document processing and retrieval components, evaluation material, and university research deliverables.

Refer to the repository folders for the exact implementation and supporting files.

## Limitations

- Retrieval and answer accuracy are not perfect.
- The model can generate unsupported statements.
- Response time and memory usage depend on hardware.
- The assistant is intended to support document discovery, not replace official institutional decisions.
- Eligibility interpretations must be checked against the applicable regulations and authorized institutional authorities.

## Future Improvements

1. Improve retrieval quality and answer grounding.
2. Expand evaluation across additional documents and devices.
3. Improve handling of ambiguous and unanswerable questions.
4. Add more robust citation validation.
5. Improve first-run installation and setup reliability.
6. Explore institutional deployment with privacy-preserving local infrastructure.

## Assessment Deliverables

- [ ] Source code and reproducible setup instructions.
- [ ] Complete 25-question evaluation sheet.
- [ ] Before-and-after benchmark comparison.
- [ ] Three worst failure cases and proposed fixes.
- [ ] Scored list of 25 private universities.
- [ ] Three-minute demonstration and pitch video.
- [ ] One-page tools, time-spent and first-week plan.
- [ ] Second-device offline verification evidence.

## Author

**Likhitha Yepalagunta**

AI and Data Science | On-device AI | Machine Learning | Document Retrieval

GitHub: https://github.com/likhithayepalagunta-19

---

*OfflineAI — Local intelligence. Document-grounded answers. No internet required for inference.*
