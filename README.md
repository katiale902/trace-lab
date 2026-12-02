# Trace Lab

Independent security research lab — digital investigations, threat analysis, defensive security and controlled technical experiments.

[![Authentication analysis CI](https://github.com/katiale902/trace-lab/actions/workflows/auth-analysis.yml/badge.svg?branch=main)](https://github.com/katiale902/trace-lab/actions/workflows/auth-analysis.yml)

![Investigation 001 visual MVP](assets/trace-lab-preview.svg)

*Verified synthetic fixture findings; not a live dashboard.*

## Research progress

Progress is completed milestones out of five: scope, implementation, regression verification, report, final review/merge. A written test is not a passed test.

| Case | Research topic | Progress | Status |
| --- | --- | --- | --- |
| [001](projects/001-auth-log-analysis/) | Authentication log analysis | 5/5 | Complete |
| [002](projects/002-email-forensics/) | Phishing email forensics | 5/5 | Complete |
| [003](projects/003-file-integrity/) | File integrity and digital evidence | 4/5 | Local tests passed; CI pending |
| 004 | Network traffic investigation | 0/5 | Proposed |
| 005 | Threat intelligence analysis | 0/5 | Proposed |

### Completed investigation: 001

- [x] Scope and synthetic fixture
- [x] Detection implementation and evidence hashing
- [x] Verify regression tests and generated findings on current revision
- [x] Investigation report and limitations
- [x] Final review and merge

[Investigation report](projects/001-auth-log-analysis/INVESTIGATION.md) · [Workflow runs](https://github.com/katiale902/trace-lab/actions) · [Development PR](https://github.com/katiale902/trace-lab/pull/1)

The CI badge updates automatically for main. Milestone counts and the visual preview are maintained in Git commits as research progresses; they are not live telemetry. Private repository access is required.

### Completed investigation: 002

[![Email forensics CI](https://github.com/katiale902/trace-lab/actions/workflows/email-forensics.yml/badge.svg?branch=main)](https://github.com/katiale902/trace-lab/actions/workflows/email-forensics.yml)

![Investigation 002 visual MVP](assets/email-forensics-preview.svg)

- [x] Scope and synthetic fixtures
- [x] Offline analyzer and evidence hashing
- [x] Verify regression tests and generated findings
- [x] Investigation report and limitations
- [x] Final review and merge

[Investigation report](projects/002-email-forensics/INVESTIGATION.md) · [Development PR](https://github.com/katiale902/trace-lab/pull/2)

### Current investigation: 003

![Investigation 003 visual MVP](assets/file-integrity-preview.svg)

[Investigation report](projects/003-file-integrity/INVESTIGATION.md) · [Development PR](https://github.com/katiale902/trace-lab/pull/3)

## Research areas

- Digital forensics and investigations
- Threat intelligence and log analysis
- Security monitoring and incident response
- Vulnerability assessment and remediation
- Security automation and reporting
- Cloud and application security

## Project methodology

Each weekly experiment targets a distinct practical skill and is scoped to a maximum of six hours, including documentation. Each project documents its objective, tools, implementation steps, evidence, findings, limitations, remediation recommendations where applicable, and completion criteria.

## Research boundaries

All testing is restricted to owned or explicitly authorized environments, synthetic data, and appropriate training labs. Do not commit credentials, personal information, confidential logs, or sensitive operational data. Review artifacts before sharing them outside this private repository.

## Purpose

Build a practical, evidence-driven cybersecurity portfolio demonstrating investigative reasoning, technical implementation, and clear communication relevant to remote security roles.
