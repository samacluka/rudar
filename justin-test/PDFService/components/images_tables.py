import pymupdf
import io
from PIL import Image
import pytesseract
from utils.helpers import redact_bbox_from_page
from utils.helpers import replace_page_in_pdf
from utils.helpers import expand_bbox

def extract_images_and_captions(page, page_num, doc):
    caption_start_text = "Figure"
    y_threshold = 15
    x_threshold = 10
    combined_results = []

    # Step 1: Find images using PyMuPDF's get_images method
    image_list = page.get_images(full=True)

    for img_index, img in enumerate(image_list):
        # Extract the image object number (img[0] is the image XObject ID)
        xref = img[0]

        # Extract image data from the PDF using the XObject ID
        base_image = doc.extract_image(xref)
        img_data = base_image["image"]  # Extract image bytes
        image = Image.open(io.BytesIO(img_data))  # Convert image to PIL format

        # Step 2: Perform OCR on the image using Tesseract
        ocr_text = pytesseract.image_to_string(image)

        # Get the image's bounding box for caption search
        rect = page.get_image_bbox(img, transform=False)

        # Extract possible captions (above or below the figure)
        top = rect.y0
        bottom = rect.y1
        above_bbox = (rect.x0 - x_threshold, top - y_threshold, rect.x1 + x_threshold, top)
        below_bbox = (rect.x0 - x_threshold, bottom, rect.x1 + x_threshold, bottom + y_threshold)
        page_text_above = page.get_text("text", clip=pymupdf.Rect(above_bbox)).strip()
        page_text_below = page.get_text("text", clip=pymupdf.Rect(below_bbox)).strip()

        # Initialize an empty caption
        caption_text = ""
        page=None

        # Check for captions above and below and set the caption_text accordingly
        if page_text_above and page_text_above.startswith(caption_start_text):
            caption_text = page_text_above
            # Redact the caption
            page = redact_bbox_from_page(page, above_bbox)

        elif page_text_below and page_text_below.startswith(caption_start_text):
            caption_text = page_text_below
            # Redact the caption
            page = redact_bbox_from_page(page, below_bbox)

        # Delete the image from the page
        page.delete_image(xref)

        # Combine the OCR text, caption, and page number into one dictionary
        combined_results.append({
            "type": "image",
            "text": ocr_text,
            "caption": caption_text,
            "page_num": page_num
        })

    return combined_results, page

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
        #captions, pdf_page = extract_images_and_captions(page, page_num + page_offset, pdf_document)

        if tables or captions:
            all_tables.extend(tables)
            all_captions.extend(captions)
            replace_page_in_pdf(pdf_document, page_num, pdf_page)

     # Save the modified PDF to the specified output path
    pdf_document.save("test-result.pdf")

    return all_tables, all_captions, pdf_document