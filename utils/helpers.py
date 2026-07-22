from utils.logger import app_logger

def safe_execute(func, default_return=None):
    """
    Safely executes a function and catches exceptions.
    Logs the error and returns a default value.
    """
    try:
        return func()
    except Exception as e:
        app_logger.error(f"Error executing {func.__name__}: {str(e)}")
        return default_return
