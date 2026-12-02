import unittest
from analyzer import analyze_logs

def event(minute, second=0, status="FAILED", user="alice", ip="192.0.2.1", hour=9):
    return f"2026-12-02 {hour:02}:{minute:02}:{second:02} {status} user={user} ip={ip}"

class DetectionTests(unittest.TestCase):
    def test_oversized_line(self):
        from analyzer import analyze_logs
        with self.assertRaises(ValueError):
            analyze_logs(['x' * 8193])
    def rules(self, lines):
        return [a["rule"] for a in analyze_logs(lines)["alerts"]]

    def test_normal(self):
        self.assertEqual(self.rules([event(0,status="SUCCESS")]), [])

    def test_threshold(self):
        self.assertEqual(self.rules([event(0,i) for i in range(4)]), [])
        self.assertEqual(self.rules([event(0,i) for i in range(5)]), ["TL-001"])

    def test_success_after_failures(self):
        self.assertEqual(self.rules([event(0,i) for i in range(5)]+[event(1,status="SUCCESS")]), ["TL-001","TL-002"])

    def test_multiple_users(self):
        self.assertEqual(self.rules([event(0,i,user=str(i)) for i in range(4)]), ["TL-003"])

    def test_hours(self):
        self.assertEqual(self.rules([event(0,status="SUCCESS",hour=19)]), ["TL-004"])
        self.assertEqual(self.rules([event(0,status="SUCCESS",hour=7)]), [])

    def test_window(self):
        self.assertEqual(self.rules([event(0,i) for i in range(4)]+[event(5)]), ["TL-001"])
        self.assertEqual(self.rules([event(0,i) for i in range(4)]+[event(6)]), [])

    def test_invalid(self):
        self.assertEqual(analyze_logs(["bad",event(0,ip="invalid")])["lines_skipped"],2)

    def test_repeat_incident(self):
        self.assertEqual(self.rules([event(0,i) for i in range(5)]+[event(10,i) for i in range(5)]), ["TL-001","TL-001"])

    def test_sorting(self):
        self.assertEqual(self.rules(list(reversed([event(0,i) for i in range(5)]))), ["TL-001"])

if __name__ == "__main__":
    unittest.main()
