from llm.groq_client import get_groq_client

class LLMFactory:
    """Factory to potentially support multiple LLM backends in the future."""
    
    @staticmethod
    def get_llm():
        """Returns the configured LLM client."""
        # Currently hardcoded to Groq, but could be extended to OpenAI, Anthropic, etc.
        return get_groq_client()
