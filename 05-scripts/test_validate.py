import unittest
from evidence_utils import iter_cards
from validate import validate_card

class TestValidate(unittest.TestCase):
    def test_all_cards_valid(self):
        for p in iter_cards():
            self.assertEqual(validate_card(p), [], "%s: %s" % (p, validate_card(p)))
    def test_has_cards(self):
        self.assertGreater(len(list(iter_cards())), 0)

if __name__ == "__main__":
    unittest.main()
