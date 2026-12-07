import unittest, json
from evidence_utils import KNOW, UNITS, STRUCT

class TestDerived(unittest.TestCase):
    def test_index(self):
        d = json.loads((UNITS / "_index.json").read_text(encoding="utf-8"))
        self.assertGreater(d["count"], 0)
        self.assertEqual(d["count"], len(d["items"]))
    def test_structure(self):
        d = json.loads((STRUCT / "_index.json").read_text(encoding="utf-8"))
        self.assertEqual(set(d), {"topics", "themes", "dimensions", "domains"})
    def test_graph_html(self):
        h = (KNOW / "graph.html").read_text(encoding="utf-8")
        self.assertIn("<svg", h)
        self.assertIn("正式边", h)

if __name__ == "__main__":
    unittest.main()
