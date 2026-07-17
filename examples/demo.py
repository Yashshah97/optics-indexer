"""Demo for Optics Search Indexer."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import optics_indexer

print("Optics Search Indexer", "v" + optics_indexer.__version__)
print("modules:", [m for m in dir(optics_indexer) if not m.startswith('_')])
