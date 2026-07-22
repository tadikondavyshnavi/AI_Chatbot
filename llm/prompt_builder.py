from config.prompts import SYSTEM_PROMPT, INTENT_DETECTION_PROMPT, SENTIMENT_ANALYSIS_PROMPT

def build_rag_prompt(context: str, question: str) -> str:
    """Builds the final prompt for the LLM based on retrieved context."""
    return SYSTEM_PROMPT.format(context=context, question=question)

def build_intent_prompt(user_input: str) -> str:
    """Builds the prompt for intent detection."""
    return INTENT_DETECTION_PROMPT.format(user_input=user_input)

def build_sentiment_prompt(user_input: str) -> str:
    """Builds the prompt for sentiment analysis."""
    return SENTIMENT_ANALYSIS_PROMPT.format(user_input=user_input)
