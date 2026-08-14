# ICML 2026 — Compact Conformal Subgraphs

Clean-room CPU reproduction and evidence audit for [*Compact Conformal Subgraphs*](https://arxiv.org/abs/2602.07530) by Sreenivas Gollapudi, Kostas Kollias, Kamesh Munagala, and Aravindan Vijayaraghavan.

The paper proposes **graph-based conformal compression**: construct a small subgraph that captures a target fraction of route probability while preserving conformal coverage. The paper connects the optimization problem to weighted densest subgraphs in hypergraphs, uses a parametric minimum-cut view for nested solutions, proves coverage and hardness results, and evaluates navigation and trip-planning examples.

## Reproduction result

The evidence release is complete, but this is not a claim of a new live-judge score.

| Claim | Scope | Result | How the result is produced |
| --- | --- | --- | --- |
| C1 — LP bicriteria | Theorem certificate plus 48 checks and sparse scale cases through `n=1,000`, `m=6,000` | **VERIFIED_SCOPED** | Exact weighted-hypergraph LP rounding and certificate checks; worst loss ratio `1.60`, size ratio `1.25` |
| C2 — LP-output nestedness | Literal algorithm with unspecified optimal-solution ties | **FALSIFIED** | Exact two-vertex counterexample: ordered thresholds return `{0}` then `{1}`; the canonical parametric maximal chain remains nested |
| C3 — parametric complexity | Theorem-backed reduction and 200 structural checks | **VERIFIED_SCOPED** | Parametric-flow certificate and exact reduction-size audit; worst observed constant ratio `1.2332` |
| C4 — conformal coverage | Exact finite exchangeability checks and 20,000 Monte Carlo trials | **VERIFIED_SCOPED** | Exhaustive `40,320` rank permutations plus calibration cases through `n=1,000,000`; observed coverage `0.90195` |
| C5 — constant-ε hardness | Fixed `ε=1/2`, 25 source graphs and 50 yes/no reductions | **VERIFIED_SCOPED** | Exact component dynamic program; YES reaches `31` induced edges and NO reaches at most `30` |
| C6 — navigation experiment | Paper-scale `6×6`, 50 construction routes, 50 held-out routes, 200 declared seeds | **VERIFIED_SCOPED** | Source-literal route generator, parametric LP selection, and paired greedy comparison; 20 seeds select 52 edges |

The strict paper-level gate remains **NOT_READY** because the paper does not release the original executable code, random seed, graph orientation, RNG, or all tie-breaking details. The live judged score recorded by the published evidence bundle remains **5/12**; no score increase is claimed here.

## Claim 6 headline numbers

At `φ=.75`, the 200-seed source-scale audit reports:

| Method | Mean edges | 95% interval for method minus LP |
| --- | ---: | ---: |
| LP | `57.38` | — |
| Forward greedy | `68.435` | `[9.56, 12.55]` |
| Reverse greedy | `67.24` | `[8.36, 11.36]` |

The LP is smaller than both greedy baselines at every plotted `φ≤.8`. Seed `4` selects 52 edges with held-out coverage `.76`, matching the paper's illustrated values. These are results of this clean-room implementation under documented substitutions, not an author-run reproduction.

## What each branch contains

Every historical experiment is retained under a readable branch name. `main` is the canonical landing page and evidence snapshot.

| Final branch | Former branch | Purpose |
| --- | --- | --- |
| `main` | `main` | Canonical release and landing page |
| `baseline/frozen-judged-baseline` | `orx/frozen-baseline-with-uv-environment` | Freeze the original judged baseline and locked environment |
| `research/source-scale-claim6` | `orx/claim-6-paper-literal-50-plus-50` | Run Claim 6 at the stated 6×6/50/50 scale over 200 seeds |
| `research/strict-three-way-split` | `orx/claim-6-strict-three-way-split` | Compare independent calibration/evaluation splitting for Claim 6 |
| `audit/exact-lp-ties` | `orx/exact-lp-tie-breaking-theorem-audit` | Test the literal LP-to-parametric claim under optimal ties |
| `audit/final-evidence-snapshot` | `orx/final-evidence-snapshot` | Preserve the terminal evidence package and release snapshot |
| `audit/universal-certificates` | `orx/universal-certificates-and-scale-audits` | Add theorem-level certificates and larger checks for C1, C3, C4, and C5 |
| `release/evidence-package` | `orx/release-candidate-evidence-package` | Package provenance, reports, notebook, manifests, and protected logs |
| `release/consistent-final-gate` | `orx/consistent-final-release-gate` | Make the machine-readable verdict and publication gate consistent |

The old `orx/*` names are removed after the clean names are published. Branch history is preserved; only names and commit attribution are normalized to `MachineLearning-Nerd`.

## How claims are produced

The aggregate route is:

```text
primary paper source → claim contract → implementation → raw result
→ independent checker and negative control → publication gate
```

| Claim | Primary implementation | Evidence |
| --- | --- | --- |
| C1 | `repro/src/claims_theory_full.py` and `repro/src/run_claims.py::claim_one` | `.openresearch/artifacts/claim_1/` |
| C2 | `repro/src/claim2_exact.py::run_claim2_exact` and the legacy finite audit | `.openresearch/artifacts/claim_2/` |
| C3 | `repro/src/claims_theory_full.py::run_claim3_full` | `.openresearch/artifacts/claim_3/` |
| C4 | `repro/src/claims_theory_full.py::run_claim4_full` and `run_claims.py::claim_four` | `.openresearch/artifacts/claim_4/` |
| C5 | `repro/src/claims_theory_full.py::run_claim5_full` and `run_claims.py::claim_five` | `.openresearch/artifacts/claim_5/` |
| C6 | `repro/src/claim6_full.py::run_claim6` and `run_claims.py::claim_six` | `.openresearch/artifacts/claim_6/` |

`repro/src/verify_gate.py` checks the authoritative verdicts, independent checkers, negative controls, and evidence directories. It writes both `publication_gate.json` and `outputs/publication_gate.json`.

## Reproduce locally

The repository is locked for Python 3.12 and CPU execution:

```bash
uv sync --frozen
uv run --frozen python repro/src/run_claims.py --out outputs/claims.json \
  && uv run --frozen python -m pytest repro/tests -q \
  && uv run --frozen python repro/src/verify_gate.py
```

The full recorded route uses local Apple CPU only. No GPU or Hugging Face compute was used. The marimo notebook is available through [the notebook file](notebooks/compact_conformal_subgraphs.py) or [Molab](https://molab.marimo.io/github/MachineLearning-Nerd/icml26-compact-conformal-subgraphs/blob/main/notebooks/compact_conformal_subgraphs.py).

Supporting documents:

- [Evidence details](docs/EVIDENCE.md)
- [Audit report](AUDIT_REPORT.md)
- [Source manifest and citation anchors](SOURCE_MANIFEST.md)
- [Branch audit](BRANCH_AUDIT.md)
- [Publication gate](publication_gate.json)
- [Illustrated claim-by-claim report](reports/claim-by-claim/report.md)

## Paper citation

```bibtex
@article{gollapudi2026compact,
  title={Compact Conformal Subgraphs},
  author={Gollapudi, Sreenivas and Kollias, Kostas and Munagala, Kamesh and Vijayaraghavan, Aravindan},
  journal={arXiv preprint arXiv:2602.07530},
  year={2026},
  note={ICML 2026}
}
```

Paper page: [arXiv:2602.07530](https://arxiv.org/abs/2602.07530). OpenReview record: [KqMqJpSMnQ](https://openreview.net/forum?id=KqMqJpSMnQ).

## Thank you

Thank you to Sreenivas Gollapudi, Kostas Kollias, Kamesh Munagala, and Aravindan Vijayaraghavan for the clear theoretical framing and motivating applications. This repository is an independent reproduction and audit intended to make the paper's assumptions, evidence paths, and limitations easier to inspect.

Maintained by [MachineLearning-Nerd](https://github.com/MachineLearning-Nerd).
