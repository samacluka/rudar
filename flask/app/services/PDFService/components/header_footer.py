import logging
logger = logging.getLogger(__name__)

import pymupdf
from collections import Counter
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.services.PDFService.utils.globals import get_stopwords

STOP_WORDS = get_stopwords()

def is_numeric(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

def get_text_y_bounds(page):
    """
    Helper function to get the Y-axis bounds of text on a page.
    """
    text_y_bounds = []
    blocks = page.get_text("blocks")
    for block in blocks:
        _, y0, _, y1, text, _, _ = block
        text_y_bounds.append((y0, y1, text))
    return text_y_bounds

def is_text_similar(text1, text2, threshold=0.5):
    """
    Determines if two texts are similar using cosine similarity.

    :param text1: First text to compare.
    :param text2: Second text to compare.
    :param threshold: Similarity threshold to determine if texts are similar.
    :return: Boolean indicating if texts are similar.
    """

    text1 = text1.strip()
    text2 = text2.strip()

    if not text1 or not text2:
        return False
    
    if all(word in STOP_WORDS for word in text1.split()) or all(word in STOP_WORDS for word in text2.split()):
        return False
    
    if is_numeric(text1) or is_numeric(text2):
        return False
    
    try: 
        vectorizer = CountVectorizer().fit_transform([text1, text2])
        vectors = vectorizer.toarray()
        cosine_sim = cosine_similarity(vectors)
        return cosine_sim[0, 1] > threshold
    except ValueError:
        return False

def get_header_footer_heights(pdf_document: pymupdf.Document, page_number: int) -> tuple:
    """
    Determines the heights of the header and footer on a page based on analysis of neighboring pages.

    :param pdf_document: A PyMuPDF Document object to analyze.
    :param page_number: The page number to analyze.
    :return: A tuple (header_height, footer_height).
    """
    # Load the current page and neighboring pages
    current_page = pdf_document.load_page(page_number)
    num_pages = pdf_document.page_count
    page_height = current_page.rect.height
    default_height = page_height * 0.05
    
    neighboring_pages = []
    if page_number > 0:
        neighboring_pages.append(pdf_document.load_page(page_number - 1))
    if page_number < num_pages - 1:
        neighboring_pages.append(pdf_document.load_page(page_number + 1))
    
    # Get the bounds of text for the current page and neighboring pages
    current_page_bounds = get_text_y_bounds(current_page)
    neighboring_bounds = []
    for neighboring_page in neighboring_pages:
        neighboring_bounds.extend(get_text_y_bounds(neighboring_page))
    
    if not neighboring_bounds:
        return (default_height, default_height)  # Return default heights if no neighboring bounds found
    
    # Find the common header and footer bounds
    header_max_y = max([y1 for (y0, y1, _) in neighboring_bounds if y1 < min([y0 for (y0, y1, _) in neighboring_bounds]) + (current_page.rect.height * 0.15)], default=0)
    footer_min_y = min([y0 for (y0, y1, _) in neighboring_bounds if y0 > max([y1 for (y0, y1, _) in neighboring_bounds]) - (current_page.rect.height * 0.15)], default=current_page.rect.height)

    # Extract header and footer text blocks from the current page
    header_text_blocks = [text for (y0, y1, text) in current_page_bounds if y1 <= header_max_y]
    footer_text_blocks = [text for (y0, y1, text) in current_page_bounds if y0 >= footer_min_y]

    # Extract header and footer text blocks from the neighboring pages
    neighboring_header_texts = [text for (y0, y1, text) in neighboring_bounds if y1 <= header_max_y]
    neighboring_footer_texts = [text for (y0, y1, text) in neighboring_bounds if y0 >= footer_min_y]
    
    # Check if the text blocks are similar to neighboring pages' header and footer
    header_similar = any(is_text_similar(header_text, neighbor_text) for header_text in header_text_blocks for neighbor_text in neighboring_header_texts)
    footer_similar = any(is_text_similar(footer_text, neighbor_text) for footer_text in footer_text_blocks for neighbor_text in neighboring_footer_texts)

    if header_similar:
        header_height = header_max_y
    else:
        header_height = default_height

    if footer_similar:
        footer_height = current_page.rect.height - footer_min_y
    else:
        footer_height = default_height

    return (header_height, footer_height)

def most_likely_header_footer_size(pdf_document: pymupdf.Document) -> tuple:
    """
    Samples the first 100 pages (or fewer) of the PDF document to determine the most likely header and footer sizes.

    :param pdf_document: A PyMuPDF Document object to analyze.
    :return: A tuple (most_likely_header_height, most_likely_footer_height).
    """
    num_pages = min(pdf_document.page_count, 100)
    header_heights = []
    footer_heights = []
    
    for page_number in range(num_pages):
        header_height, footer_height = get_header_footer_heights(pdf_document, page_number)
        if header_height > 0:
            header_heights.append(header_height)
        if footer_height > 0:
            footer_heights.append(footer_height)
    
    # Use Counter to find the most common header and footer heights
    most_common_header = Counter(header_heights).most_common(1)
    most_common_footer = Counter(footer_heights).most_common(1)
    
    most_likely_header_height = most_common_header[0][0] if most_common_header else pdf_document.load_page(0).rect.height * 0.05
    most_likely_footer_height = most_common_footer[0][0] if most_common_footer else pdf_document.load_page(0).rect.height * 0.05
    
    return (most_likely_header_height, most_likely_footer_height)

def get_page_body_rect(page, header_height, footer_height):
    page_rect = page.rect
    top = header_height
    bottom = page_rect.height - footer_height
    body_rect = pymupdf.Rect(0, top, page_rect.width, bottom)
    return body_rect

def remove_headers_and_footers(pdf_document, page_offset):
    header_height, footer_height = most_likely_header_footer_size(pdf_document)
    
    for page_num in range(pdf_document.page_count):
        try:
            page = pdf_document.load_page(page_num)
            rect = get_page_body_rect(page, header_height, footer_height)
            page.set_cropbox(rect)
        except ValueError:
            logger.error(f'page {page_offset + page_num} not cropped')
        
    return pdf_document