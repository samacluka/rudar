import re

''' DEPRECATED '''
# def get_average_font_size(pdf_document, from_page=0, to_page=-1):
#     font_sizes = []
    
#     default_font_size=12
    
#     if to_page == -1:
#         to_page = pdf_document.page_count
#     else:
#         to_page = min(to_page, pdf_document.page_count)

#     for page_num in range(from_page, to_page):
#         page = pdf_document[page_num]
#         blocks = page.get_text("dict")["blocks"]
        
#         for block in blocks:
#             if not "lines" in block:
#                 continue
#             for line in block["lines"]:
#                 for span in line["spans"]:
#                     font_sizes.append(span["size"])
    
#     # Determine the most common font size
#     if font_sizes:
#         font_size_threshold = Counter(font_sizes).most_common(1)[0][0]
#     else:
#         font_size_threshold = default_font_size
    
#     return font_size_threshold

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
    page_offset = (max(pages) if pages else 0) + 2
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