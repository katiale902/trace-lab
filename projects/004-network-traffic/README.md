# Investigation 004: Network traffic analysis

Offline analysis of synthetic network flow records. Identify repeated destination-port activity, unusually large outbound transfers and repeated denied connections. These are triage indicators, not proof of compromise. No packet capture, scanning or external connections.

Scope: reserved documentation IP addresses only; Python standard library; deterministic fixtures; evidence hashes; regression tests; forensic report.

Status: eight tests passed and three indicators observed in [CI run 46951129033](https://github.com/katiale902/trace-lab/actions/runs/46951129033). Merged and verified on main in [CI run 46976348127](https://github.com/katiale902/trace-lab/actions/runs/46976348127).

## Reproduce
```sh
python -m unittest discover -s projects/004-network-traffic -p 'test_*.py' -v
python projects/004-network-traffic/analyzer.py
```

[Investigation report](INVESTIGATION.md)

![Network traffic visual preview](../../assets/network-traffic-preview.svg)
