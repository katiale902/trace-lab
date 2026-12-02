# Investigation 003 — File integrity and digital evidence

Offline comparison of controlled synthetic directory snapshots using SHA-256 and byte counts.

## Reproduce
```sh
python -m unittest discover -s projects/003-file-integrity -p 'test_*.py' -v
python projects/003-file-integrity/analyzer.py
```

Expected: one added, deleted, modified and unchanged file each. Six regression tests passed in an isolated local reproduction; GitHub CI pending.

## Boundaries
Only small, static synthetic directories. No acquisition of live evidence, metadata preservation, timestamp analysis or attribution. Hashes detect content differences but do not establish provenance or chain of custody. Symlinks and special files are rejected; concurrent filesystem changes are not supported. Reports are written outside the fixture directories.
