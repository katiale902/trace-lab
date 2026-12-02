import unittest
import json
import hashlib
from datetime import date
from analyzer import normalize, correlate, BASE

class IntelTests(unittest.TestCase):
    def test_duplicate_json_key(self):
        with self.assertRaises(ValueError):
            correlate(b'[]', b'[{"id":"a","id":"b"}]', date(2026,12,2))
    def test_invalid_record(self):
        with self.assertRaises(ValueError):
            correlate(b'[]', b'[{}]', date(2026,12,2))
    def test_fixture(self):
        a=(BASE/"data/indicators.json").read_bytes()
        b=(BASE/"data/observations.json").read_bytes()
        r=correlate(a,b,date(2026,12,2))
        self.assertEqual([x["status"] for x in r["results"]],["current","expired","current","unmatched"])
        self.assertEqual(r["indicator_sha256"],hashlib.sha256(a).hexdigest())
    def test_domain(self):
        self.assertEqual(normalize("domain","SAMPLE.EXAMPLE."),"sample.example")
    def test_invalid_domain(self):
        with self.assertRaises(ValueError):
            normalize("domain","https://sample.example")
    def test_ip(self):
        self.assertEqual(normalize("ip","2001:0db8::1"),"2001:db8::1")
    def test_hash(self):
        self.assertEqual(normalize("sha256","A"*64),"a"*64)
    def test_invalid_hash(self):
        with self.assertRaises(ValueError):
            normalize("sha256","abc")
    def test_expiry_boundary(self):
        a=json.dumps([dict(id="I",type="domain",value="a.example",source="lab",confidence=50,expires="2026-12-02")]).encode()
        b=json.dumps([dict(id="O",type="domain",value="a.example")]).encode()
        self.assertEqual(correlate(a,b,date(2026,12,2))["results"][0]["status"],"current")
    def test_empty(self):
        self.assertEqual(correlate(b"[]",b"[]",date(2026,12,2))["results"],[])
