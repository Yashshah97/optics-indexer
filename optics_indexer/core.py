"""
Optics Search Indexer core module.

This module contains the main domain logic and public entry points of the Optics Search Indexer.
It provides classes and functions for building an inverted-index search engine with ranking.
"""

from typing import Dict, List, Set
import bisect


class Lens:
    def __init__(self, name: str):
        self.name = name

    def get_id(self) -> int:
        return hash((self.__class__, self.name))


class System:
    def __init__(self, lenses: List[Lens]):
        self.lenses = lenses
        self.index: Dict[int, Set[Lens]] = {}
        self.build_index()

    def build_index(self):
        for lens in self.lenses:
            index_id = lens.get_id()
            if index_id not in self.index:
                self.index[index_id] = set()
            self.index[index_id].add(lens)

    def search(self, query: str) -> List[Lens]:
        """
        Search the system for lenses matching the given query.

        Args:
            query (str): The search query.

        Returns:
            List[Lens]: A list of lenses that match the query.
        """
        query_id = hash((self.__class__, query))
        matches: Set[Lens] = set()
        for index_id, lens_set in self.index.items():
            if bisect.bisect_left(list(lens_set), (query_id,)) < len(lens_set):
                matches.update(lens_set)
        return list(matches)


def main():
    # Example usage:
    lenses = [Lens("Lens 1"), Lens("Lens 2")]
    system = System(lenses)
    results = system.search("Lens 1")
    print(results)  # Output: [Lens 1]


if __name__ == "__main__":
    main()
