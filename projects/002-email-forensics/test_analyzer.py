import unittest
import hashlib
from analyzer import analyze, BASE

class EmailTests(unittest.TestCase):
    def test_oversized_email(self):
        from analyzer import analyze
        with self.assertRaises(ValueError):
            analyze(b'x' * 2_000_001)
    def test_normal(self):
        self.assertEqual(analyze((BASE/"data/normal.eml").read_bytes())["findings"], [])
    def test_suspicious(self):
        r = analyze((BASE/"data/suspicious.eml").read_bytes())
        self.assertEqual(len(r["findings"]), 2)
        self.assertEqual(r["url_hosts"], ["other.example"])
    def test_hash(self):
        raw = b"From: a@example.test\n\nhello"
        self.assertEqual(analyze(raw)["sha256"], hashlib.sha256(raw).hexdigest())
    def test_missing_from(self):
        self.assertTrue(any("TL-E002" in f for f in analyze(b"Subject: test\n\nhello")["findings"]))
    def test_auth_untrusted(self):
        r = analyze(b"From: a@example.test\nAuthentication-Results: fake; dmarc=pass\n\nhello")
        self.assertEqual(r["authentication_results_untrusted"], ["fake; dmarc=pass"])
    def test_attachment(self):
        raw = b"From: a@example.test\nContent-Type: application/octet-stream\nContent-Disposition: attachment; filename=sample.bin\n\nabc"
        self.assertEqual(analyze(raw)["attachments"], ["sample.bin"])
