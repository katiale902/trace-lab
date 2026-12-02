# Investigation 005 — Threat intelligence analysis

Offline correlation of synthetic indicators with synthetic observations. Exact normalized domain, IP and SHA-256 matches only. Record source, confidence and expiry; distinguish expired matches from current matches. No external feeds, DNS lookups or attribution.

Status: analyzer, eight tests, workflow and report prepared; execution pending.

## Reproduce
```sh
python -m unittest discover -s projects/005-threat-intelligence -p 'test_*.py' -v
python projects/005-threat-intelligence/analyzer.py
```

[Investigation report](INVESTIGATION.md)
