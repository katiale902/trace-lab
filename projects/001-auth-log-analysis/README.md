# Experiment 001  Authentication Log Analysis

## Objective
Develop a Python-based authentication log analyzer to identify suspicious login patterns and generate actionable security findings.

## Research Questions
- Can repeated authentication failures be detected automatically?
- Can suspicious successful logins be identified?
- Can multiple targeted accounts be correlated by IP address?

## Tools
- Python 3
- GitHub
- GitHub Actions
- Synthetic authentication logs

## Skills
- Security log analysis
- Detection engineering
- Incident investigation
- Python automation
- Technical documentation

## Research Environment
All data is synthetic. No production systems, external targets, or real user credentials are involved.

## Completion Criteria
- Generate synthetic authentication logs.
- Implement detection rules.
- Validate detection accuracy.
- Produce an investigation report.
- Document limitations and recommendations.

## Status
Implementation and investigation report prepared; regression execution pending.

## Date Initiated
December 2, 2026


## Investigation results

[Read the investigation report](INVESTIGATION.md). Expected fixture results: 16 events, 4 alerts, 2 high and 2 medium. These are manually reviewed expectations, not yet verified against the revised analyzer.

## Reproduce

From repository root:

```sh
python -m unittest discover -s projects/001-auth-log-analysis -p 'test_*.py' -v
python projects/001-auth-log-analysis/analyzer.py
```

The JSON report includes a SHA-256 digest of the original input bytes. GitHub Actions runs the tests before publishing the report artifact.
