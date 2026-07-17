import unittest
from tempfile import TemporaryDirectory

class TestIndexer(unittest.TestCase):

    def test_empty_index(self):
        from optics_indexer.indexer import Indexer
        indexer = Indexer()
        self.assertEqual(indexer.size(), 0)

    def test_add_and_search(self):
        from optics_indexer.indexer import Indexer
        with TemporaryDirectory() as tmpdir:
            indexer = Indexer(tmpdir)
            indexer.add('key1', 'value1')
            self.assertIn('key1', indexer.search('key1'))
            self.assertNotIn('key2', indexer.search('key2'))

    def test_ranking(self):
        from optics_indexer.indexer import Indexer
        with TemporaryDirectory() as tmpdir:
            indexer = Indexer(tmpdir)
            indexer.add('a', 3)
            indexer.add('b', 1)
            indexer.add('c', 2)
            self.assertEqual(indexer.search('a'), ['a'])
            self.assertEqual(len(indexer.search('b')), 2)
            self.assertEqual(len(indexer.search('c')), 2)

    def test_add_duplicates(self):
        from optics_indexer.indexer import Indexer
        with TemporaryDirectory() as tmpdir:
            indexer = Indexer(tmpdir)
            indexer.add('key', 'value')
            indexer.add('key', 'other value')
            self.assertEqual(len(indexer.search('key')), 2)

if __name__ == '__main__':
    unittest.main()
