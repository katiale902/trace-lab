# Threat intelligence correlation — investigation 005

## Method
Exact normalized matches against synthetic indicators, evaluated at fixed date 2026-12-02 for reproducibility. Expiry date is inclusive. Both source byte streams are hashed with SHA-256.

## Expected findings — runtime pending
| Observation | Status | Basis |
| --- | --- | --- |
| O001 | current | normalized domain |
| O002 | expired | IP match past expiry |
| O003 | current | exact SHA-256 |
| O004 | unmatched | no matching indicator |

## Limitations
Synthetic confidence is not a probability or independent source validation. A current match is not proof of compromise; an expired match is historical context; unmatched does not imply safe. No live feeds, network requests, attribution, subdomain matching or IDN normalization. Input schema validation is partial; controlled fixtures only.

## Verification
Eight regression tests prepared; execution pending.
