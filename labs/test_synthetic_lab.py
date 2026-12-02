"""New AI-assisted offline synthetic regression example; not recovered research evidence."""
import unittest


def uncovered_threats(threats, controls):
    return sorted(t["id"] for t in threats if not any(
        c.get("threat_id") == t["id"] and c.get("tested") is True
        for c in controls))

class Tests(unittest.TestCase):
    def test_missing_and_untested(self):
        threats = [{"id":"T1"},{"id":"T2"},{"id":"T3"}]
        controls = [{"threat_id":"T1","tested":True},{"threat_id":"T2","tested":False}]
        self.assertEqual(uncovered_threats(threats,controls),["T2","T3"])
    def test_empty(self):
        self.assertEqual(uncovered_threats([],[]),[])

if __name__ == "__main__":
    unittest.main()
