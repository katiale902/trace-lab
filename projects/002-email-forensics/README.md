# Investigation 002 — Phishing Email Forensics

Status: implementation prepared; verification pending.

Analyze synthetic .eml files offline, preserving SHA-256 source digests and extracting sender/reply domains, URL hosts, attachment names and untrusted Authentication-Results headers. No network requests or attachment execution.

## Reproduce
From repository root:
```sh
python -m unittest discover -s projects/002-email-forensics -p 'test_*.py' -v
python projects/002-email-forensics/analyzer.py
```

## Expected findings
Normal fixture: zero indicators. Suspicious fixture: mismatched Reply-To and URL host (two indicators). Authentication-Results is recorded but not trusted or independently verified.

## Limitations
Domain mismatch and attachments are not proof of phishing. Exact host comparisons can flag legitimate subdomains and services. No DNS, SPF/DKIM/DMARC verification, HTML DOM parsing, attachment malware analysis or production accuracy measurement. URL extraction is heuristic. Synthetic samples only.

## Milestones
- [x] Scope and fixtures
- [x] Implementation
- [ ] Regression verification
- [ ] Final investigation report
- [ ] Review and merge
