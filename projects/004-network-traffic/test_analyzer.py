import unittest
import hashlib
from analyzer import analyze, BASE, FIELDS

HEADER = ",".join(FIELDS)+"\n"
def flow(port=443,size=1,action="allow",time="12:00:00"):
    return f"2026-01-01T{time}Z,192.0.2.1,198.51.100.1,{port},TCP,{size},{action}\n"

class FlowTests(unittest.TestCase):
    def test_oversized_input(self):
        from analyzer import analyze
        with self.assertRaises(ValueError):
            analyze(b'x' * 1_000_001)
    def test_fixture(self):
        r=analyze((BASE/"data/flows.csv").read_bytes())
        self.assertEqual(r["flows"],7)
        self.assertEqual(sorted(a["rule"] for a in r["alerts"]),["TL-N001","TL-N002","TL-N003"])
    def test_normal(self):
        self.assertEqual(analyze((HEADER+flow()).encode())["alerts"],[])
    def test_hash(self):
        raw=HEADER.encode()
        self.assertEqual(analyze(raw)["sha256"],hashlib.sha256(raw).hexdigest())
    def test_invalid_port(self):
        with self.assertRaises(ValueError):
            analyze((HEADER+flow(port=0)).encode())
    def test_negative_bytes(self):
        with self.assertRaises(ValueError):
            analyze((HEADER+flow(size=-1)).encode())
    def test_window(self):
        raw=HEADER+"".join(flow(port=i+1,action="deny",time=f"12:0{i}:00") for i in range(5))
        self.assertEqual(analyze(raw.encode())["alerts"],[])
    def test_threshold(self):
        self.assertEqual(analyze((HEADER+flow(size=10_000_000)).encode())["alerts"][0]["rule"],"TL-N002")
    def test_schema(self):
        with self.assertRaises(ValueError):
            analyze(b"bad\n")
