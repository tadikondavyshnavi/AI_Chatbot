def validate_response(response: str, context: str) -> bool:
    """
    Validates if the response seems grounded in the context.
    A very basic implementation for hallucination prevention.
    """
    if "I don't know" in response or "I am currently unable" in response:
        return True # It's valid to admit not knowing
        
    # Real implementation would use an LLM or NLI model to check entailment
    return True 
