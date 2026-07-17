import unittest
from optics_indexer import indexer

class TestIndexer(unittest.TestCase):
    def test_init(self):
        i = indexer.Indexer()
        self.assertEqual(i.index, {})

    def test_add_lens(self):
        i = indexer.Indexer()
        params = {'focal_length': 10}
        i.add_lens('lens1', params)
        self.assertIn('lens1', i.index)
        self.assertEqual(len(i.index['lens1']), 1)

    def test_add_ray(self):
        i = indexer.Indexer()
        ray_data = {'intersection_points': [(0, 0)]}
        i.add_ray('ray1', ray_data)
        self.assertIn('ray1', i.index)
        self.assertEqual(len(i.index['ray1']), 1)

    def test_query(self):
        i = indexer.Indexer()
        params = {'focal_length': 10}
        i.add_lens('lens1', params)
        results = i.query('lens1')
        self.assertEqual(results, [params])

    def test_rank(self):
        i = indexer.Indexer()
        ray_data1 = {'intersection_points': [(0, 0), (1, 1)]}
        ray_data2 = {'intersection_points': [(0, 0)]}
        i.add_ray('ray1', ray_data1)
        i.add_ray('ray2', ray_data2)
        results = i.query('ray1')
        ranked_results = i.rank(results)
        self.assertEqual(ranked_results[0], ray_data1)

if __name__ == '__main__':
    unittest.main()
