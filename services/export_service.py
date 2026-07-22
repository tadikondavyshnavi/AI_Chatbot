import pandas as pd
from services.chat_service import ChatService
from services.analytics_service import AnalyticsService

class ExportService:
    @staticmethod
    def export_chat_history_to_csv(session_id: str, filepath: str):
        messages = ChatService.get_messages(session_id)
        data = []
        for msg in messages:
            data.append({
                "Role": msg.role,
                "Content": msg.content,
                "Intent": msg.intent,
                "Sentiment": msg.sentiment,
                "Timestamp": msg.created_at
            })
        df = pd.DataFrame(data)
        df.to_csv(filepath, index=False)
        return filepath
