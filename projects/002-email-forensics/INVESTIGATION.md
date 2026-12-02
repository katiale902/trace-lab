# Investigation 002 — Email forensic assessment

## Scope
Two synthetic RFC 5322 messages using reserved example domains. Offline analysis only; no external requests, attachment execution or real email collection.

## Expected results (runtime verification pending)

| Fixture | Expected indicators | Interpretation |
| --- | --- | --- |
| normal.eml | None | No indicators under these limited rules; not proof of safety |
| suspicious.eml | TL-E001, TL-E003 | Reply-To and URL host differ from sender domain |

The suspicious fixture also contains an Authentication-Results header claiming DMARC failure. This is untrusted message content, not independently verified authentication evidence.

## Evidence preservation
Hash original message bytes using SHA-256 and record byte counts. Preserve original messages separately from derived findings. Hashes alone do not establish provenance or chain of custody.

## Recommendations
Verify unexpected requests through an independently known channel. Review trusted mail gateway authentication records and message routing before drawing conclusions. Do not follow suspicious links or open attachments during initial triage.

## Limitations
Two fixtures cannot establish accuracy. Exact host comparison can flag legitimate services; absence of indicators does not establish safety. No DNS authentication checks, malware analysis, comprehensive HTML parsing or sender attribution. Attachment names are untrusted metadata. Nested MIME content and malformed messages require further testing.

## Validation
Six regression cases are prepared. See the email-forensics workflow for runtime results and generated JSON. Final review and merge remain pending.
