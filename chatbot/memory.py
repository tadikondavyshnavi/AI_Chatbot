from database.database import SessionLocal
from database.crud import get_messages_by_session
from utils.logger import app_logger

class ConversationMemory:
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.messages = []
        self._load_history()

    def _load_history(self):
        """Loads previous conversation history from database."""
        db = SessionLocal()
        try:
            db_messages = get_messages_by_session(db, self.session_id)
            self.messages = [{"role": msg.role, "content": msg.content} for msg in db_messages]
            app_logger.info(f"Loaded {len(self.messages)} messages for session {self.session_id}")
        except Exception as e:
            app_logger.error(f"Failed to load history for session {self.session_id}: {e}")
        finally:
            db.close()

    def add_message(self, role: str, content: str):
        """Adds a message to the in-memory history."""
        self.messages.append({"role": role, "content": content})

    def get_context_string(self, limit: int = 5) -> str:
        """Returns the recent conversation history as a formatted string."""
        if not self.messages:
            return ""
            
        recent_messages = self.messages[-limit:]
        history_str = ""
        for msg in recent_messages:
            role = "Customer" if msg["role"] == "user" else "Assistant"
            history_str += f"{role}: {msg['content']}\n"
        return history_str
