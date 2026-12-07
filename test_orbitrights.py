import unittest
import json
import subprocess
import sys
from datetime import date
from orbitrights import review

class Tests(unittest.TestCase):
    def setUp(self):
        self.lic = {"dataset":"x","expires":"2027-01-01","source":"example",
                    "reviewed_by":"reviewer","allowed":["publish_aggregate"],
                    "prohibited":["share_raw"],"audiences":["public"],
                    "attribution_required":True}
        self.req = {"id":"r","dataset":"x","action":"publish_aggregate",
                    "audience":"public","attribution":"example"}
    def check(self, expected):
        self.assertEqual(review([self.lic],[self.req],date(2026,12,8))[0]["decision"],expected)
    def test_ready(self): self.check("ready_for_human_review")
    def test_expired(self):
        self.lic["expires"]="2026-12-07"; self.check("blocked")
    def test_prohibited(self):
        self.req["action"]="share_raw"; self.check("blocked")
    def test_unknown(self):
        self.req["dataset"]="unknown"; self.check("review_required")
    def test_wrong_audience(self):
        self.req["audience"]="other"; self.check("review_required")
    def test_missing_attribution(self):
        del self.req["attribution"]; self.check("review_required")
    def test_missing_source(self):
        del self.lic["source"]; self.check("review_required")
    def test_unrecognized_action(self):
        self.req["action"]="other"; self.check("review_required")
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            review([self.lic,self.lic],[self.req],date(2026,12,8))
    def test_cli(self):
        output=subprocess.check_output([sys.executable,"orbitrights.py","licenses.json","requests.json","--as-of","2026-12-08"])
        self.assertEqual([r["decision"] for r in json.loads(output)],
                         ["ready_for_human_review","blocked","blocked","review_required"])
if __name__ == "__main__":
    unittest.main()
