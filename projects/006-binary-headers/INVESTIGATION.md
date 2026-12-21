# 006: What does the header actually tell us?

**Scope:** Compare four generated, header-only synthetic ELF byte sequences. No sample downloads, file uploads, executable content or network use. The goal is to distinguish recorded metadata from conclusions.

Run from this directory:

```sh
python3 elf_header.py
python3 -m unittest -v
```

The earlier identification bytes determine word width and byte order. The synthetic examples declare relocatable objects, machine identifiers 3 or 62, and zero entry addresses. Compare the reported sizes and SHA-256 digests. Then shorten a fixture and observe the validation failure. A valid-looking header does not establish provenance, safety, or executability. A digest identifies bytes, not their trustworthiness.

This is a header exercise, not a general ELF validator, disassembler, malware classifier or forensic acquisition tool. Program and section headers are not parsed. Inspired by [pyelftools](https://github.com/eliben/pyelftools), but implemented with Python's standard library, without copying upstream code or adding dependencies.
