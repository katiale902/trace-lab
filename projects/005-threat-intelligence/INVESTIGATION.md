# Threat intelligence correlation: investigation 005

## Method
Exact normalized matches against synthetic indicators, evaluated at fixed date 2026-12-02 for reproducibility. Expiry date is inclusive. Both source byte streams are hashed with SHA-256.

## Observed findings (baseline CI)
| Observation | Status | Basis |
| --- | --- | --- |
| O001 | current | normalized domain |
| O002 | expired | IP match past expiry |
| O003 | current | exact SHA-256 |
| O004 | unmatched | no matching indicator |

## Limitations
Synthetic confidence is not a probability or independent source validation. A current match is not proof of compromise; an expired match is historical context; unmatched does not imply safe. No live feeds, network requests, attribution, subdomain matching or IDN normalization. Input schema validation is partial; controlled fixtures only.

## Verification
Eight regression tests passed in [CI run 46949965116](https://github.com/katiale902/trace-lab/actions/runs/46949965116). Two current, one expired and one unmatched observation were reported. Artifact ID: 15642547983.

Indicator SHA-256: `f792402de733217bd7127e60b8726e1e568624f2ce32bd2fe554805952927849`

Observation SHA-256: `3e929134b994ed0f76e72490c275e88fa0758db93e8f85e2de0c36c8d6cf6f05`

Merged and verified on main in [CI run 46978688337](https://github.com/katiale902/trace-lab/actions/runs/46978688337).
