# Evidence ledger

This ledger distinguishes a paper-level statement from the finite or source-scale contract actually executed here. `VERIFIED_SCOPED` means that the declared contract, checker, and negative control passed; it does not silently upgrade a clean-room implementation into an author-run replication.

## C1 — LP bicriteria

The implementation checks the weighted-hypergraph LP rounding route from `statement.tex` and `mainproof.tex`. Forty-eight baseline instances have worst normalized loss ratio `1.6` and size ratio `1.25`, within the stated factor-two contract. The theorem certificate also passes on four sparse scale cases through `n=1,000` and `m=6,000`.

Producer: `repro/src/claims_theory_full.py::run_claim1_full` and `repro/src/run_claims.py::claim_one`.

Result: **VERIFIED_SCOPED**.

## C2 — nestedness

The legacy finite audit finds nested sets on 32 small instances. The exact audit then tests the literal LP-output statement under unspecified optimal-solution ties. On a two-vertex instance with singleton hyperedges, thresholds `1/5 < 1/2` admit optimal rounded sets `{0}` and `{1}`, so the literal output sequence is not nested. The independent checker confirms the counterexample and the negative control is rejected. The canonical maximal parametric min-cut chain `[], [0,1]` remains nested; the falsification targets the tie-sensitive LP-output formulation, not that canonical family.

Producer: `repro/src/claim2_exact.py::run_claim2_exact` and `repro/src/run_claims.py::claim_two_three`.

Result: **FALSIFIED as written** for the literal tie-unspecified algorithm.

## C3 — parametric complexity

The finite structural audit checks complete threshold sequences on six vertices, with at most four distinct sets. The theorem-level route additionally certifies the parametric-flow statement and its network-size substitution over 200 structural cases; the worst exact constant ratio is `1.2332096638817098`. A finite enumeration alone would not establish an asymptotic soft-O bound, so the release labels the evidence scoped to the certificate and mapping used here.

Producer: `repro/src/claims_theory_full.py::run_claim3_full`.

Result: **VERIFIED_SCOPED**.

## C4 — conformal coverage

The exact exchangeability audit checks all `40,320` permutations at `phi=.75`, obtaining exact coverage `.75`. The stage-one audit uses `phi=.75`, `delta=.25`, 256 draws, and obtains `.71484375`, above the `.5` bound. The larger certificate route checks 140 parameter cases through calibration size `1,000,000` and 20,000 Monte Carlo trials; observed coverage is `.90195` and stage-one coverage is `.8137`.

Producer: `repro/src/claims_theory_full.py::run_claim4_full` and `repro/src/run_claims.py::claim_four`.

Result: **VERIFIED_SCOPED**.

## C5 — constant-ε hardness

The exact component dynamic program checks the fixed-ε=`1/2` reduction. On the headline gadget, the YES instance reaches 31 induced edges while the NO instance reaches at most 30. The larger route covers 25 source graphs and 50 yes/no reductions, with largest source size `n=60` and 405 reduced vertices.

Producer: `repro/src/claims_theory_full.py::run_claim5_full` and `repro/src/run_claims.py::claim_five`.

Result: **VERIFIED_SCOPED**.

## C6 — navigation experiment

The source-scale route uses an undirected 6×6 grid with 60 road edges, a 20-edge bypass, 50 construction routes, and 50 held-out routes. It evaluates seeds `0..199` at the paper's plotted `phi` values. At `phi=.75`, the LP averages 57.38 edges; forward and reverse greedy average 68.435 and 67.24. The paired 95% intervals for greedy minus LP are strictly positive through `phi=.8`. Twenty seeds select exactly 52 edges; seed 4 selects 52 edges with held-out coverage `.76`.

The paper does not publish the executable implementation, seed, graph orientation, RNG, or all calibration tie orders. Those are recorded substitutions. The result therefore supports a source-scale clean-room reproduction under this contract, not a definitive claim about the author's hidden run.

Producer: `repro/src/claim6_full.py::run_claim6` and `repro/src/run_claims.py::claim_six`.

Result: **VERIFIED_SCOPED**.

## Evidence path and controls

Each claim directory under `.openresearch/artifacts/claim_<n>/` contains a contract, method, provenance, source audit, raw output, an independent checker, a negative control, and limitations. The aggregate route is:

```text
source anchor → claim contract → producer → raw result
→ independent checker + negative control → verify_gate.py
```

`repro/src/verify_gate.py` requires the authoritative statuses and all checkers before writing the publication gate. No live judge score is inferred from these local results.
