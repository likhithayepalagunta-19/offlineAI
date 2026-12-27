# Milestone Acceptance Criteria

## Milestone 1: Engineering and Evaluation

Deliverables:

- Approved architecture and technology stack.
- Working offline document assistant.
- Eligible local model and documented license.
- Public source document with at least 40 pages.
- Verified page or passage citations.
- Frozen evaluation dataset.
- Baseline and improved evaluation results.
- Evaluation spreadsheet.
- Three worst failures and remediation recommendations.

Acceptance:

- Inference succeeds with network access disabled.
- All 25 evaluation cases are executed in both runs.
- Exactly one experimental variable changes.
- All required metrics are reported with raw evidence.
- Results and limitations are reviewed by the project owner.

## Milestone 2: Research and Final Delivery

Deliverables:

- Evidence-backed ranking of 25 private universities.
- Transparent scoring methodology.
- Top-five explanations.
- Three-minute demonstration and business pitch.
- One-page project note.
- Complete README and submission artifacts.

Acceptance:

- All university scores are reproducible from sources.
- A clean installation and launch are tested.
- Actual setup time and any hardware limitations are reported.
- Final checklist is complete.
- User approves the final repository before publication.

### Additional Milestone 1 checks

- CPU implementation must not require an NVIDIA GPU. Verify launch from a second Windows installation path and separately on the Core 7 150U.
- Time a fresh single-model setup through a usable launch. Include bandwidth and any prerequisites excluded from timing.
- Verify the pinned local source and quote excerpts against physical PDF page numbers. Check missing, threshold, and conditional values in the attendance navigator.
- Test while external network access is disabled after setup. Loopback-only tests do not satisfy this condition by themselves.
