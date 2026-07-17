import unittest
from optics_indexer import inverted_index

class TestInvertedIndex(unittest.TestCase):

    def test_insert(self):
        index = inverted_index.InvertedIndex()
        index.insert('hello', 1)
        self.assertIn(1, index.index['hello'])

    def test_search(self):
        index = inverted_index.InvertedIndex()
        index.insert('hello', 1)
        self.assertEqual(index.search('hello'), {1})

    def test_rank(self):
        index = inverted_index.InvertedIndex()
        index.insert('hello', 1)
        index.insert('world', 2)
        index.insert('hello', 3)
        self.assertEqual(index.rank('hello'), {1: 1, 3: 1})

if __name__ == '__main__':
    unittest.main()
