import logging
logger = logging.getLogger(__name__)

from app.services.PDFService.utils.pdf_handler import get_pdf_document
from app.services.PDFService.components.pages import remove_useless_pages
from app.services.PDFService.components.header_footer import remove_headers_and_footers
from app.services.PDFService.components.images_tables import remove_tables_and_image_captions
from app.services.PDFService.components.chunks import get_doc_text_chunked

from app.models import Block, Report

def get_blocks_by_report(report: Report):
    return [
        Block(report_id=report.id, text="The project name is Luka", page_number=1),
        Block(report_id=report.id, text="The project is an open pit project", page_number=2)
    ]
    
    pdf_document = get_pdf_document(report.path, report.name)
    # logger.info('Removing useless pages')
    # page_offset, pdf_document = remove_useless_pages(pdf_document)
    
    page_offset = 0
    logger.info('Extracting tables and figures')
    all_tables, all_captions, pdf_document = remove_tables_and_image_captions(pdf_document, page_offset)
    
    logger.info('removing headers and footers')
    pdf_document = remove_headers_and_footers(pdf_document, page_offset)
    
    logger.info('Extracting blocks')
    all_blocks = get_doc_text_chunked(pdf_document, page_offset)
    
    all = all_blocks + all_tables + all_captions
    return [
        Block(report_id=report.id, text=block['text'], page_number=block['page_number'])
        for block in all
    ]
