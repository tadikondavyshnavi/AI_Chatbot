from sentiment.emotion_detector import detect_emotion
from llm.llm_factory import LLMFactory
from llm.prompt_builder import build_sentiment_prompt
from llm.response_parser import parse_sentiment_response
from utils.logger import app_logger

def analyze_sentiment(user_input: str) -> str:
    """Analyzes the sentiment of a user message."""
    # Try basic rule-based detection first
    emotion = detect_emotion(user_input)
    if emotion:
        return emotion
        
    # Return default if rules fail to prevent slow LLM fallback
    return "Neutral"
