import re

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
    total_num_pages = pdf_document.page_count if pdf_document.page_count != 0 else 1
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