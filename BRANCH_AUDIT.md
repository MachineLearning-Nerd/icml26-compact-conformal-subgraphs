# Branch audit

All historical branches were reviewed before the rename. The clean names below preserve their histories while making their purpose visible. The `orx/*` names are legacy experiment labels and are removed from the final remote.

| Final branch | Former branch | Former tip | Purpose |
| --- | --- | --- | --- |
| `main` | `main` | `9d711fc625084c549a533cb419a1e70755abe773` | Canonical release |
| `baseline/frozen-judged-baseline` | `orx/frozen-baseline-with-uv-environment` | `62aa7399b059ae47ffd81a217211ab161181edb7` | Freeze original judged baseline and environment |
| `research/source-scale-claim6` | `orx/claim-6-paper-literal-50-plus-50` | `7442d4e96a0a1390803f172bdf80fb2ff27487b5` | Source-scale C6 route |
| `research/strict-three-way-split` | `orx/claim-6-strict-three-way-split` | `b5232a9369a9b3134b161af9a6b0ceaa890ddfda` | Independent calibration/evaluation split audit |
| `audit/exact-lp-ties` | `orx/exact-lp-tie-breaking-theorem-audit` | `1c7b2846e39d919afafbf3bb7680a4acaccce191` | Literal tie audit and counterexample |
| `audit/final-evidence-snapshot` | `orx/final-evidence-snapshot` | `c77fdc076fcc07cceb6bb05f43f40b9a0efb34ca` | Terminal evidence snapshot |
| `audit/universal-certificates` | `orx/universal-certificates-and-scale-audits` | `30d7a0bdb6bf9994f23a7984b39972142846b1b7` | Theorem certificates and scale audits |
| `release/evidence-package` | `orx/release-candidate-evidence-package` | `418e61afa77c26fe891fd2f9a9f46dcde883b665` | Release packaging and provenance |
| `release/consistent-final-gate` | `orx/consistent-final-release-gate` | `4938c26227e3760efa0f32b6162660c5ac3ece57` | Consistent aggregate gate |

Final branch policy:

- `main` is the only default branch.
- `baseline/*` records frozen baselines.
- `research/*` records substantive reproduction routes.
- `audit/*` records validation, counterexample, and evidence audits.
- `release/*` records publication packaging and release gates.

All reachable final commits are rewritten to:

```text
MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>
```
