# -*- coding: utf-8 -*-

from typing import List, Dict
import pymupdf
import re
from collections import Counter
import io
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.corpus import stopwords
import nltk
from app.services.StorageService import read_pdf
import pandas as pd
from multiprocessing import Pool, cpu_count
import time

from app.config import Config
from app.models import Report, Block
from app.services.EmbeddingService import generate_embeddings
from app.utils.crypto_util import sha256

### GLOBALS ###

def download_stopwords():
    nltk.data.path.append('/usr/share/nltk_data')
    try:
        nltk.data.find('corpora/stopwords')
    except LookupError:
        print("Downloading NLTK stopwords...")
        nltk.download('stopwords')
    else:
        print("NLTK stopwords already downloaded.")

download_stopwords()
stop_words = set(stopwords.words('english'))

num_workers = min(4, cpu_count())

### HELPERS ###

def get_pdf_document(path: str, name: str):
    return read_pdf(path, name)

def expand_bbox(bbox, upwards: bool, margin: int):
    x0, y0, x1, y1 = bbox
    
    if upwards:
        y0 -= margin
    else:
        y1 += margin
    
    return (x0, y0, x1, y1)

def redact_bbox_from_page(page, bbox):
    try:
        rect = pymupdf.Rect(bbox)
        page.add_redact_annot(rect, fill=(0, 0, 0))
        page.apply_redactions()
    except Exception as e:
        print(f'Error details: {e}')
        print(f'Could not redact table on page {page.number}')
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


### PAGES ###

''' DEPRECATED '''
def get_average_font_size(pdf_document, from_page=0, to_page=-1):
    font_sizes = []
    
    default_font_size=12
    
    if to_page == -1:
        to_page = pdf_document.page_count
    else:
        to_page = min(to_page, pdf_document.page_count)

    for page_num in range(from_page, to_page):
        page = pdf_document[page_num]
        blocks = page.get_text("dict")["blocks"]
        
        for block in blocks:
            if not "lines" in block:
                continue
            for line in block["lines"]:
                for span in line["spans"]:
                    font_sizes.append(span["size"])
    
    # Determine the most common font size
    if font_sizes:
        font_size_threshold = Counter(font_sizes).most_common(1)[0][0]
    else:
        font_size_threshold = default_font_size
    
    return font_size_threshold

def is_likely_section_title(text, section_titles):
    # check if text is bold OR larger font OR starts with a number (all likely formats to indicate a section title)
    # then also check if the section title string is in the section_titles array
    text_stripped = text.strip()        
    # (is_bold or font_size > font_size_threshold or re.match(r'^\d+(\.\d+)*\.?\s+\w+', text_stripped)) and
    return text_stripped and (len(section_titles) == 0 or any(re.match(f'^{re.escape(title)}$', text_stripped, re.IGNORECASE) for title in section_titles))


def find_section_pages(pdf_document, section_titles, from_page=0, to_page=-1, limit=-1):
    section_pages = []
    
    if to_page == -1:
        to_page = len(pdf_document)
    else:
        to_page = min(to_page, len(pdf_document))

    for page_num in range(from_page, to_page):
        if limit != -1 and len(section_pages) >= limit:
            break
        
        page = pdf_document[page_num]
        blocks = page.get_text("dict")["blocks"]

        for block in blocks:
            if not "lines" in block:
                continue
            for line in block["lines"]:
                for span in line["spans"]:
                    text = span["text"]

                    # Check if this span is likely a section title
                    if is_likely_section_title(text, section_titles):
                        section_pages.append(page_num)
                        break

    return section_pages

def fill_to_first_page(pages):
    if not pages:
        return pages
    
    last_page = max(pages)
    numbers_to_add = list(range(0, last_page))
    pages.extend(numbers_to_add)
    return pages

def fill_to_last_page(pages, last_page):
    if not pages:
        return pages
    
    first_page = min(pages)
    numbers_to_add = list(range(first_page, last_page))
    pages.extend(numbers_to_add)
    return pages

def get_start_pages(pdf_document):
    first_x_percent = round(pdf_document.page_count * 0.15)
    pages = find_section_pages(pdf_document, ["Table of Contents", "List of Contents", "Contents", "Table of Figures", "List of Figures", "Figures", "Table of Tables", "List of Tables", "Tables", "Table of Appendices", "List of Appendices", "Appendices"], 0, first_x_percent)
    if pages:
        start_of_body_page = find_section_pages(pdf_document, [], max(pages)+1, max(pages)+15, 1)
        if start_of_body_page:
            las_page_of_toc = min(start_of_body_page) - 1
            pages.append(las_page_of_toc)
    pages = fill_to_first_page(pages)
    page_offset = (max(pages) | 0) + 2
    return page_offset, pages

def get_end_pages(pdf_document):
    last_x_percent = round(pdf_document.page_count * 0.85)
    pages = find_section_pages(pdf_document, ["References", "Works Cited", "Bibliography"], last_x_percent)
    pages = fill_to_last_page(pages, pdf_document.page_count)
    return pages

def get_pages_to_ignore(pdf_document):
    page_offset, pages = get_start_pages(pdf_document)
    pages.extend( get_end_pages(pdf_document) )
    return page_offset, pages

def remove_useless_pages(pdf_document):
    page_offset, pages = get_pages_to_ignore(pdf_document)
    pages = list(set(pages))
    pages.sort(reverse=True)
    for page_num in pages:
        pdf_document.delete_page(page_num)
    return page_offset, pdf_document

## HEADERS AND FOOTERS ###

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
    
    if all(word in stop_words for word in text1.split()) or all(word in stop_words for word in text2.split()):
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
            print(f'page {page_offset + page_num} not cropped')
        
    return pdf_document

### IMAGES && TABLES ###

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

def extract_tables_from_pdf_page(page, page_num):
    # Step 1: Find tables using PyMuPDF's find_tables method
    pymupdf_tables = page.find_tables()
    
    caption_start_text = "Table"

    tables = []
    for table in pymupdf_tables.tables:
        # Ensure the rectangle is a pymupdf.Rect object
        rect = pymupdf.Rect(table.bbox)
        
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
        
        # Convert table to CSV format
        df = table.to_pandas()
        csv_buffer = io.StringIO()
        df.to_csv(csv_buffer, index=False)
        csv_content = csv_buffer.getvalue()
        
        # Add to tables list as a dictionary
        tables.append({"text": f'{caption}\n\n{csv_content}', "page_number": page_num})
        
        page = redact_bbox_from_page(page, expand_bbox(table.bbox, caption_above, y_threshold))

    return tables, page

def remove_tables_and_image_captions(pdf_document, page_offset):
    all_tables = []
    all_captions = []
    tables = []
    captions = []

    for page_num in range(pdf_document.page_count):
        page = pdf_document.load_page(page_num)
        tables, pdf_page = extract_tables_from_pdf_page(page, page_num + page_offset)
        captions, pdf_page = extract_images_and_captions(page, page_num + page_offset)

        if tables or captions:
            all_tables.extend(tables)
            all_captions.extend(captions)
            replace_page_in_pdf(pdf_document, page_num, pdf_page)

    return all_tables, all_captions, pdf_document

### LINES ###

def get_pdf_line_counts(pdf_document):
    line_counts = {}

    # Iterate through each page in the PDF document
    for page_num in range(pdf_document.page_count):
        page = pdf_document.load_page(page_num)
        blocks = page.get_text("dict")["blocks"]
        
        for block in blocks:
            if not "lines" in block:
                continue
            for line in block["lines"]:
                trimmed_line = ''
                for span in line["spans"]:                    
                    trimmed_line += span["text"]
                
                trimmed_line = trimmed_line.strip()
                if trimmed_line:
                    if trimmed_line in line_counts:
                        line_counts[trimmed_line] += 1
                    else:
                        line_counts[trimmed_line] = 1
                
    return line_counts

def get_lines_to_remove(pdf_document, threshold_frequency, min_line_length):
    def is_page_pattern(text):
        roman_pattern = r'(?<=\b)(Page|PAGE|p|pg\.|PG|P a g e)\s+[IVXLCDM]+(?=\b)'
        integer_pattern = r'(?<=\b)(Page|PAGE|p|pg\.|PG|P a g e)\s+\d+(?=\b)'
        range_pattern = r'(?<=\b)(Page|PAGE|p|pg\.|PG|P a g e)\s+\d+-\d+(?=\b)'
        vert_pattern = r'(?<=\b)(Page|PAGE|p|pg\.|PG|P a g e)\s+\|\s+\d+(?=\b)'
        vert_range_pattern = r'(?<=\b)(Page|PAGE|p|pg\.|PG|P a g e)\s+\|\s+\d+-\d+(?=\b)'
    
        # Combine the patterns
        combined_pattern = '(?i)' + f'{roman_pattern}|{integer_pattern}|{range_pattern}|{vert_pattern}|{vert_range_pattern}'
    
        # Check if the text matches any of the patterns
        return re.match(combined_pattern, text) is not None
    
    line_counts = get_pdf_line_counts(pdf_document)
    total_num_pages = pdf_document.page_count
    sufficient_frequency = []
    
    for line, count in line_counts.items():
        frequency = count / total_num_pages
        
        if (frequency > threshold_frequency and len(line) > min_line_length) or is_page_pattern(line):
            sufficient_frequency.append(line)
        
    return list(set(sufficient_frequency))

def extract_text_blocks_with_continuation(pdf_document, page_offset):
    def is_complete_sentence(text):
        return text.strip().endswith(('.', '!', '?'))

    lines_to_remove = get_lines_to_remove(pdf_document, 0.25, 9)
    all_blocks = []

    previous_block = ""
    for page_num in range(pdf_document.page_count):
        page = pdf_document.load_page(page_num)
        blocks = page.get_text("blocks")
        
        for block in blocks:
            x0, y0, x1, y1, text, block_type, block_id = block
            text = text.strip()
            
            if text:
                for line_to_remove in lines_to_remove:
                    text = text.replace(line_to_remove, "")

            # Combine with the previous block if the previous block didn't end in a complete sentence
            if previous_block and not is_complete_sentence(previous_block):
                previous_block += " " + text
            else:
                if previous_block:
                    all_blocks.append({"text": previous_block, "page_number": page_num + page_offset})
                previous_block = text

    # Append the last block if it exists
    if previous_block:
        all_blocks.append({"text": previous_block, "page_number": page_num + page_offset})

    return all_blocks

### EMBEDDING ###

def add_embeddings_gpu(blocks):
    print("add_embeddings_gpu NOT IMPLEMENTED")
    return blocks

def add_embeddings_classic(blocks):
    print(f'Generating block embeddings using classic mode')    
    embeddings = generate_embeddings(blocks['text'])
    blocks['embedding'] = embeddings.tolist()
    return blocks

def add_embeddings_multiprocess(blocks):
    print(f'Generating block embeddings with {num_workers} workers using multiprocessing')
    # Reset the index of the DataFrame
    blocks.reset_index(drop=True, inplace=True)
    
    # Batch the blocks into num_workers groups
    batch_size = len(blocks) // num_workers + (len(blocks) % num_workers > 0)
    batches = [blocks['text'][i:i + batch_size].reset_index(drop=True) for i in range(0, len(blocks), batch_size)]
    
    with Pool(processes=num_workers) as pool:
        embeddings_batches = pool.map(generate_embeddings, batches)
    
    # Flatten the list of lists to a single list of embeddings
    embeddings = [embedding for batch in embeddings_batches for embedding in batch]
    blocks['embedding'] = embeddings
    return blocks

### PUBLIC ###

def get_blocks_from_pdf(path: str, name: str) -> List[Dict[str, str]]:
    pdf_document = get_pdf_document(path, name)
    print('Removing useless pages')
    page_offset, pdf_document = remove_useless_pages(pdf_document)
    print('removing headers and footers')
    pdf_document = remove_headers_and_footers(pdf_document, page_offset)
    print('Extracting tables and figures')
    all_tables, all_captions, pdf_document = remove_tables_and_image_captions(pdf_document, page_offset)
    print('Extracting blocks')
    all_blocks = extract_text_blocks_with_continuation(pdf_document, page_offset)
    return all_blocks + all_tables + all_captions

def get_blocks_with_embeddings(report: Report) -> List[Block]:
    blocks = get_blocks_from_pdf(report.path, report.name)
    print(f'Found {len(blocks)} blocks')
    print('Building block dataframe')
    blocks = pd.DataFrame(blocks)
    
    start_time = time.time()
    
    try:
        if Config.EMBEDDING_MODE == 'multiprocess':
            blocks = add_embeddings_multiprocess(blocks)
        elif Config.EMBEDDING_MODE == 'gpu':
            blocks = add_embeddings_gpu(blocks)
        else:
            blocks = add_embeddings_classic(blocks)
    except Exception as e:
        print(f"Failed to generate embeddings: {e}")
        return []
    
    minutes, seconds = divmod(time.time() - start_time, 60)
    print(f'Embedding generation for report {report.name} took {int(minutes)} minutes and {seconds:.6f} seconds')
    
    blocks = blocks.to_dict('records')
    return [
        Block(report_id=report.id, text=block['text'], page_number=block['page_number'], hash=sha256(block['text']), embedding=block['embedding'])
        for block in blocks 
    ]