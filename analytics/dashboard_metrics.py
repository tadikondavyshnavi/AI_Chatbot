from analytics.analytics_engine import get_core_metrics

def generate_kpis():
    """Generates formatted KPI dictionaries."""
    metrics = get_core_metrics()
    return [
        {"title": "Total Documents", "value": metrics["total_documents"]},
        {"title": "Total Conversations", "value": metrics["total_chats"]},
        {"title": "Total Messages", "value": metrics["total_messages"]}
    ]
