# Investigation 001 — Authentication activity

## Scope and method
Synthetic fixture data/auth.log, December 2, 2026. No external systems or real accounts. Review the generated findings.json and its SHA-256 source digest after running analyzer.py. Hashes identify exact input bytes; they do not establish authenticity or a complete chain of custody.

## Expected findings from manual fixture review

| Time (fixture local time) | Rule | Observation |
|---|---|---|
| 09:12:57 | TL-001 | Five failures for admin from 198.51.100.20 |
| 09:13:10 | TL-002 | Successful login after those failures |
| 11:30:43 | TL-003 | Four distinct accounts failed from 203.0.113.45 |
| 23:45:12 | TL-004 | Successful login outside configured business hours |

Expected totals: 16 valid events, zero skipped, four alerts (two high, two medium). These are manually derived expectations, not verified runtime results.

## Assessment and recommendations
The first two alerts describe one potentially related incident, not proof of compromise. Review authorized account activity, MFA records and session context. Multiple accounts from one IP may indicate password spraying or a shared network. Investigate before blocking. Out-of-hours access may be legitimate; verify shift and timezone context. Use MFA, appropriate rate limits, and monitored authentication logs.

## Limitations
Small synthetic dataset; no measured production precision or recall. Five-minute thresholds are illustrative. Naive timestamps have no timezone; business hours are fixed. Shared IPs, duplicate log records and distributed activity can distort results. No attribution or compromise determination. The analyzer is batch-oriented, not a live monitoring service.

## Reproduction
Run python -m unittest discover -s projects/001-auth-log-analysis -p 'test_*.py' -v from repository root, then python projects/001-auth-log-analysis/analyzer.py. Compare the output against the expected table and retain the workflow artifact securely.
