# 007: The accidentally shared report

**Scope:** fictional training records and entirely synthetic indicators. A draft report contains possible contact details, identification-number shapes, a payment test number and a fictional credential. Your job is to find which categories deserve review without reproducing the sensitive values in the findings.

Run from this directory:

```sh
python3 demo.py
python3 -m unittest -v
```

The original standard-library implementation scans bounded text, counts category matches, checks candidate payment-number checksums, and returns metadata only. Compare the four synthetic fixtures. Decide whether a report with no matches should be treated as approved (it should not). A format or checksum match is not proof that a person, account or secret exists, and categories may overlap.

Do not point the exercise at real records, networks, or someone else's files. It does not perform OCR, document extraction, ML classification, recursive scans, legal classification, or comprehensive de-identification. No actual leak or regulatory compliance finding is claimed.

Research inspiration: [Data Leak Detection Pipeline](https://github.com/fireaideveloper/Automatic-detection-of-personal-data-ArenaData-) and [Find Yourself in Big Data](https://github.com/fireaideveloper/Find-Yourself-in-Big-Data). No third-party code, dependencies or regulatory rules were copied. The shared design can be adapted as an opt-in pre-publication review in other projects after project-specific testing.
