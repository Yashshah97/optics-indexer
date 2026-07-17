# Architecture Plan

- `optics_indexer/indexer.py` — Main indexer class for building and querying the inverted index
- `optics_indexer/document.py` — Class representing a lens system or other document to be indexed
- `optics_indexer/query.py` — Class representing a query to search the index, with ranking logic
- `optics_indexer/inverted_index.py` — Data structure for efficient storage and retrieval of indexed documents
- `optics_indexer/test_indexer.py` — Unit tests for the indexer class and related functionality
- `optics_indexer/core.py` — main domain logic and public entry points
