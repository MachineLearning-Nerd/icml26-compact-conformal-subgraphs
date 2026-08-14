# Publication gate

## Final state

- Evidence release gate: **PASSED**
- Overall status: **MIXED_RESULTS**
- Strict paper-level gate: **NOT_READY**
- Claims with scoped verification: `C1`, `C3`, `C4`, `C5`, `C6`
- Claim falsified as written: `C2`
- Claims blocked: none
- Previous live score: `5/12`
- Score increase claimed: no

The gate is evidence-local. It certifies that the repository's declared contracts, source anchors, raw results, independent checkers, and negative controls are present and consistent. It does not certify an author-level replication when the paper omits executable code and reproducibility details.

## Required checks

```bash
uv run --frozen python repro/src/run_claims.py --out outputs/claims.json
uv run --frozen python -m pytest repro/tests -q
uv run --frozen python repro/src/verify_gate.py
```

The last command writes `publication_gate.json` and `outputs/publication_gate.json`.
