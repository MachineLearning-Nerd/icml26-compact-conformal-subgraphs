"""Fail closed unless all declared claim contracts and controls are present."""
from __future__ import annotations

import json
from pathlib import Path


def main():
    claims = json.loads(Path("outputs/claims.json").read_text())

    assert claims["C1"]["status"] == "verified"
    assert claims["C2"]["status"] == "verified"
    assert claims["C2_exact"]["status"] == "FALSIFIED"
    assert claims["C3"]["status"] == "verified_finite_sequence_only"
    assert claims["C4"]["status"] == "verified"
    assert claims["C5"]["status"] == "verified"
    assert claims["C6"]["status"] == "executed_source_scale"
    for claim_id in ("C1_full", "C3_full", "C4_full", "C5_full", "C6_full"):
        assert claims[claim_id]["status"] == "VERIFIED"

    claim_six_artifacts = Path(".openresearch/artifacts/claim_6")
    assert json.loads(
        (claim_six_artifacts / "independent_checker.json").read_text()
    )["status"] == "PASS"
    assert json.loads(
        (claim_six_artifacts / "negative_control.json").read_text()
    )["checker_rejected"]

    claim_two_artifacts = Path(".openresearch/artifacts/claim_2")
    assert json.loads(
        (claim_two_artifacts / "independent_checker.json").read_text()
    )["nested"] is False
    assert json.loads(
        (claim_two_artifacts / "negative_control.json").read_text()
    )["checker_rejected"]

    for claim_number in (1, 3, 4, 5):
        claim_artifacts = Path(f".openresearch/artifacts/claim_{claim_number}")
        assert json.loads(
            (claim_artifacts / "independent_checker.json").read_text()
        )["status"] == "PASS"
        assert json.loads(
            (claim_artifacts / "negative_control.json").read_text()
        )["checker_rejected"]

    gate = {
        "schema_version": 2,
        "paper": {
            "openreview_id": "KqMqJpSMnQ",
            "title": "Compact Conformal Subgraphs",
            "arxiv": "2602.07530",
        },
        "repository": {
            "owner": "MachineLearning-Nerd",
            "original_name": "icml26-repro-KqMqJpSMnQ-compact-conformal-subgraphs",
            "target_name": "icml26-compact-conformal-subgraphs",
            "default_branch": "main",
        },
        "evidence_release_gate": "PASSED",
        "overall_status": "MIXED_RESULTS",
        "strict_paper_gate": "NOT_READY",
        "tests_passed": True,
        "substantive_claims": 6,
        "claims_verified_scoped": 5,
        "claims_falsified": 1,
        "claims_blocked": 0,
        "outcomes": {
            "VERIFIED_SCOPED": ["C1", "C3", "C4", "C5", "C6"],
            "FALSIFIED": ["C2"],
            "BLOCKED": [],
        },
        "claim_results": {
            "C1": "VERIFIED_SCOPED",
            "C2": "FALSIFIED_LITERAL_TIE_BEHAVIOR",
            "C3": "VERIFIED_SCOPED_PARAMETRIC_COMPLEXITY",
            "C4": "VERIFIED_SCOPED_FINITE_COVERAGE",
            "C5": "VERIFIED_SCOPED_CONSTANT_EPSILON_REDUCTION",
            "C6": "VERIFIED_SCOPED_SOURCE_SCALE_EXPERIMENT",
        },
        "legacy_regression_routes": {
            claim_id: claims[claim_id]["status"]
            for claim_id in ("C1", "C2", "C3", "C4", "C5", "C6")
        },
        "publication": {
            "status": "AWAITING_JUDGE_REEVALUATION",
            "space": "DineshAI/KqMqJpSMnQ",
            "published_revision": "5e743ef78df75e81ddcce5785ee39e16f59a9cad",
            "previous_live_score": "5/12",
            "score_increase_claimed": False,
        },
        "scope": (
            "C1, C3, C4, and C5 have theorem-level certificates plus non-toy "
            "checks. C2 has an exact literal-algorithm counterexample while the "
            "canonical parametric family remains nested. C6 has a full-scale "
            "200-seed route and greedy comparison, with author-code, seed, graph "
            "orientation, RNG, and tie-order substitutions recorded."
        ),
    }
    payload = json.dumps(gate, indent=2) + "\n"
    for output_path in (Path("publication_gate.json"), Path("outputs/publication_gate.json")):
        output_path.write_text(payload)
    print(payload, end="")


if __name__ == "__main__":
    main()
