import logging
logger = logging.getLogger(__name__)

import pymupdf

def expand_bbox(bbox, upwards: bool, margin: int):
    x0, y0, x1, y1 = bbox
    
    if upwards:
        y0 -= margin
    else:
        y1 += margin
    
    return (x0, y0, x1, y1)

def redact_bbox_from_page(page, bbox):
    if page is None or bbox is None:
        return page
    
    try:
        rect = pymupdf.Rect(bbox)
        page.add_redact_annot(rect, fill=(0, 0, 0))
        page.apply_redactions()
    except Exception as e:
        logger.error(f'Error details: {e}')
        logger.error(f'Could not redact table on page {page.number}')
    return page

def replace_page_in_pdf(pdf_document, page_number, new_page):
    # Create a temporary PDF to hold the new page
    temp_pdf = pymupdf.open()
    temp_pdf.insert_page(-1, text=new_page.get_text("text"))
    new_page_data = temp_pdf.convert_to_pdf()

    # Replace the old page with the new page
    pdf_document.delete_page(page_number)
    pdf_document.insert_pdf(pymupdf.open("pdf", new_page_data), from_page=0, to_page=0, start_at=page_number)
    temp_pdf.close()

