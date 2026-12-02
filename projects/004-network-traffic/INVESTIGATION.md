# Investigation 004: Network flow triage

## Scope
Seven synthetic CSV flow records using documentation IP addresses. Offline analysis only.

## Observed results (CI run 46951129033)
| Rule | Observed evidence |
| --- | --- |
| TL-N001 | Five distinct destination ports for one source/destination pair within 60 seconds |
| TL-N002 | One allowed flow with 12,000,000 outbound bytes |
| TL-N003 | Five denied flows for one source/destination pair within 60 seconds |

## Interpretation
Port diversity and denied connections may reflect legitimate administration or misconfiguration. Large transfers may reflect backups. Correlated indicators are not independent proof of compromise.

## Evidence
SHA-256 and byte count cover original CSV bytes. Reports are derived JSON. No packet payloads, attribution, live capture, or external requests. Thresholds are illustrative; no baseline or production calibration. The bounded fixture algorithm is not intended for large datasets.

## Validation
All eight regression tests passed in [CI run 46951129033](https://github.com/katiale902/trace-lab/actions/runs/46951129033). The analyzer processed seven flows (489 bytes) and emitted three indicators. Input SHA-256: `f87f534970c1ef64a1aef7dfae71050c32f036dc50c488b3635b9be8891918bc`. The two repeated-connection rules describe the same five denied flows, not independent incidents. Findings were uploaded as artifact 15642268995. The hardened workflow also passed on main in [CI run 46976348127](https://github.com/katiale902/trace-lab/actions/runs/46976348127). Review authorized firewall logs and asset context before escalation.
