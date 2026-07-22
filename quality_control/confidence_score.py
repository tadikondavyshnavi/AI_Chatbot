def calculate_confidence(retrieved_docs: list[dict]) -> float:
    """Calculates a heuristic confidence score based on retrieval scores."""
    if not retrieved_docs:
        return 0.0
        
    # FAISS returns L2 distance by default (lower is better)
    # This is a very simplified heuristic for demonstration purposes
    scores = [doc["score"] for doc in retrieved_docs]
    min_score = min(scores)
    
    # Normalize (assuming 0 is perfect match, and >2 is poor match)
    confidence = max(0.0, 1.0 - (min_score / 2.0))
    return round(confidence, 2)
