import json
import unittest
from privacy_review import review_text, luhn

class PrivacyTests(unittest.TestCase):
    def test_email_and_phone(self):
        self.assertEqual(review_text("learner@example.invalid 202-555-0101")["categories"],
                         {"email": 1, "us_phone_shape": 1})
    def test_ssn_shape(self):
        self.assertEqual(review_text("example 000-12-3456")["categories"], {"ssn_shape": 1})
    def test_card_checksum(self):
        self.assertTrue(luhn("4111 1111 1111 1111"))
        self.assertFalse(luhn("4111 1111 1111 1112"))
        self.assertEqual(review_text("4111 1111 1111 1111")["categories"], {"possible_card": 1})
    def test_credential(self):
        self.assertEqual(review_text("password=FICTIONAL_ONLY")["categories"], {"possible_credential": 1})
    def test_no_raw_values(self):
        text = "learner@example.invalid password=FICTIONAL_ONLY 000-12-3456"
        report = json.dumps(review_text(text))
        for value in ("learner@", "FICTIONAL_ONLY", "000-12-3456"):
            self.assertNotIn(value, report)
    def test_no_match_not_safety(self):
        result = review_text("An ordinary draft.")
        self.assertFalse(result["review_needed"])
        self.assertIn("does not establish safety", result["limitations"])
    def test_limits(self):
        with self.assertRaises(ValueError): review_text("a"*65537)
        with self.assertRaises(ValueError): review_text(None)
    def test_near_misses(self):
        self.assertEqual(review_text("malformed@localhost; 123-45; 4111111111111112")["categories"], {})
