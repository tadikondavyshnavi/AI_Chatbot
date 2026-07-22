from services.analytics_service import AnalyticsService

def get_core_metrics():
    """Fetches core metrics for the analytics dashboard."""
    return AnalyticsService.get_dashboard_metrics()
