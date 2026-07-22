import re

def clean_text(text: str) -> str:
    """Cleans up text by removing extra whitespace and special characters."""
    # Replace multiple newlines with a single newline
    text = re.sub(r'\n+', '\n', text)
    # Replace multiple spaces with a single space
    text = re.sub(r' +', ' ', text)
    # Strip leading/trailing whitespace
    return text.strip()
