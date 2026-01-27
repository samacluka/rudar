import logging
logger = logging.getLogger(__name__)

import os
import requests
import pymupdf

from app.config import Config
from app.models import Report
from app.utils.url_util import get_spring_url

class PDFIO:
    
    def __init__(self, report: Report):
        self.report = report
        self.file_path = os.path.join(Config.FILE_STORAGE_LOCATION, report.name)
        self._pdf_document = None

    def fetch_pdf_document(self):
        """Fetch PDF document from Spring Boot API"""
        try:
            base_url = get_spring_url()
            url = f"{base_url}/api/reports/download"
            
            params = {"report_id": self.report.id}
            headers = {"X-API-KEY": Config.SPRING_API_KEY}
            
            response = requests.get(
                url, 
                headers=headers, 
                params=params,
                stream=True
            )
            
            if response.status_code == 200:
                content_type = response.headers.get('Content-Type', '')
                if 'application/pdf' not in content_type:
                    logger.warning(f"Unexpected content type: {content_type} for report ID:{self.report.id}")
                
                content_disposition = response.headers.get('Content-Disposition', '')
                if 'filename=' in content_disposition:
                    filename = content_disposition.split('filename=')[1].strip('"')
                    logger.debug(f"Received filename from server: {filename}")
                
                return response
            elif response.status_code == 404:
                logger.warning(f"Report not found with ID:{self.report.id}")
                return None
            elif response.status_code == 400:
                logger.warning(f"Bad request for report ID:{self.report.id}")
                return None
            else:
                logger.warning(f"Failed to get report with ID:{self.report.id}, status: {response.status_code}, response: {response.text[:100]}")
                return None
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Network error while getting report with ID:{self.report.id}: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error while getting report with ID:{self.report.id}: {str(e)}")
            return None

    def save_pdf_document(self, response):
        """Save PDF content from response to local disk"""
        try:
            filename = self.report.name
            if not filename.lower().endswith('.pdf'):
                filename += '.pdf'
                
            os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
            
            with open(self.file_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
            
            logger.debug(f"PDF saved to: {self.file_path} (size: {os.path.getsize(self.file_path)} bytes)")
            return self.file_path
        except Exception as e:
            logger.error(f"Failed to save PDF document: {str(e)}")
            raise

    def open_pdf_document(self):
        """Open saved PDF document using PyMuPDF"""
        try:
            filename = self.report.name
            if not filename.lower().endswith('.pdf'):
                filename += '.pdf'
            
            if not os.path.exists(self.file_path):
                raise FileNotFoundError(f"PDF file not found: {self.file_path}")
            
            pdf_document = pymupdf.open(self.file_path)
            self._pdf_document = pdf_document
            
            logger.debug(f"PDF opened successfully: {self.file_path}")
            return pdf_document
        except Exception as e:
            logger.error(f"Failed to open PDF document: {str(e)}")
            raise

    def close_pdf_document(self):
        """Close the PyMuPDF document if it's open"""
        if self._pdf_document:
            try:
                self._pdf_document.close()
                self._pdf_document = None
                logger.debug("PyMuPDF document closed")
            except Exception as e:
                logger.warning(f"Failed to close PDF document: {str(e)}")

    def delete_pdf_document(self):
        """Delete the PDF file from local disk"""
        try:
            filename = self.report.name
            if not filename.lower().endswith('.pdf'):
                filename += '.pdf'
            
            if os.path.exists(self.file_path):
                os.remove(self.file_path)
                logger.debug(f"PDF deleted: {self.file_path}")
                return True
            else:
                logger.warning(f"PDF file not found for deletion: {self.file_path}")
                return False
        except Exception as e:
            logger.error(f"Failed to delete PDF document: {str(e)}")
            return False

    def get_pdf_document(self):
        """Main method to fetch, save, open, and delete PDF document"""
        pdf_doc = None
        try:
            response = self.fetch_pdf_document()
            if response is None:
                logger.error(f"Failed to fetch PDF for report ID: {self.report.id}")
                return None
            
            self.save_pdf_document(response)
            
            pdf_doc = self.open_pdf_document()
            
            logger.info(f"Successfully got+saved PDF for report: {self.report.name}")
            
        except Exception as e:
            logger.error(f"Failed to get PDF document for report {self.report.id}: {str(e)}")
            return None
        
        return pdf_doc