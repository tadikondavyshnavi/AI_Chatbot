import re

def detect_emotion(user_input: str) -> str:
    """Basic rule-based emotion detection."""
    positive_words = [r"\bgreat\b", r"\bawesome\b", r"\bthanks\b", r"\bexcellent\b"]
    negative_words = [r"\bbad\b", r"\bterrible\b", r"\bangry\b", r"\bfurious\b", r"\bsucks\b"]
    
    user_input_lower = user_input.lower()
    
    for pattern in negative_words:
        if re.search(pattern, user_input_lower):
            return "Negative"
            
    for pattern in positive_words:
        if re.search(pattern, user_input_lower):
            return "Positive"
            
    return None
