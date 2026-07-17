"""Smoke tests for query."""
import unittest

from optics_indexer import query


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(query, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(query) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
