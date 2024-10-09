import logging
logger = logging.getLogger(__name__)

import os
import pymupdf

def get_pdf_document(path, name):
    file_path = os.path.join(path, name)
    try:
        return pymupdf.open(file_path)
    except Exception as e:
        logger.error(f'Failed to read local file {str(file_path)}: {e}')
        return None

