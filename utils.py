import os
from config import UPLOAD_DIR

def save_uploaded_files(uploaded_files):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    #DELETE OLD FILES
    for old_file in os.listdir(UPLOAD_DIR):
        old_path = os.path.join(UPLOAD_DIR, old_file)
        if os.path.isfile(old_path):
            os.remove(old_path)

    #SAVE NEW FILES
    saved_paths = []
    for uploaded_file in uploaded_files:
        file_path = os.path.join(UPLOAD_DIR, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        saved_paths.append(file_path)

    return saved_paths