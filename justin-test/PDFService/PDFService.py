from utils.pdf_handler import get_pdf_document
from components.pages import remove_useless_pages
from components.header_footer import remove_headers_and_footers
from components.images_tables import remove_tables_and_image_captions
from components.lines import extract_text_blocks_with_continuation

def main():
    # pdf_document = get_pdf_document(path, name)
    pdf_document = get_pdf_document("./test-reports/Test-2.pdf")
    print(pdf_document)
    print('Removing useless pages')
    page_offset, pdf_document = remove_useless_pages(pdf_document)
    print('Removing headers and footers')
    pdf_document = remove_headers_and_footers(pdf_document, page_offset)
    print('Extracting images & tables from pdf')
    all_tables, all_captions, pdf_document = remove_tables_and_image_captions(pdf_document, page_offset)
    print('Extracting blocks')
    all_blocks = extract_text_blocks_with_continuation(pdf_document, page_offset)
    return all_blocks + all_tables + all_captions

### PUBLIC ###
# def get_blocks_by_report(report: Report):
#     pdf_document = get_pdf_document(report.path, report.name)
#     logger.info('Removing useless pages')
#     page_offset, pdf_document = remove_useless_pages(pdf_document)
#     logger.info('removing headers and footers')
#     pdf_document = remove_headers_and_footers(pdf_document, page_offset)
#     logger.info('Extracting tables and figures')
#     all_tables, all_captions, pdf_document = remove_tables_and_image_captions(pdf_document, page_offset)
#     logger.info('Extracting blocks')
#     all_blocks = extract_text_blocks_with_continuation(pdf_document, page_offset)
#     all = all_blocks + all_tables + all_captions
#     return [
#         Block(report_id=report.id, text=block['text'], page_number=block['page_number'], hash=sha256(block['text']))
#         for block in all
#     ]

if __name__ == "__main__":
    main() 
