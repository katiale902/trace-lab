# Investigation 005: Threat intelligence analysis

Offline correlation of synthetic indicators with synthetic observations. Exact normalized domain, IP and SHA-256 matches only. Record source, confidence and expiry; distinguish expired matches from current matches. No external feeds, DNS lookups or attribution.

Status: eight tests passed in [baseline CI](https://github.com/katiale902/trace-lab/actions/runs/46949965116). Merged and verified on main in [CI run 46978688337](https://github.com/katiale902/trace-lab/actions/runs/46978688337).

## Reproduce
```sh
python -m unittest discover -s projects/005-threat-intelligence -p 'test_*.py' -v
python projects/005-threat-intelligence/analyzer.py
```

[Investigation report](INVESTIGATION.md)

![Threat intelligence preview](../../assets/threat-intelligence-preview.svg)
