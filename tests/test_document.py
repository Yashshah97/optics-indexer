import unittest
from optics_indexer import document

class TestDocument(unittest.TestCase):

    def test_document_init(self):
        doc = document.Document("id", "name", "description")
        self.assertEqual(doc.id, "id")
        self.assertEqual(doc.name, "name")
        self.assertEqual(doc.description, "description")

    def test_document_tags_default(self):
        doc = document.Document("id", "name", "description")
        self.assertEqual(doc.tags, [])

    def test_document_tags_set(self):
        tags = ["tag1", "tag2"]
        doc = document.Document("id", "name", "description", tags)
        self.assertEqual(doc.tags, tags)

    def test_document_repr(self):
        doc = document.Document("id", "name", "description")
        self.assertEqual(repr(doc), "Document(id='id', name='name')")

    def test_document_to_dict(self):
        doc = document.Document("id", "name", "description")
        self.assertEqual(doc.to_dict(), {
            "id": "id",
            "name": "name",
            "description": "description",
            "tags": []
        })

if __name__ == "__main__":
    unittest.main()
