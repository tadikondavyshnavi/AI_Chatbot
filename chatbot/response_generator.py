from database.database import SessionLocal
from database.crud import add_message
from chatbot.memory import ConversationMemory
from intent_detection.classifier import detect_intent
from sentiment.sentiment_analysis import analyze_sentiment
from rag.rag_pipeline import get_rag_pipeline
from quality_control.confidence_score import calculate_confidence
from quality_control.safety_filter import is_safe_input
from quality_control.response_validator import validate_response
from utils.logger import app_logger

class ResponseGenerator:
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.memory = ConversationMemory(session_id)
        self.rag_pipeline = get_rag_pipeline()

    def generate(self, user_message: str):
        """Generates a complete response, including intent and sentiment analysis."""
        app_logger.info(f"Generating response for session {self.session_id}")
        
        # 1. Safety Check
        if not is_safe_input(user_message):
            app_logger.warning("Unsafe input detected.")
            return {
                "response": "I cannot process this request as it violates safety policies.",
                "intent": "Blocked",
                "sentiment": "Neutral",
                "confidence": 1.0,
                "citations": []
            }

        import concurrent.futures

        # Generate contextual query first
        contextual_query = f"Previous Conversation:\n{self.memory.get_context_string(limit=3)}\n\nCurrent Question: {user_message}"
        
        try:
            with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
                # 2. Analyze User Message concurrently
                intent_future = executor.submit(detect_intent, user_message)
                sentiment_future = executor.submit(analyze_sentiment, user_message)
                
                # 4. Generate Response using RAG concurrently
                rag_future = executor.submit(self.rag_pipeline.generate_answer, contextual_query, False)
                
                intent = intent_future.result()
                sentiment = sentiment_future.result()
                rag_response, citations = rag_future.result()
            
            # 3. Add user message to DB and Memory
            self._save_message("user", user_message, intent, sentiment)
            self.memory.add_message("user", user_message)
            
            # Simple heuristic confidence (in a real app, retrieve_context would be called explicitly to get docs)
            confidence = 0.85 # Placeholder
            
            if not validate_response(rag_response, ""):
                rag_response = "I am not confident in my answer based on the available knowledge."
                confidence = 0.2

            # 5. Add assistant message to DB and Memory
            self._save_message("assistant", rag_response, confidence_score=confidence)
            self.memory.add_message("assistant", rag_response)

            return {
                "response": rag_response,
                "intent": intent,
                "sentiment": sentiment,
                "confidence": confidence,
                "citations": citations
            }
        except Exception as e:
            app_logger.error(f"Failed to generate response: {e}")
            return {
                "response": "An error occurred while generating the response.",
                "intent": intent,
                "sentiment": sentiment,
                "confidence": 0.0,
                "citations": []
            }

    def _save_message(self, role: str, content: str, intent: str = None, sentiment: str = None, confidence_score: float = None):
        """Saves a message to the database."""
        db = SessionLocal()
        try:
            add_message(
                db=db,
                session_id=self.session_id,
                role=role,
                content=content,
                intent=intent,
                sentiment=sentiment,
                confidence_score=confidence_score
            )
        except Exception as e:
            app_logger.error(f"Failed to save message to DB: {e}")
        finally:
            db.close()
