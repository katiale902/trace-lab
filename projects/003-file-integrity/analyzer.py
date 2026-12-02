"""Compare controlled synthetic evidence snapshots without modifying them."""
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent

def snapshot(root):
    root = Path(root)
    if root.is_symlink() or not root.is_dir():
        raise ValueError("Expected a non-symlink directory")
    result = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError("Symlinks are not supported")
        if path.is_file():
            digest = hashlib.sha256()
            size = 0
            with path.open('rb') as stream:
                while chunk := stream.read(65536):
                    size += len(chunk)
                    if size > 10_000_000:
                        raise ValueError("Synthetic file input limit exceeded")
                    digest.update(chunk)
            result[path.relative_to(root).as_posix()] = {
                "sha256": digest.hexdigest(), "bytes": size}
        elif not path.is_dir():
            raise ValueError("Special files are not supported")
    return result

def compare(before, after):
    return {
        "added": sorted(after.keys() - before.keys()),
        "deleted": sorted(before.keys() - after.keys()),
        "modified": sorted(k for k in before.keys() & after.keys() if before[k] != after[k]),
        "unchanged": sorted(k for k in before.keys() & after.keys() if before[k] == after[k]),
    }

def main():
    before = snapshot(BASE / "data" / "before")
    after = snapshot(BASE / "data" / "after")
    report = {"before": before, "after": after, "changes": compare(before, after)}
    target = BASE / "reports" / "findings.json"
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
