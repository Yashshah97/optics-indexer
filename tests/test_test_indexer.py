import unittest
from tempfile import TemporaryDirectory
from optics_indexer.test_indexer import Indexer

class TestIndexer(unittest.TestCase):

    def setUp(self):
        self.indexer = Indexer()

    def test_empty_index(self):
        self.assertEqual(self.indexer.size(), 0)

    def test_add_and_search(self):
        with TemporaryDirectory() as tmpdir:
            self.indexer = Indexer(tmpdir)
            self.indexer.add('key1', 'value1')
            self.assertIn('key1', self.indexer.search('key1'))
            self.assertNotIn('key2', self.indexer.search('key2'))

    def test_ranking(self):
        self.indexer.add('a', 3)
        self.indexer.add('b', 1)
        self.indexer.add('c', 2)
        self.assertEqual(self.indexer.search('a'), ['a'])
        self.assertEqual(len(self.indexer.search('b')), 2)
        self.assertEqual(len(self.indexer.search('c')), 2)

    def test_add_duplicates(self):
        self.indexer.add('key', 'value')
        self.indexer.add('key', 'other value')
        self.assertEqual(len(self.indexer.search('key')), 2)

if __name__ == '__main__':
    unittest.main()
