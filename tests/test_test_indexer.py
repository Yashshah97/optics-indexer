"""Smoke tests for test_indexer."""
import unittest

from optics_indexer import test_indexer


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(test_indexer, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(test_indexer) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
