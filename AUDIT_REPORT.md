# Repository audit report

## Decision

This repository is ready for a scoped evidence release and is not ready to claim a strict author-level replication. The final decision is **MIXED_RESULTS**:

- five claims have scoped evidence routes that pass their contracts and controls;
- the literal tie-unspecified LP-output nestedness claim is falsified by an exact counterexample;
- the navigation result is a source-scale clean-room reproduction, with missing author implementation details recorded;
- the previous live judged score remains 5/12 and no increase is claimed.

## Paper summary

*Compact Conformal Subgraphs* studies how to compress structured conformal prediction sets into small subgraphs while retaining a target probability mass. Its route is algorithmic and statistical: formulate weighted hypergraph selection, use LP rounding and parametric minimum cuts, establish conformal coverage, prove a constant-ε hardness result, and compare against greedy baselines on navigation and trip-planning instances.

## Claim-to-evidence decision

| Claim | Evidence used | Decision |
| --- | --- | --- |
| C1 | Exact LP rounding, independent checker, negative control, theorem certificate, four scale cases | `VERIFIED_SCOPED` |
| C2 | Exact optimal-tie counterexample plus canonical-chain comparison | `FALSIFIED` for literal statement |
| C3 | Primary theorem route, reduction-size mapping, 200 structural cases | `VERIFIED_SCOPED` |
| C4 | Exhaustive rank audit, finite calibration cases, Monte Carlo, controls | `VERIFIED_SCOPED` |
| C5 | Exact component DP, fixed `ε=1/2`, 25 source graphs and 50 reductions | `VERIFIED_SCOPED` |
| C6 | 200-seed source-scale route, 20 52-edge seeds, paired greedy intervals | `VERIFIED_SCOPED` with substitutions |

## Reproduction boundaries

The paper source is pinned, but executable author code is not available. In particular, the source does not specify the original random seed, graph orientation, RNG, or every calibration and LP tie order. The C6 implementation follows the paper's stated 6×6/50/50 protocol and records every substitution. It should be read as evidence that the reported pattern is attainable under a faithful contract, not as proof that the hidden author run was exactly reconstructed.

The C2 counterexample is also deliberately narrow. It refutes the literal claim that arbitrary optimal LP outputs are nested as the threshold changes. It does not refute the nestedness of a canonical maximal parametric min-cut family, which is separately preserved in the evidence.

## Gate state

- Evidence release gate: **PASSED**
- Strict paper-level gate: **NOT_READY**
- Overall status: **MIXED_RESULTS**
- Claims verified in scope: `5/6`
- Claims falsified in scope: `1/6`
- Claims blocked: `0/6`
- Current live judge score: **5/12**, unchanged

## Reproduction command

```bash
uv sync --frozen
uv run --frozen python repro/src/run_claims.py --out outputs/claims.json \
  && uv run --frozen python -m pytest repro/tests -q \
  && uv run --frozen python repro/src/verify_gate.py
```
