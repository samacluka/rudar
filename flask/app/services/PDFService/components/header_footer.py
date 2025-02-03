import logging
logger = logging.getLogger(__name__)

import os
import pymupdf
import cv2
import numpy as np
from pdf2image import convert_from_path, pdfinfo_from_path

def get_masks(pdf_path, dpi=300, sample_start_percent=0.15, sample_end_percent=0.85, min_sample=60):
    """Compute a grayscale mask highlighting persistent headers, footers, and margins across pages."""
    pdf_info = pdfinfo_from_path(pdf_path)
    total_num_pages = pdf_info["Pages"]

    num_sample_pages = 0
    while True:
        first_page = max(1, int(total_num_pages * sample_start_percent))
        last_page = min(total_num_pages, int(total_num_pages * sample_end_percent))
        num_sample_pages = last_page - first_page
        
        if num_sample_pages >= min_sample or total_num_pages < min_sample:
            print(f"Sampling: {num_sample_pages} pages")
            break
        
        sample_start_percent -= 0.025
        sample_end_percent += 0.025

    images = convert_from_path(pdf_path, first_page=first_page, last_page=last_page, dpi=dpi, grayscale=True)

    portrait_base, landscape_base = None, None
    portrait_count, landscape_count = 0, 0

    for image in images:
        gray = np.array(image)
        height, width = gray.shape

        if height > width:  # Portrait
            if portrait_base is None:
                portrait_base = gray
            else:
                portrait_base = cv2.min(portrait_base, gray)  # Preserve only persistent elements
            portrait_count += 1
        else:  # Landscape
            if landscape_base is None:
                landscape_base = gray
            else:
                landscape_base = cv2.min(landscape_base, gray)
            landscape_count += 1

    portrait_base = portrait_base if portrait_count > 1 else None
    landscape_base = landscape_base if landscape_count > 1 else None

    return portrait_base, landscape_base

def get_active_body_bbox(img):
    """Identify the bounding box of the main content area, either by detecting the black region or by isolating headers/footers."""
    if img is None:
        return (0.0, 0.0, 1.0, 1.0)  # No valid pages detected

    height, width = img.shape

    # Binarize to detect the black region (main content area)
    _, binary = cv2.threshold(img, 10, 255, cv2.THRESH_BINARY)  # Black areas become 0

    # Find contours of the black region
    contours, _ = cv2.findContours(255 - binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # If we find a large black region, assume it's the page body
    if contours:
        largest_contour = max(contours, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(largest_contour)

        if w > width * 0.5 and h > height * 0.5:  # Ensure it's a meaningful area
            return (x / width, y / height, (x + w) / width, (y + h) / height)

    # **Fallback:** Isolate headers/footers
    margin_threshold = int(width * 0.15)  # Left/right margins
    gap_threshold = int(height * 0.15)  # Header/footer margins

    row_sums = np.sum(binary > 0, axis=1)
    content_rows = np.where(row_sums > np.percentile(row_sums, 25))[0]

    col_sums = np.sum(binary > 0, axis=0)
    content_cols = np.where(col_sums > np.percentile(col_sums, 25))[0]

    if len(content_rows) == 0 or len(content_cols) == 0:
        return (0.0, 0.0, 1.0, 1.0)

    row_gaps = np.where(np.diff(content_rows) > gap_threshold)[0]
    y0 = content_rows[row_gaps[0]] if len(row_gaps) > 0 else content_rows[0]
    y1 = content_rows[row_gaps[-1] + 1] if len(row_gaps) > 0 else content_rows[-1]

    col_gaps = np.where(np.diff(content_cols) > margin_threshold)[0]
    x0 = content_cols[col_gaps[0]] if len(col_gaps) > 0 else content_cols[0]
    x1 = content_cols[col_gaps[-1] + 1] if len(col_gaps) > 0 else content_cols[-1]

    return (x0 / width, y0 / height, x1 / width, y1 / height)

def add_percentage_based_padding(bbox, padding):
    return (bbox[0]-padding[0], bbox[1]-padding[1], bbox[2]+padding[0], bbox[3]+padding[1])

def calculate_absolute_bbox(width, height, bbox):
    return (max(int(width * bbox[0]), 0),
            max(int(height * bbox[1]), 0),
            min(int(width * bbox[2]), int(width)),
            min(int(height * bbox[3]), int(height)))

def get_bboxes(pdf_path):
    portrait_mask, landscape_mask = get_masks(pdf_path)

    portrait_bbox = get_active_body_bbox(portrait_mask)
    landscape_bbox = get_active_body_bbox(landscape_mask)

    portrait_bbox = add_percentage_based_padding(portrait_bbox, (0.01, 0))
    landscape_bbox = add_percentage_based_padding(landscape_bbox, (0.025, 0.02))

    return portrait_bbox, landscape_bbox

def remove_headers_and_footers(pdf_document, page_offset):    
    abs_path = os.path.abspath(pdf_document.name)
    portrait_bbox, landscape_bbox = get_bboxes(abs_path)
    
    for page_num in range(pdf_document.page_count):
        try:
            page = pdf_document.load_page(page_num)
            bbox = portrait_bbox if page.rect.height > page.rect.width else landscape_bbox
            bbox = calculate_absolute_bbox(page.rect.width, page.rect.height, bbox)
            body_rect = pymupdf.Rect(*bbox)
            page.set_cropbox(body_rect)
        except ValueError as e:
            logger.error(f'page {page_offset + page_num} not cropped: {str(e)}')
        
    return pdf_document