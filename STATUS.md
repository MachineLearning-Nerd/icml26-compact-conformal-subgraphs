# Status — Compact Conformal Subgraphs

## Current release

- Repository target: `MachineLearning-Nerd/icml26-compact-conformal-subgraphs`
- Paper: *Compact Conformal Subgraphs*
- OpenReview: `KqMqJpSMnQ`
- arXiv: `2602.07530`
- Evidence release gate: **PASSED**
- Overall result: **MIXED_RESULTS**
- Strict paper-level gate: **NOT_READY**
- Previous live judged score: **5/12**
- Score increase claimed: **no**
- Compute: local Apple CPU only; no GPU or Hugging Face compute

## Claim status

| Claim | Final status | Limitation |
| --- | --- | --- |
| C1 | `VERIFIED_SCOPED` | Certificate and scale checks are independent evidence, not a formal peer-review replacement |
| C2 | `FALSIFIED` | The literal LP-output nestedness statement fails under a valid optimal-tie choice; the canonical parametric chain remains nested |
| C3 | `VERIFIED_SCOPED` | The theorem route is represented by a certificate and exact reduction mapping; finite checks alone would not prove asymptotic complexity |
| C4 | `VERIFIED_SCOPED` | Finite exact rank checks and Monte Carlo validate the implemented contract |
| C5 | `VERIFIED_SCOPED` | Fixed-ε reduction certificates validate the implemented gadget family |
| C6 | `VERIFIED_SCOPED` | Source-scale implementation reproduces the reported 52-edge/0.76 pattern under explicit clean-room substitutions |

## Evidence inventory

- Pinned arXiv source archive SHA-256: `9d325e820577d33c01e3d1de923157b4274ff944e85f6280389810df313f7922`
- C1: 48 baseline instances; scale certificate through `n=1,000`, `m=6,000`
- C2: exact two-vertex tie counterexample; independent checker and negative control pass
- C3: 200 structural cases; worst exact constant ratio `1.2332096638817098`
- C4: `40,320` exact permutations; 140 parameter cases; largest calibration size `1,000,000`; 20,000 Monte Carlo trials
- C5: 25 source graphs; 50 reductions; largest source graph `n=60`; 405 reduced vertices; fixed `ε=1/2`
- C6: 200 seeds on the stated 6×6, 50-train/50-test protocol; 20 exact 52-edge realizations

## Reproduction command

```bash
uv sync --frozen
uv run --frozen python repro/src/run_claims.py --out outputs/claims.json \
  && uv run --frozen python -m pytest repro/tests -q \
  && uv run --frozen python repro/src/verify_gate.py
```

The command regenerates the machine-readable claim results and both publication-gate files. It is intentionally fail-closed: a missing evidence artifact, failed independent checker, or failed negative control stops the gate.
