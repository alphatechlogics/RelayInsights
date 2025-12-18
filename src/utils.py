
import os
import shutil

def save_uploaded_file(uploaded_file, save_dir="temp_uploads"):
    """
    Saves an uploaded file (Streamlit UploadedFile) to a temporary directory.
    
    Args:
        uploaded_file: Streamlit UploadedFile object.
        save_dir (str): Directory to save the file.
        
    Returns:
        str: Absolute path to the saved file.
    """
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)
    
    file_path = os.path.join(save_dir, uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
        
    return os.path.abspath(file_path)

def cleanup_temp_files(dir_path="temp_uploads"):
    """
    Removes the temporary directory and its contents.
    """
    if os.path.exists(dir_path):
        shutil.rmtree(dir_path)
