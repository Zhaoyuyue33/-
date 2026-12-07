import unittest
from evidence_utils import TYPE_DIRS, DIR_TYPES

class TestTaxonomy(unittest.TestCase):
    def test_fifteen_types(self):
        self.assertEqual(len(TYPE_DIRS), 15)
    def test_bijection(self):
        self.assertEqual(len(DIR_TYPES), 15)
        self.assertEqual({DIR_TYPES[v] for v in TYPE_DIRS.values()}, set(TYPE_DIRS))

if __name__ == "__main__":
    unittest.main()
