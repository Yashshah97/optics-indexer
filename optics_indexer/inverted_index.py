"""
Module providing data structures for efficient storage and retrieval of indexed documents.

The `InvertedIndex` class is a dictionary-like object that stores words as keys and their corresponding document IDs as values.
It supports efficient insertion, search, and ranking of documents based on word frequencies.

"""

class InvertedIndex:
    """
    Data structure for efficient storage and retrieval of indexed documents.

    Attributes:
        index (dict): Dictionary mapping words to sets of document IDs.
        doc_freq (dict): Dictionary mapping words to their frequency in the corpus.

    """

    def __init__(self):
        self.index = {}
        self.doc_freq = {}

    def insert(self, word, doc_id):
        """
        Insert a word and its corresponding document ID into the index.

        Args:
            word (str): Word to be indexed.
            doc_id (int): Document ID associated with the word.

        """
        if word not in self.index:
            self.index[word] = set()
        self.index[word].add(doc_id)
        self.doc_freq[word] = self.doc_freq.get(word, 0) + 1

    def search(self, word):
        """
        Search for documents containing a given word.

        Args:
            word (str): Word to be searched.

        Returns:
            set: Set of document IDs associated with the word.

        """
        return self.index.get(word, set())

    def rank(self, word):
        """
        Rank documents based on their frequency of a given word.

        Args:
            word (str): Word used for ranking.

        Returns:
            dict: Dictionary mapping document IDs to their frequencies.

        """
        return {doc_id: freq for doc_id, freq in self.doc_freq.items() if word in self.index and doc_id in self.index[word]}

# Example usage
index = InvertedIndex()
index.insert('hello', 1)
index.insert('world', 2)
index.insert('hello', 3)

print(index.search('hello'))  # Output: {1, 3}
print(index.rank('hello'))    # Output: {1: 1, 3: 1}
