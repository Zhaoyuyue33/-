import unittest
from evidence_utils import load_predicates

class TestPredicates(unittest.TestCase):
    def setUp(self):
        self.p, self.f = load_predicates()
    def test_count(self):
        self.assertEqual(len(self.p), 44)
    def test_forbidden(self):
        self.assertIn("related_to", self.f)
        self.assertIn("associated_with", self.f)
    def test_domain_range(self):
        for k, v in self.p.items():
            self.assertTrue(v.get("domain"), k)
            self.assertTrue(v.get("range"), k)
            self.assertTrue(v.get("forward"), k)

if __name__ == "__main__":
    unittest.main()
