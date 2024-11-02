import logging
logger = logging.getLogger(__name__)

import pymupdf
import io
import os
import json

from app.services.PDFService.components.tables import get_table_csvs
from app.services.PDFService.utils.helpers import redact_bbox_from_page, replace_page_in_pdf, expand_bbox

def extract_images_and_captions(page, page_num):
    caption_start_text = "Figure"
    y_threshold = 15
    x_threshold = 10

    captions = []

    # Step 1: Find images using PyMuPDF's get_images method
    image_list = page.get_images(full=True)
    for img_index, img in enumerate(image_list):
        rect = page.get_image_bbox(img, transform=False)

        # Extract possible captions (above or below the figure)
        top = rect.y0
        bottom = rect.y1
        above_bbox = (rect.x0 - x_threshold, top - y_threshold, rect.x1 + x_threshold, top)
        below_bbox = (rect.x0 - x_threshold, bottom, rect.x1 + x_threshold, bottom + y_threshold)
        page_text_above = page.get_text("text", clip=pymupdf.Rect(above_bbox)).strip()
        page_text_below = page.get_text("text", clip=pymupdf.Rect(below_bbox)).strip()

        if page_text_above and page_text_above.startswith(caption_start_text):
            captions.append({"text": page_text_above, "page_number": page_num})
            page = redact_bbox_from_page(page, above_bbox)
            
        if page_text_below and page_text_below.startswith(caption_start_text):
            captions.append({"text": page_text_below, "page_number": page_num})
            page = redact_bbox_from_page(page, below_bbox)
        
    return captions, page

def extract_tables_from_pdf_page(page, path, page_num):
    csvs, bboxes = get_table_csvs(path, page_num)
    
    caption_start_text = "Table"

    tables = []
    for i in range(len(csvs)):
        csv = csvs[i]
        bbox = bboxes[i]
        
        # Ensure the rectangle is a pymupdf.Rect object
        rect = pymupdf.Rect(*bbox)
        
        # Extract possible captions (above or below the table)
        top = rect.y0
        bottom = rect.y1
        y_threshold = 15
        page_text_above = page.get_text("text", clip=pymupdf.Rect(rect.x0, top - y_threshold, rect.x1, top)).strip()
        page_text_below = page.get_text("text", clip=pymupdf.Rect(rect.x0, bottom, rect.x1, bottom + y_threshold)).strip()
        
        caption = ""
        caption_above = False
        if page_text_above and page_text_above.startswith(caption_start_text):
            caption = page_text_above
            caption_above = True
        elif page_text_below and page_text_below.startswith(caption_start_text):
            caption = page_text_below
        
        # Add to tables list as a dictionary
        tables.append({
            "text": json.dumps({"csv": csv, "caption": caption}),
            "page_number": page_num
        })
        
        page = redact_bbox_from_page(page, expand_bbox(bbox, caption_above, y_threshold))

    return tables, page

def remove_tables_and_image_captions(pdf, page_offset):
    all_tables = []
    all_captions = []
    tables = []
    captions = []

    for page_num in range(pdf.page_count):
        page = pdf.load_page(page_num)
        
        try:
            tables, page = extract_tables_from_pdf_page(page, os.path.abspath(pdf.name), page_num + page_offset)
        except Exception as e:
            logger.error(f"An error occured while extracting tables from page {page_num + page_offset} of report {pdf.name}: {e}")
            
        try:
            captions, page = extract_images_and_captions(page, page_num + page_offset)
        except Exception as e:
            logger.error(f"An error occured while extracting image captions from page {page_num + page_offset} of report {pdf.name}: {e}")

        if tables:
            all_tables.extend(tables)
            
        if captions:
            all_captions.extend(captions)
            
        if tables or captions:
            replace_page_in_pdf(pdf, page_num, page)

    return all_tables, all_captions, pdf