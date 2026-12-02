# Investigation 004 — Network traffic analysis

Offline analysis of synthetic network flow records. Identify repeated destination-port activity, unusually large outbound transfers and repeated denied connections. These are triage indicators, not proof of compromise. No packet capture, scanning or external connections.

Scope: reserved documentation IP addresses only; Python standard library; deterministic fixtures; evidence hashes; regression tests; forensic report.

Status: analyzer, eight tests and report prepared; execution pending.

## Reproduce
```sh
python -m unittest discover -s projects/004-network-traffic -p 'test_*.py' -v
python projects/004-network-traffic/analyzer.py
```

[Investigation report](INVESTIGATION.md)

![Network traffic visual preview](../../assets/network-traffic-preview.svg)
