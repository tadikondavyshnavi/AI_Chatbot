from database.database import SessionLocal
from database.crud import get_all_chats, get_chat_by_session_id, get_messages_by_session
from chatbot.chatbot import get_chatbot_engine
from utils.logger import app_logger

class ChatService:
    @staticmethod
    def get_chat_history(limit: int = 50):
        db = SessionLocal()
        try:
            return get_all_chats(db, limit)
        finally:
            db.close()

    @staticmethod
    def get_messages(session_id: str):
        db = SessionLocal()
        try:
            return get_messages_by_session(db, session_id)
        finally:
            db.close()
            
    @staticmethod
    def start_new_chat(title: str = "New Conversation") -> str:
        engine = get_chatbot_engine()
        return engine.start_new_session(title)

    @staticmethod
    def process_message(session_id: str, message: str):
        engine = get_chatbot_engine()
        conversation = engine.get_conversation(session_id)
        return conversation.process_message(message)
