import sys
import os
from loguru import logger
from config.settings import settings

def setup_logger():
    """Configures the Loguru logger."""
    
    # Remove default logger
    logger.remove()
    
    # Add console logger
    logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level=settings.LOG_LEVEL,
        colorize=True
    )
    
    # Add file loggers
    app_log_path = os.path.join(settings.LOGS_DIR, "app.log")
    error_log_path = os.path.join(settings.LOGS_DIR, "error.log")
    
    logger.add(app_log_path, rotation="10 MB", level="INFO")
    logger.add(error_log_path, rotation="10 MB", level="ERROR")
    
    return logger

# Create a global logger instance
app_logger = setup_logger()
