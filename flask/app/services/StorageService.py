import logging
logger = logging.getLogger()

import os
import mimetypes
from pathlib import Path
import pymupdf
from app import Config

def read_pdf(path: str, name: str):
    file_path = os.path.join(Config.FILE_STORAGE_LOCATION, path, name)
    try:
        return pymupdf.open(file_path)
    except Exception as e:
        logger.error(f'Failed to read local file {str(file_path)}: {e}')
        return None
    
def for_each_pdf(method):
    try:
        for root, _, files in os.walk(Config.FILE_STORAGE_LOCATION):
            if root is None:
                logger.error("Root directory is None.")
                continue

            for file_name in files:
                if file_name is None:
                    logger.error("File name is None.")
                    continue

                file_path = Path(root) / file_name
                if is_pdf(file_path):
                    directory_path = str(file_path.parent)  # Convert Path object to string
                    method(directory_path, file_name)  # Execute the method with directory path and file name
    except Exception as e:
        logger.error(f"An error occurred during PDF processing: {str(e)}")

def is_pdf(path):
    try:
        if path is None:
            raise ValueError("Path is None.")

        return not path.is_dir() and (
            mimetypes.guess_type(str(path))[0] == 'application/pdf' or path.suffix.lower() == '.pdf'
        )
    except Exception as e:
        logger.error(f"An error occurred while checking if file is a PDF: {str(e)}")
        return False