# Trace Lab

Independent security research lab: digital investigations, threat analysis, defensive security and controlled technical experiments.

[![Authentication analysis CI](https://github.com/katiale902/trace-lab/actions/workflows/auth-analysis.yml/badge.svg?branch=main)](https://github.com/katiale902/trace-lab/actions/workflows/auth-analysis.yml)

![Investigation 001 visual MVP](assets/trace-lab-preview.svg)


**Want to help?** [Review the first synthetic authentication investigation](https://github.com/katiale902/trace-lab/issues/13). Feedback is welcome; licensing is still undecided, so this task asks for a written review rather than redistribution.

[More projects by Katia](https://github.com/katiale902)

## Release readiness

The first five research investigations are complete; investigations 006 and 007 have local regression evidence and await final review. Release readiness is separate and remains under review.

[Security policy](SECURITY.md) · [Security review](SECURITY-REVIEW.md) · [Contributing](CONTRIBUTING.md)

Unified regression CI is prepared; validation and licensing decisions remain pending. Synthetic research only, not a production security product.

## Research progress

Progress is completed milestones out of five: scope, implementation, regression verification, report, final review/merge. A written test is not a passed test.

| Case | Research topic | Progress | Status |
| --- | --- | --- | --- |
| [001](projects/001-auth-log-analysis/) | Authentication log analysis | 5/5 | Complete |
| [002](projects/002-email-forensics/) | Phishing email forensics | 5/5 | Complete |
| [003](projects/003-file-integrity/) | File integrity and digital evidence | 5/5 | Complete |
| [004](projects/004-network-traffic/) | Network traffic investigation | 5/5 | Complete |
| [005](projects/005-threat-intelligence/) | Threat intelligence analysis | 5/5 | Complete |
| [006](projects/006-binary-headers/INVESTIGATION.md) | Synthetic ELF header evidence | 4/5 | Local regression verification; review/merge pending |
| [007](projects/007-privacy-exposure/INVESTIGATION.md) | Privacy exposure review | 4/5 | Local synthetic regression verification; final review pending |

### Completed investigation: 001

- [x] Scope and synthetic fixture
- [x] Detection implementation and evidence hashing
- [x] Verify regression tests and generated findings on current revision
- [x] Investigation report and limitations
- [x] Final review and merge

[Investigation report](projects/001-auth-log-analysis/INVESTIGATION.md) · [Workflow runs](https://github.com/katiale902/trace-lab/actions) · [Development PR](https://github.com/katiale902/trace-lab/pull/1)

The CI badge updates automatically for main. Milestone counts and the visual preview are maintained in Git commits as research progresses; they are not live telemetry. Repository and artifact access depend on GitHub visibility and retention.

### Completed investigation: 002

[![Email forensics CI](https://github.com/katiale902/trace-lab/actions/workflows/email-forensics.yml/badge.svg?branch=main)](https://github.com/katiale902/trace-lab/actions/workflows/email-forensics.yml)

![Investigation 002 visual MVP](assets/email-forensics-preview.svg)

- [x] Scope and synthetic fixtures
- [x] Offline analyzer and evidence hashing
- [x] Verify regression tests and generated findings
- [x] Investigation report and limitations
- [x] Final review and merge

[Investigation report](projects/002-email-forensics/INVESTIGATION.md) · [Development PR](https://github.com/katiale902/trace-lab/pull/2)

### Completed investigation: 003

![Investigation 003 visual MVP](assets/file-integrity-preview.svg)

[Investigation report](projects/003-file-integrity/INVESTIGATION.md) · [Development PR](https://github.com/katiale902/trace-lab/pull/3)

### Completed investigation: 004

![Investigation 004 visual MVP](assets/network-traffic-preview.svg)

Seven synthetic flows, three indicators and eight passing regression tests in the baseline CI run. Merged and verified on main in [CI run 46976348127](https://github.com/katiale902/trace-lab/actions/runs/46976348127).

[Investigation report](projects/004-network-traffic/INVESTIGATION.md) · [Verified baseline CI](https://github.com/katiale902/trace-lab/actions/runs/46951129033) · [Development PR](https://github.com/katiale902/trace-lab/pull/4)

### Completed investigation: 005

![Investigation 005 visual MVP](assets/threat-intelligence-preview.svg)

Four synthetic observations, two current matches, one expired match and one unmatched observation. Eight regression tests passed in baseline CI and [main CI](https://github.com/katiale902/trace-lab/actions/runs/46978688337).

[Investigation report](projects/005-threat-intelligence/INVESTIGATION.md) · [Baseline CI](https://github.com/katiale902/trace-lab/actions/runs/46949965116) · [Development PR](https://github.com/katiale902/trace-lab/pull/5)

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

All testing is restricted to owned or explicitly authorized environments, synthetic data, and appropriate training labs. Do not commit credentials, personal information, confidential logs, or sensitive operational data. Review artifacts before sharing them publicly.

## Purpose

Build a practical, evidence-driven cybersecurity portfolio demonstrating investigative reasoning, technical implementation, and clear communication relevant to remote security roles.

## Final hardening update

Baseline unified CI passed 37 tests ([run 46979043734](https://github.com/katiale902/trace-lab/actions/runs/46979043734)). Final hardening adds six regression tests and bounded fixture reads, strict CSV parsing, bounded streaming file hashing, and strict intelligence record fields with duplicate JSON key rejection. Limits are conservative lab defaults, not calibrated production thresholds. New tests require CI verification. File traversal races, aggregate directory size, MIME nesting and output amplification remain limitations. Trusted immutable synthetic fixtures only. License and private reporting channel remain undecided; no release published.

## Design standard

See [DESIGN.md](DESIGN.md) for the project-specific visual contract and [portfolio UI/UX workflow](.agents/skills/portfolio-ui-ux/SKILL.md) for interface changes and review.
