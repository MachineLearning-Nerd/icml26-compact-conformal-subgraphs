# Source manifest

## Paper

- Title: *Compact Conformal Subgraphs*
- Authors: Sreenivas Gollapudi; Kostas Kollias; Kamesh Munagala; Aravindan Vijayaraghavan
- arXiv: [2602.07530](https://arxiv.org/abs/2602.07530)
- OpenReview: [KqMqJpSMnQ](https://openreview.net/forum?id=KqMqJpSMnQ)
- Pinned arXiv source archive SHA-256: `9d325e820577d33c01e3d1de923157b4274ff944e85f6280389810df313f7922`
- Retrieved source tree: `source/`

## Claim anchors

| Claim | Primary source location | Local producer |
| --- | --- | --- |
| C1 | `statement.tex`, `mainproof.tex`, Appendix C | `claims_theory_full.py::run_claim1_full` |
| C2 | `statement.tex`, `monotone.tex`, Appendix D | `claim2_exact.py::run_claim2_exact` |
| C3 | `statement.tex`, `monotone.tex` | `claims_theory_full.py::run_claim3_full` |
| C4 | `conformal_proof.tex`, Appendix A | `claims_theory_full.py::run_claim4_full` |
| C5 | `hardness_compression.tex`, Appendix B | `claims_theory_full.py::run_claim5_full` |
| C6 | `experiments.tex`, Section 5.1, Figure 1(b,c) | `claim6_full.py::run_claim6` |

The source calls the full-sequence complexity result `lem:lag-mon`. This repository keeps finite audits, certificates, and source-scale experiments distinct from an unqualified asymptotic proof claim.

## Repository provenance

- Original repository: `MachineLearning-Nerd/icml26-repro-KqMqJpSMnQ-compact-conformal-subgraphs`
- Original tip audited: `9d711fc625084c549a533cb419a1e70755abe773`
- Target repository: `MachineLearning-Nerd/icml26-compact-conformal-subgraphs`
- Target default branch: `main`
- Final attribution: `MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>`

## Published evidence

- Hugging Face Space: `DineshAI/KqMqJpSMnQ`
- Published evidence revision: [`5e743ef78df75e81ddcce5785ee39e16f59a9cad`](https://huggingface.co/spaces/DineshAI/KqMqJpSMnQ/commit/5e743ef78df75e81ddcce5785ee39e16f59a9cad)
- Previous live judged revision: `6bbed76df9e229c6577602a49b10f5de74c26e8b`
- Previous live judged score: `5/12`
