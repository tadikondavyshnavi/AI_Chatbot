from chatbot.conversation import Conversation
from database.database import SessionLocal
from database.crud import create_chat, get_chat_by_session_id
from utils.logger import app_logger
import uuid

class ChatbotEngine:
    """Main interface for managing chatbot sessions."""
    
    def __init__(self):
        pass

    def start_new_session(self, title: str = "New Conversation") -> str:
        """Starts a new chat session and returns the session ID."""
        db = SessionLocal()
        try:
            chat = create_chat(db, title=title)
            app_logger.info(f"Started new chat session: {chat.session_id}")
            return chat.session_id
        except Exception as e:
            app_logger.error(f"Failed to start new session: {e}")
            return str(uuid.uuid4()) # Fallback
        finally:
            db.close()
            
    def get_conversation(self, session_id: str) -> Conversation:
        """Gets a conversation instance for a session ID."""
        return Conversation(session_id)

def get_chatbot_engine():
    return ChatbotEngine()
