import hashlib
import tempfile
import unittest
from pathlib import Path
from analyzer import snapshot, compare, BASE

class IntegrityTests(unittest.TestCase):
    def test_fixture(self):
        r = compare(snapshot(BASE/"data/before"), snapshot(BASE/"data/after"))
        self.assertEqual(r, {"added":["new.txt"], "deleted":["removed.txt"], "modified":["record.txt"], "unchanged":["stable.txt"]})
    def test_empty(self):
        self.assertEqual(compare({}, {}), dict(added=[], deleted=[], modified=[], unchanged=[]))
    def test_hash(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d,"a").write_bytes(b"abc")
            self.assertEqual(snapshot(d)["a"]["sha256"], hashlib.sha256(b"abc").hexdigest())
    def test_same_size_change(self):
        self.assertEqual(compare({"a":{"bytes":1,"sha256":"a"}},{"a":{"bytes":1,"sha256":"b"}})["modified"], ["a"])
    def test_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d,"link").symlink_to("missing")
            with self.assertRaises(ValueError):
                snapshot(d)
    def test_missing_directory(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                snapshot(Path(d)/"missing")
