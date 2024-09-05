import os
import pymupdf
from app import Config

def read_pdf(path: str, name: str):
    file_path = os.path.join(Config.FILE_STORAGE_LOCATION, path, name)
    try:
        return pymupdf.open(file_path)
    except Exception as e:
        print(f'Failed to read local file {file_path}: {e}')
        return None    
