import logging
logger = logging.getLogger(__name__)

import os
import mimetypes
from pathlib import Path
from app import Config
    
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
                    method(str(file_path.parent), file_name)  # Execute the method with directory path and file name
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