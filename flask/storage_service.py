import os
import pymupdf
from azure.storage.blob import BlobServiceClient
from io import BytesIO

FILE_STORAGE_TYPE = os.getenv('FILE_STORAGE_TYPE', 'local')
AZURE_CONNECTION_STRING = os.getenv('AZURE_CONNECTION_STRING')
AZURE_CONTAINER_NAME = os.getenv('AZURE_CONTAINER_NAME')

def read_pdf(file_name):
    if FILE_STORAGE_TYPE == 'local':
        file_path = os.path.join(os.getenv('PDF_DIRECTORY'), file_name)
        return read_pdf_local(file_path)
    elif FILE_STORAGE_TYPE == 'azure':
        return read_pdf_azure(file_name)
    else:
        print(f'Invalid STORAGE_TYPE ({FILE_STORAGE_TYPE}) env variable.')
        return None

def read_pdf_local(file_path):
    try:
        return pymupdf.open(file_path)
    except Exception as e:
        print(f'Failed to read local file {file_path}.')
        return None

def read_pdf_azure(file_name):
    try:
        blob_service_client = BlobServiceClient.from_connection_string(AZURE_CONNECTION_STRING)
        blob_client = blob_service_client.get_blob_client(container=AZURE_CONTAINER_NAME, blob=file_name)
        
        blob_data = blob_client.download_blob().readall()
        return pymupdf.open(stream=BytesIO(blob_data), filetype='pdf')
    except Exception as e:
        print(f'Failed to read azure file {file_name}.')
        return None
