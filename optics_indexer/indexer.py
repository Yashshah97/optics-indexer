"""
Main indexer class for building and querying the inverted index.

Provides methods to build an inverted index of lens systems and ray tracing data.
"""

class Indexer:
    """
    Main indexer class for building and querying the inverted index.
    """

    def __init__(self):
        """
        Initialize the indexer with an empty dictionary.
        """
        self.index = {}

    def add_lens(self, name: str, params: dict) -> None:
        """
        Add a lens system to the index.

        :param name: Name of the lens system
        :param params: Parameters of the lens system (e.g. focal length)
        """
        if name not in self.index:
            self.index[name] = []
        self.index[name].append(params)

    def add_ray(self, name: str, ray_data: dict) -> None:
        """
        Add a ray tracing result to the index.

        :param name: Name of the lens system
        :param ray_data: Ray tracing data (e.g. intersection points)
        """
        if name not in self.index:
            self.index[name] = []
        self.index[name].append(ray_data)

    def query(self, name: str) -> list:
        """
        Query the index for a given lens system or ray tracing result.

        :param name: Name of the lens system or ray tracing result
        :return: List of matching parameters or ray data
        """
        return self.index.get(name, [])

    def rank(self, query_results: list) -> list:
        """
        Rank the query results based on relevance (e.g. number of intersections).

        :param query_results: List of query results
        :return: Ranked list of query results
        """
        return sorted(query_results, key=lambda x: len(x.get('intersections', [])), reverse=True)
