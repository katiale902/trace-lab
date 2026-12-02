# Investigation 003 — Evidence integrity assessment

## Method
Compare relative paths, byte counts and SHA-256 digests of two static synthetic directory snapshots. Preserve source files; write derived JSON separately.

## Expected findings (runtime verification pending)

| File | Expected classification |
| --- | --- |
| new.txt | Added |
| removed.txt | Deleted |
| record.txt | Modified, same byte count |
| stable.txt | Unchanged |

## Interpretation
A digest difference indicates differing content, not who changed it or why. An unchanged digest supports content equivalence, not metadata equivalence. A missing path does not prove destruction; a rename can appear as deletion plus addition.

## Limitations
No live acquisition, timestamps, permissions, chain of custody, signed baseline or concurrent filesystem safety. Only small static synthetic files are supported. Six regression tests are prepared; CI results remain pending.

## Recommendations
Preserve original evidence, document acquisition and custody separately, protect baseline manifests and verify digests before and after authorized transfers.
