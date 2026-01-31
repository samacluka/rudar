import logging
logger = logging.getLogger(__name__)

from typing import List

from app.services.PDFService.utils.PDFIO import PDFIO
from app.services.PDFService.components.pages import remove_useless_pages
from app.services.PDFService.components.header_footer import remove_headers_and_footers
from app.services.PDFService.components.images_tables import remove_tables_and_image_captions
from app.services.PDFService.components.chunks import get_doc_text_chunked

from app.models import Block, Report

def _save_blocks(report: Report, blocks_dict: List[dict], skip_hooks: bool = False):
    blocks = [
        Block(report_id=report.id, text=block['text'], page_number=block['page_number'])
        for block in blocks_dict
    ]
    Block.saveAll(blocks, skip_hooks)

def get_and_save_blocks_by_report(report: Report):    
    pdfio = PDFIO(report)
    pdf_document = pdfio.get_pdf_document()
    
    if pdf_document is None:
        raise ValueError("Failed to get PDF Document")
    
    # logger.info('Removing useless pages')
    # page_offset, pdf_document = remove_useless_pages(pdf_document)
    
    page_offset = 0
    logger.info('Extracting tables and figures')
    all_tables, all_captions, pdf_document = remove_tables_and_image_captions(pdf_document, page_offset)
    _save_blocks(report, all_tables + all_captions, True) # save here to release memory
    
    logger.info('removing headers and footers')
    pdf_document = remove_headers_and_footers(pdf_document, page_offset)
    
    logger.info('Extracting blocks')
    chunks = get_doc_text_chunked(pdf_document, page_offset)
    _save_blocks(report, chunks)
    
    try:
        pdfio.close_pdf_document()
        pdfio.delete_pdf_document()
    except Exception as e:
        logger.warning(f"Failed to clean up PDF file: {str(e)}")
