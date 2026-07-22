import os
from utils.logger import app_logger

def save_uploaded_file(uploaded_file, destination_folder: str) -> str:
    """
    Saves a Streamlit uploaded file to the specified destination.
    Returns the saved file path.
    """
    try:
        os.makedirs(destination_folder, exist_ok=True)
        file_path = os.path.join(destination_folder, uploaded_file.name)
        
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
            
        app_logger.info(f"File saved successfully: {file_path}")
        return file_path
    except Exception as e:
        app_logger.error(f"Failed to save file {uploaded_file.name}: {str(e)}")
        raise

def delete_file(file_path: str) -> bool:
    """Deletes a file if it exists."""
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            app_logger.info(f"File deleted: {file_path}")
            return True
        return False
    except Exception as e:
        app_logger.error(f"Failed to delete file {file_path}: {str(e)}")
        return False
