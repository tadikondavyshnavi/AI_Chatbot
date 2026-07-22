from analytics.analytics_engine import get_core_metrics

def generate_summary_report():
    metrics = get_core_metrics()
    return f"""
    # AI Customer Support Analytics Report
    
    - Total Documents Indexed: {metrics['total_documents']}
    - Total Chats: {metrics['total_chats']}
    - Total User Queries: {metrics['total_messages']}
    """
