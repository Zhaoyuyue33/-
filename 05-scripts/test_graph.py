import unittest, json
from evidence_utils import KNOW, load_relation_reviews, load_predicates, label_to_predicate

class TestGraph(unittest.TestCase):
    def test_exports_exist(self):
        for f in ("relations.json", "graph.json", "graph.html"):
            self.assertTrue((KNOW / f).exists(), f)
    def test_no_forbidden_edges(self):
        d = json.loads((KNOW / "relations.json").read_text(encoding="utf-8"))
        _, forb = load_predicates()
        for r in d["formal"]:
            self.assertNotIn(r["predicate"], forb)
    def test_gate_reviews_shape(self):
        for r in load_relation_reviews():
            for k in ("fingerprint", "verdict", "reviewed", "method", "reason"):
                self.assertIn(k, r)

if __name__ == "__main__":
    unittest.main()
