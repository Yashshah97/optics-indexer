# Usage

```python
import optics_indexer
```

Each module is self-contained; see docstrings for the API:

- `optics_indexer.indexer` — Main indexer class for building and querying the inverted index
- `optics_indexer.document` — Class representing a lens system or other document to be indexed
- `optics_indexer.query` — Class representing a query to search the index, with ranking logic
- `optics_indexer.inverted_index` — Data structure for efficient storage and retrieval of indexed documents
- `optics_indexer.test_indexer` — Unit tests for the indexer class and related functionality
- `optics_indexer.core` — main domain logic and public entry points
