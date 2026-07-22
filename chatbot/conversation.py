from chatbot.response_generator import ResponseGenerator

class Conversation:
    """Represents a single conversation session."""
    
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.generator = ResponseGenerator(session_id)

    def process_message(self, user_message: str):
        """Processes a user message and returns the full response object."""
        return self.generator.generate(user_message)
        
    def get_history(self):
        """Returns the conversation history."""
        return self.generator.memory.messages
