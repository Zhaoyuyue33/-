import unittest
from status import derive
from evidence_utils import STATUS_RANK

class TestStatus(unittest.TestCase):
    def test_derive_ranks(self):
        d = derive()
        self.assertTrue(d)
        for ku, (st, cf, _) in d.items():
            self.assertIn(st, STATUS_RANK)
            self.assertIn(cf, ("low", "medium", "high"))
    def test_no_auto_external(self):
        from evidence_utils import iter_cards, split_card, ku_id
        for p in iter_cards():
            m, _ = split_card(p)
            st, _, _ = derive()[ku_id(p)]
            self.assertNotEqual(st, "externally_verified")

if __name__ == "__main__":
    unittest.main()
