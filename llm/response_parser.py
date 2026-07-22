def parse_intent_response(response: str) -> str:
    """Extracts the intent from the LLM response."""
    response = response.strip()
    # Simple extraction logic assuming the LLM follows the prompt
    # In a more robust system, this might use regex or strict JSON parsing
    lines = response.split('\n')
    for line in lines:
        if "Intent:" in line:
            return line.split("Intent:")[1].strip()
    
    # Fallback to just taking the first word or line if format is missed
    return response.split('\n')[0].strip()

def parse_sentiment_response(response: str) -> str:
    """Extracts the sentiment from the LLM response."""
    response = response.strip().lower()
    if "positive" in response:
        return "Positive"
    elif "negative" in response:
        return "Negative"
    else:
        return "Neutral"
