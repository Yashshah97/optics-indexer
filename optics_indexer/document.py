"""
Module for representing documents to be indexed.

A Document represents a single item in the optics search index. This can be a lens system or any other object that has attributes relevant for searching.
"""

class Document:
    """
    A document to be indexed by the Optics Search Indexer.

    Attributes:
        id (str): Unique identifier of the document.
        name (str): Human-readable name of the document.
        description (str): Brief description of the document.
        tags (list[str]): List of keywords associated with the document.
    """

    def __init__(self, id, name, description, tags=None):
        """
        Initialize a new Document.

        Args:
            id (str): Unique identifier of the document.
            name (str): Human-readable name of the document.
            description (str): Brief description of the document.
            tags (list[str], optional): List of keywords associated with the document. Defaults to an empty list.
        """
        self.id = id
        self.name = name
        self.description = description
        self.tags = tags if tags is not None else []

    def __repr__(self):
        return f"Document(id='{self.id}', name='{self.name}')"

    def to_dict(self):
        """
        Convert the Document to a dictionary.

        Returns:
            dict: Dictionary representation of the Document.
        """
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "tags": self.tags
        }
