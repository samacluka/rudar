import logging
logger = logging.getLogger(__name__)

from typing import List

from app.services.PDFService.utils.pdf_handler import get_pdf_document
from app.services.PDFService.components.pages import remove_useless_pages
from app.services.PDFService.components.header_footer import remove_headers_and_footers
from app.services.PDFService.components.images_tables import remove_tables_and_image_captions
from app.services.PDFService.components.chunks import get_doc_text_chunked

from app.models import Block, Report

def _save_blocks(report: Report, blocks_dict: List[dict]):
    blocks = [
        Block(report_id=report.id, text=block['text'], page_number=block['page_number'])
        for block in blocks_dict
    ]
    Block.saveAll(blocks)

def get_and_save_blocks_by_report(report: Report):    
    pdf_document = get_pdf_document(report.path, report.name)
    # logger.info('Removing useless pages')
    # page_offset, pdf_document = remove_useless_pages(pdf_document)
    
    page_offset = 0
    logger.info('Extracting tables and figures')
    all_tables, all_captions, pdf_document = remove_tables_and_image_captions(pdf_document, page_offset)
    
    logger.info('removing headers and footers')
    pdf_document = remove_headers_and_footers(pdf_document, page_offset)
    
    logger.info('Extracting blocks')
    chunks = get_doc_text_chunked(pdf_document, page_offset)
    
    _save_blocks(report, all_tables + all_captions + chunks)
