from database.database import SessionLocal
from models.analytics import AnalyticsEvent
from models.chat import Chat
from models.message import Message
from models.document import Document
from sqlalchemy import func
import datetime

class AnalyticsService:
    @staticmethod
    def get_dashboard_metrics():
        db = SessionLocal()
        try:
            total_docs = db.query(Document).count()
            total_chats = db.query(Chat).count()
            total_messages = db.query(Message).count()
            
            # Intent distribution
            intents = db.query(Message.intent, func.count(Message.id)).filter(Message.intent != None).group_by(Message.intent).all()
            
            # Sentiment distribution
            sentiments = db.query(Message.sentiment, func.count(Message.id)).filter(Message.sentiment != None).group_by(Message.sentiment).all()
            
            # Additional stats
            total_chunks = db.query(func.sum(Document.chunk_count)).scalar() or 0
            avg_response_time = db.query(func.avg(AnalyticsEvent.response_time_ms)).scalar() or 0.0
            
            # Recent Activity (last 5 user messages)
            recent_msgs = db.query(Message).filter(Message.role == "user").order_by(Message.created_at.desc()).limit(5).all()
            
            def format_time(t):
                if not t:
                    return ""
                if isinstance(t, str):
                    try:
                        t = datetime.datetime.fromisoformat(t.replace('Z', '+00:00'))
                    except Exception:
                        try:
                            t = datetime.datetime.strptime(t.split('.')[0], "%Y-%m-%d %H:%M:%S")
                        except Exception:
                            return str(t)
                return t.strftime("%I:%M %p")

            recent_activity = [
                {
                    "Time": format_time(msg.created_at),
                    "User Question": msg.content,
                    "Intent": msg.intent or "Other",
                    "Sentiment": msg.sentiment or "Neutral",
                    "Status": "Processed"
                } for msg in recent_msgs
            ]
            
            # Conversations over time (last 7 days grouped by date)
            # SQLite uses strftime for date formatting.
            chats_by_date = db.query(
                func.date(Chat.created_at).label("date"), 
                func.count(Chat.id).label("count")
            ).group_by("date").order_by(func.date(Chat.created_at).desc()).limit(7).all()
            
            # Convert to dictionary (date -> count)
            conversations_over_time = {str(r[0]): r[1] for r in chats_by_date}
            
            return {
                "total_documents": total_docs,
                "total_chats": total_chats,
                "total_messages": total_messages,
                "intent_distribution": dict(intents),
                "sentiment_distribution": dict(sentiments),
                "total_chunks": int(total_chunks),
                "average_response_time": float(avg_response_time),
                "recent_activity": recent_activity,
                "conversations_over_time": conversations_over_time
            }
        finally:
            db.close()
