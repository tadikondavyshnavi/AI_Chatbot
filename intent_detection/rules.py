import re

INTENT_RULES = {
    "Greeting": [r"\bhello\b", r"\bhi\b", r"\bhey\b", r"\bgood morning\b"],
    "Pricing": [r"\bcost\b", r"\bprice\b", r"\bpricing\b", r"\bhow much\b"],
    "Order Status": [r"\btrack\b", r"\bwhere is my order\b", r"\bstatus\b"],
    "Refund": [r"\brefund\b", r"\breturn\b", r"\bmoney back\b"]
}

def classify_by_rules(user_input: str) -> str:
    """Attempts to classify intent using regex rules."""
    user_input_lower = user_input.lower()
    for intent, patterns in INTENT_RULES.items():
        for pattern in patterns:
            if re.search(pattern, user_input_lower):
                return intent
    return None
