from database.database import SessionLocal, init_db
from database.crud import log_event, create_chat, add_message
from utils.logger import app_logger

def seed_database():
    """Seeds the database with initial sample data if empty."""
    init_db()
    db = SessionLocal()
    
    try:
        # Check if we already have data
        from models.chat import Chat
        if db.query(Chat).first():
            app_logger.info("Database already seeded.")
            return

        app_logger.info("Seeding database with sample data...")
        
        # Log some events
        log_event(db, "system_start")
        
        # Create a sample chat
        chat = create_chat(db, title="Sample Welcome Chat")
        
        # Add messages
        add_message(
            db, 
            session_id=chat.session_id, 
            role="user", 
            content="Hello, what can you do?", 
            intent="Greeting", 
            sentiment="Neutral"
        )
        
        add_message(
            db, 
            session_id=chat.session_id, 
            role="assistant", 
            content="Hello! I am your AI Customer Support Assistant. I can help you with product information, orders, technical support, and more.", 
            confidence_score=0.98
        )
        
        app_logger.info("Database seeded successfully.")
    except Exception as e:
        app_logger.error(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
