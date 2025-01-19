import logging
logger = logging.getLogger(__name__)

import pymupdf
import re
import traceback

# from app.services.PDFService.components.tables import get_table_htmls
from app.services.PDFService.utils.helpers import redact_bbox_from_page, replace_page_in_pdf

from app.services.PDFService.components.TATRsource import TableExtractionPipeline
import torch
from transformers import TableTransformerForObjectDetection, AutoModelForObjectDetection

device = "cuda" if torch.cuda.is_available() else "cpu"
model_det = AutoModelForObjectDetection.from_pretrained("microsoft/table-transformer-detection", revision="no_timm").to(device)
structure_model = TableTransformerForObjectDetection.from_pretrained("microsoft/table-structure-recognition-v1.1-all").to(device)
pipe = TableExtractionPipeline(device, device, det_model=model_det, str_model=structure_model, zoom=4)

def find_caption(page, bbox, margin=30):
    """
    Finds text above or below a bbox (starting with Table, Figure, or Chart) in a PDF.

    Args:
        page (fitz.Page): The page object from PyMuPDF.
        bbox (tuple): A bounding box in the form (x0, y0, x1, y1).
        margin (int, optional): The margin above and below the bbox to search. Defaults to 25.

    Returns:
        tuple: A tuple containing the caption text and its bounding box, or (None, None) if no caption is found.
    """
    # Define search regions
    x0, y0, x1, y1 = bbox
    page_height = page.rect.height
    above_box = pymupdf.Rect(x0, max(0, y0 - margin), x1, y0)  # Ensure y0-margin is not negative
    below_box = pymupdf.Rect(x0, y1, x1, min(page_height, y1 + margin))

    # Helper function to extract and filter text
    def extract_and_filter_text(region):
        if region.width <= 0 or region.height <= 0:
            return None, None

        try:
            blocks = page.get_text("blocks", clip=region)
            for block in blocks:
                # Unpack block and extract text
                bx0, by0, bx1, by1, text = block[:5]
                if re.search(r'^\s*(Table|Fig(ure)?|Chart)\s*\d+', text, re.IGNORECASE):
                    return text.strip(), (bx0, by0, bx1, by1)
        except Exception as e:
            print(f"Error during text extraction: {e}")
            return None, None

        return None, None

    # Search above and below
    caption_above, bbox_above = extract_and_filter_text(above_box)
    caption_below, bbox_below = extract_and_filter_text(below_box)

    # Select the most likely caption
    if caption_above and caption_below:
        # Prioritize based on proximity
        if (y0 - above_box.y0) < (below_box.y1 - y1):
            return caption_above, bbox_above
        else:
            return caption_below, bbox_below
    elif caption_above:
        return caption_above, bbox_above
    elif caption_below:
        return caption_below, bbox_below

    return None, None

def extract_images_and_captions(page, page_num):
    captions = []

    # Step 1: Find images using PyMuPDF's get_images method
    image_list = page.get_images(full=True)
    for img_index, img in enumerate(image_list):
        img_bbox = page.get_image_bbox(img, transform=False)
        caption, caption_bbox = find_caption(page, img_bbox)
        
        if caption is None or len(caption) == 0:
            continue
        
        captions.append({"text": caption, "page_number": page_num})
        page = redact_bbox_from_page(page, caption_bbox)
        
    return captions, page

def extract_tables_from_pdf_page(page, page_num):
    extracted_tables = pipe.extract(page, out_html=True)
    # htmls, bboxes = get_table_htmls(page, path, page_num)

    tables = []
    for table in extracted_tables:
        html = table['html']
        bbox = table['bbox']
        
        caption, caption_bbox = find_caption(page, bbox)
        
        text = f"""
        {caption if caption is not None else ""}
        {html if html is not None else ""}
        """.strip()
        
        if text is None or len(text) == 0:
            continue
        
        # Add to tables list as a dictionary
        tables.append({
            "text": text,
            "page_number": page_num
        })
        
        page = redact_bbox_from_page(page, bbox)
        page = redact_bbox_from_page(page, caption_bbox)

    return tables, page

def remove_tables_and_image_captions(pdf, page_offset):
    all_tables = []
    all_captions = []
    tables = []
    captions = []

    for page_num in range(pdf.page_count):
        page = pdf.load_page(page_num)
        
        try:
            tables, page = extract_tables_from_pdf_page(page, page_num + page_offset)
        except Exception as e:
            logger.error(f"An error occured while extracting tables from page {page_num + page_offset} of report {pdf.name}: {e}")
            print(traceback.format_exc())
            
        try:
            captions, page = extract_images_and_captions(page, page_num + page_offset)
        except Exception as e:
            logger.error(f"An error occured while extracting image captions from page {page_num + page_offset} of report {pdf.name}: {e}")
            print(traceback.format_exc())

        if tables:
            all_tables.extend(tables)
            
        if captions:
            all_captions.extend(captions)
            
        if tables or captions:
            replace_page_in_pdf(pdf, page_num, page)

    return all_tables, all_captions, pdf