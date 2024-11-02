import logging
logger = logging.getLogger(__name__)

import os
import pymupdf

def get_pdf_document(path, name):
    file_path = os.path.join(path, name)
    return pymupdf.open(file_path)

