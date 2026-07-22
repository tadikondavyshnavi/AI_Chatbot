import os
from utils.constants import SUPPORTED_FILE_TYPES

def is_valid_file_type(filename: str) -> bool:
    """Check if the file type is supported."""
    ext = os.path.splitext(filename)[1].lower()
    return ext in SUPPORTED_FILE_TYPES

def is_valid_string(text: str) -> bool:
    """Validate that a string is not empty or None."""
    return bool(text and str(text).strip())
