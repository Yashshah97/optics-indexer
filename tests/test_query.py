import unittest
from optics_indexer import query

class TestQuery(unittest.TestCase):
    def test_query_init(self):
        query_terms = ["term1", "term2"]
        query_weights = {"term1": 0.5, "term2": 0.5}
        q = query.Query(query_terms, query_weights)
        self.assertEqual(q.query_terms, query_terms)
        self.assertEqual(q.query_weights, query_weights)

    def test_query_init_invalid(self):
        query_terms = ["term1", "term2"]
        query_weights = {"term1": 0.5}
        with self.assertRaises(ValueError):
            query.Query(query_terms, query_weights)

    def test_query_calculate_ranking(self):
        q = query.Query(["term1", "term2"], {"term1": 0.5, "term2": 0.5})
        term_freqs = {"term1": 10, "term2": 20}
        self.assertEqual(q.calculate_ranking(term_freqs), 4.773)

    def test_query_repr(self):
        q = query.Query(["term1", "term2"], {"term1": 0.5, "term2": 0.5})
        self.assertEqual(repr(q), "Query(query_terms=['term1', 'term2'], query_weights={'term1': 0.5, 'term2': 0.5})")

if __name__ == "__main__":
    unittest.main()
