import unittest
from optics_indexer import core


class TestCoreModule(unittest.TestCase):

    def test_Lens_get_id(self):
        lens = core.Lens("Test Lens")
        self.assertIsInstance(lens.get_id(), int)

    def test_System_build_index(self):
        lenses = [core.Lens("Lens 1"), core.Lens("Lens 2")]
        system = core.System(lenses)
        self.assertIn(system.lenses[0].get_id(), system.index)

    def test_System_search(self):
        lenses = [core.Lens("Lens 1"), core.Lens("Lens 2")]
        system = core.System(lenses)
        results = system.search("Lens 1")
        self.assertEqual(results, [lenses[0]])

if __name__ == "__main__":
    unittest.main()
