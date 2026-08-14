# Machine-readable outputs

`claims.json` contains legacy regression routes, authoritative theorem certificates, the exact C2 counterexample, and the source-scale C6 experiment. The authoritative release verdict is `publication_gate.json`.

The gate uses these final statuses:

- `VERIFIED_SCOPED`: the declared evidence contract and controls pass, with scope or source-availability limits recorded;
- `FALSIFIED`: the literal claim fails on an exact counterexample;
- `BLOCKED`: the evidence contract cannot be completed.

Run `uv run --frozen python repro/src/verify_gate.py` after regenerating `claims.json`. The verifier also writes the root-level `publication_gate.json` so the README, release surface, and machine-readable output stay synchronized.
