import os

def extract_metadata(file_path: str) -> dict:
    """Extracts basic metadata from a file."""
    return {
        "source": file_path,
        "filename": os.path.basename(file_path),
        "file_type": os.path.splitext(file_path)[1].lower()
    }
