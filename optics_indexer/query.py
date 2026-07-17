from typing import Dict, List, Tuple
import math

class Query:
    """
    Class representing a query to search the index, with ranking logic.
    
    Attributes:
        query_terms (List[str]): Terms in the query.
        query_weights (Dict[str, float]): Weights of each term in the query.
        
    Methods:
        calculate_ranking: Calculate ranking score for a document based on query weights and term frequencies.
    """

    def __init__(self, query_terms: List[str], query_weights: Dict[str, float]):
        """
        Initialize Query object with query terms and their corresponding weights.

        Args:
            query_terms (List[str]): Terms in the query.
            query_weights (Dict[str, float]): Weights of each term in the query.
        
        Raises:
            ValueError: If number of query terms does not match number of query weights.
        """
        if len(query_terms) != len(query_weights):
            raise ValueError("Number of query terms must match number of query weights")
        self.query_terms = query_terms
        self.query_weights = query_weights

    def calculate_ranking(self, term_freqs: Dict[str, float]) -> float:
        """
        Calculate ranking score for a document based on query weights and term frequencies.

        Args:
            term_freqs (Dict[str, float]): Frequencies of each term in the document.
        
        Returns:
            float: Ranking score of the document.
        """
        ranking_score = 0
        for term, weight in self.query_weights.items():
            if term in term_freqs:
                ranking_score += weight * math.log10(term_freqs[term] + 1)
        return ranking_score

    def __repr__(self) -> str:
        return f"Query(query_terms={self.query_terms}, query_weights={self.query_weights})"
