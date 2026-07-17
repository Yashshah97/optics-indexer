# Optics Search Indexer

This is a Python-based search indexer designed to efficiently query complex optical systems, leveraging an inverted index to rank results based on relevance. Built with performance and usability in mind, the Optics Search Indexer provides a robust framework for searching large datasets of lens configurations and ray tracing simulations. With comprehensive testing and documentation, this project offers a reliable foundation for applications requiring fast and accurate search capabilities.

## What makes it unique

Combines lens systems and ray tracing with an inverted-index search engine with ranking — a niche where few ready-made tools exist.

## Features

- **`optics_indexer/indexer.py`** — Main indexer class for building and querying the inverted index
- **`optics_indexer/document.py`** — Class representing a lens system or other document to be indexed
- **`optics_indexer/query.py`** — Class representing a query to search the index, with ranking logic
- **`optics_indexer/inverted_index.py`** — Data structure for efficient storage and retrieval of indexed documents
- **`optics_indexer/test_indexer.py`** — Unit tests for the indexer class and related functionality
- **`optics_indexer/core.py`** — main domain logic and public entry points

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/optics-indexer.git
cd optics-indexer

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
optics-indexer/
├── optics_indexer/
│   ├── indexer.py
│   ├── document.py
│   ├── query.py
│   ├── inverted_index.py
│   ├── test_indexer.py
│   ├── core.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **optics** · Archetype: **indexer** ·
Built autonomously by JARVIS on 2026-07-17. MIT licensed.
