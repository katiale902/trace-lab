# Investigation 004 — Network flow triage

## Scope
Seven synthetic CSV flow records using documentation IP addresses. Offline analysis only.

## Expected results (execution pending)
| Rule | Expected evidence |
| --- | --- |
| TL-N001 | Five distinct destination ports for one source/destination pair within 60 seconds |
| TL-N002 | One allowed flow with 12,000,000 outbound bytes |
| TL-N003 | Five denied flows for one source/destination pair within 60 seconds |

## Interpretation
Port diversity and denied connections may reflect legitimate administration or misconfiguration. Large transfers may reflect backups. Correlated indicators are not independent proof of compromise.

## Evidence
SHA-256 and byte count cover original CSV bytes. Reports are derived JSON. No packet payloads, attribution, live capture, or external requests. Thresholds are illustrative; no baseline or production calibration. The bounded fixture algorithm is not intended for large datasets.

## Validation
Eight regression tests prepared; runtime verification pending. Review authorized firewall logs and asset context before escalation.
