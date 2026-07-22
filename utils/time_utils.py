from datetime import datetime

def get_current_timestamp() -> str:
    """Returns current timestamp in ISO format."""
    return datetime.utcnow().isoformat()

def format_timestamp(timestamp_str: str, format_string="%Y-%m-%d %H:%M:%S") -> str:
    """Formats an ISO timestamp string."""
    try:
        dt = datetime.fromisoformat(timestamp_str)
        return dt.strftime(format_string)
    except ValueError:
        return timestamp_str
