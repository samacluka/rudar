import os
import pymupdf
from azure.storage.blob import BlobServiceClient
from io import BytesIO
from app.config import Config

def read_pdf(path: str, name: str):
    if Config.FILE_STORAGE_TYPE == 'local':
        print("Config.PDF_DIRECTORY", Config.PDF_DIRECTORY)
        print("path", path)
        print("name", name)
        file_path = os.path.join(Config.PDF_DIRECTORY, path, name)
        return read_pdf_local(file_path)
    elif Config.FILE_STORAGE_TYPE == 'azure':
        return read_pdf_azure(name)
    else:
        print(f'Invalid STORAGE_TYPE ({Config.FILE_STORAGE_TYPE}) env variable.')
        return None

def read_pdf_local(file_path):
    try:
        return pymupdf.open(file_path)
    except Exception as e:
        print(f'Failed to read local file {file_path}.')
        return None

def read_pdf_azure(file_name):
    try:
        blob_service_client = BlobServiceClient.from_connection_string(Config.AZURE_CONNECTION_STRING)
        blob_client = blob_service_client.get_blob_client(container=Config.AZURE_CONTAINER_NAME, blob=file_name)
        
        blob_data = blob_client.download_blob().readall()
        return pymupdf.open(stream=BytesIO(blob_data), filetype='pdf')
    except Exception as e:
        print(f'Failed to read azure file {file_name}.')
        return None
