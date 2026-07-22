from intent_detection.rules import classify_by_rules
from llm.llm_factory import LLMFactory
from llm.prompt_builder import build_intent_prompt
from llm.response_parser import parse_intent_response
from utils.logger import app_logger

def detect_intent(user_input: str) -> str:
    """Detects the intent of a user message."""
    # 1. Try rule-based classification first (faster)
    intent = classify_by_rules(user_input)
    if intent:
        return intent
        
    # 2. Return default if rules fail to prevent slow LLM fallback
    return "General Question"
