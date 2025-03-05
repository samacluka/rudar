import logging
logger = logging.getLogger(__name__)

import os
import numpy as np
import pymupdf
import cv2
from pdf2image import convert_from_path, pdfinfo_from_path
from app.services.PDFService.utils.images import to_cv2

def add_padding_percent(bbox, padding):
    return (max(bbox[0] - padding, 0.0),
            max(bbox[1] - padding, 0.0),
            min(bbox[2] + padding, 1.0),
            min(bbox[3] + padding, 1.0))

def calculate_absolute_bbox(height, width, bbox, scale=1):
    return (max(int(width * bbox[0] * scale), 0),
            max(int(height * bbox[1] * scale), 0),
            min(int(width * bbox[2] * scale), int(width)),
            min(int(height * bbox[3] * scale), int(height)))

def get_page_span(pdf_path, sample_start_percent=0.35, sample_end_percent=0.65, min_sample=20):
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
        
    return first_page, last_page

# Function to crop an image
def crop_image(image: np.ndarray, crop_percentage: float, edge: str) -> np.ndarray:
    if image is None:
        return None
    
    height, width = image.shape[:2]
    
    if edge == 'top':
        return image[:int(height * crop_percentage), :]
    elif edge == 'bottom':
        return image[int(height * (1 - crop_percentage)):, :]
    elif edge == 'left':
        return image[:, :int(width * crop_percentage)]
    elif edge == 'right':
        return image[:, int(width * (1 - crop_percentage)):]   
    else:
        raise ValueError("Invalid edge. Use 'top', 'bottom', 'left', or 'right'.")

def preprocess_and_invert(image):
    """
    binarize using OTSU, and invert so that text=255 and background=0.
    """
    # OTSU binarization; text in original PDFs is dark on white background.
    # This makes background 255 and text 0. We then invert.
    _, thresh = cv2.threshold(to_cv2(image), 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    inverted = 255 - thresh  # now text becomes 255 and background becomes 0
    return inverted

def process_batch(image_batch):
    """
    Process a batch of pages (all with roughly the same dimensions).
    Returns an image with a high likelihood of a white center and black border
    """
    if not image_batch:
        return None

    # Preprocess all images and ensure they have the same shape (use minimal dimensions)
    processed = [preprocess_and_invert(img) for img in image_batch if img is not None]
    heights = [img.shape[0] for img in processed]
    widths = [img.shape[1] for img in processed]
    min_h, min_w = min(heights), min(widths)
    
    # Crop all images to the minimum dimensions (in case of slight differences)
    processed = [img[0:min_h, 0:min_w] for img in processed]

    # Stack images into a 3D array: (n_pages, height, width)
    stack = np.stack(processed, axis=0)

    # Compute the intersection (persistent text = header/footer)
    persistent = np.min(stack, axis=0)

    # Compute the union (all text across pages)
    union = np.max(stack, axis=0)

    # Compute a mask where body text is present: areas that are text in the union but not persistent
    body_mask = cv2.subtract(union, persistent)
    
    # === Step: Smoothing and High Threshold Binarization ===
    smoothed = cv2.GaussianBlur(body_mask, (5, 5), 0)
    _, body_mask_thresh = cv2.threshold(smoothed, 200, 255, cv2.THRESH_BINARY)

    return body_mask_thresh

def get_black_percentage(img):
    """
    Determines if a binary image is mostly white or mostly black.
    """
    if img is None:
        raise ValueError(f"Image not defined {img}")
    
    img = to_cv2(img)

    try:

        # Preprocessing: Noise removal (using morphological operations)
        kernel = np.ones((3, 3), np.uint8)  # Adjust kernel size as needed
        img = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)  # Opening (erosion followed by dilation) to remove small white noise
        img = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel) # Closing (dilation followed by erosion) to remove small black noise

        total_pixels = img.size
        black_pixels = np.sum(img == 0)  # Count black pixels (remember, inverted images)

        return black_pixels / total_pixels

    except Exception as e:
        print(f"An error occurred: {e}")
        return 0  # Indicate an error and return 0

# Main function to isolate headers, footers, and margins
def isolate_persistent_areas(image, threshold=0.95, min_crop_percentage=0.05):
    edges = ['top', 'bottom'] #, 'left', 'right'
    results = {'left': 0, 'top': 0, 'right': 0, 'bottom': 0}

    for edge in edges:
        print(f"Isolating {edge} edge...")
        crop_percentage = 0.25  # Start crop
        best_crop = None

        while crop_percentage >= min_crop_percentage:
            print(f"Testing crop percentage: {crop_percentage:.2f}")
            
            cropped = crop_image(image, crop_percentage, edge)
            cv2.imwrite(r"C:\Users\Luka\Documents\Repos\luka\mining\data\pdfs\NI43101Reports-PickedMH\imgs" + f"\\cropped{crop_percentage:.2f}.png", cropped)
            percentage_black = get_black_percentage(cropped)

            if percentage_black >= threshold:
                best_crop = crop_percentage
                print(f"Sufficient similarity found for {edge} edge at crop percentage: {best_crop:.2f}")
                break  # Stop early if exceeds threshold

            crop_percentage -= 0.01  # Reduce crop percentage by proportional amount

        results[edge] = best_crop
        if best_crop is None:
            results[edge] = 0
            print(f"No sufficient similarity found for {edge} edge (min crop reached).")
        else:
            print(f"Best crop for {edge} edge: {best_crop:.2f} (percentage black: {percentage_black:.2f})")
            
    bbox = (results['left'], results['top'], 1 - results['right'], 1 - results['bottom'])
    bbox = add_padding_percent(bbox, 0.01)
    
    return bbox

def remove_headers_and_footers(pdf_document: pymupdf.Document, page_offset: int):
    path = os.path.abspath(pdf_document.name)
    
    first_page, last_page = get_page_span(path)
    images = convert_from_path(path, first_page=first_page, last_page=last_page, dpi=300, grayscale=True)
    
    portraits = [img for img in images if img.size[0] <= img.size[1]]
    landscapes = [img for img in images if img.size[0] > img.size[1]]
    
    portrait_mask = process_batch(portraits)
    landscape_mask = process_batch(landscapes)
    
    portrait_bbox = isolate_persistent_areas(portrait_mask)
    landscape_bbox = isolate_persistent_areas(landscape_mask)
    
    for page_num in range(pdf_document.page_count):
        try:
            page = pdf_document.load_page(page_num)
            bbox = portrait_bbox if page.mediabox.height > page.mediabox.width else landscape_bbox
            absbbox = calculate_absolute_bbox(page.mediabox.height, page.mediabox.width, bbox)
            rect = pymupdf.Rect(*absbbox)
            page.set_cropbox(rect)
        except ValueError as e:
            logger.error(f'page {page_offset + page_num} not cropped: {e}')
        
    return pdf_document