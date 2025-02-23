import cv2
import numpy as np
from PIL import Image
import pymupdf

################################################
################### HELPERS ###################
################################################

def to_pil(img) -> Image:
    """
    Convert an OpenCV image (BGR or Grayscale) to a PIL image.
    """
    if isinstance(img, Image.Image):
        return img        
    
    if isinstance(img, np.ndarray):
        if len(img.shape) == 2:  # Grayscale image
            return Image.fromarray(img)
        elif len(img.shape) == 3 and img.shape[2] == 3:  # BGR image
            return Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        else:
            raise ValueError("Unsupported image format")
    else:
        raise TypeError("Expected input type is np.ndarray (OpenCV image)")

def to_cv2(img) -> np.ndarray:
    """
    Convert a PIL image (RGB or Grayscale) to an OpenCV image.
    """    
    if isinstance(img, Image.Image):
        img_array = np.array(img)
        if len(img_array.shape) == 2:  # Grayscale image
            return img_array
        elif len(img_array.shape) == 3 and img_array.shape[2] == 3:  # RGB image
            return cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
        else:
            raise ValueError("Unsupported image format")
        
    return img
    

def to_color(img):
    if isinstance(img, np.ndarray):  # OpenCV image (np.ndarray)
        if len(img.shape) == 2:  # Grayscale image
            return cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
        elif len(img.shape) == 3 and img.shape[2] == 3:  # BGR image
            return img
        else:
            raise ValueError("Unsupported image format")
    elif isinstance(img, Image.Image):  # PIL image
        img_array = np.array(img)
        if len(img_array.shape) == 2:  # Grayscale image
            return Image.fromarray(cv2.cvtColor(img_array, cv2.COLOR_GRAY2BGR))
        elif len(img_array.shape) == 3 and img_array.shape[2] == 3:  # RGB image
            return img
        else:
            raise ValueError("Unsupported image format")
    else:
        raise TypeError("Expected input type is PIL.Image.Image or OpenCV Image")

def to_gray(img):
    if isinstance(img, np.ndarray):  # OpenCV image (np.ndarray)
        if len(img.shape) == 2:  # Already grayscale
            return img
        elif len(img.shape) == 3 and img.shape[2] == 3:  # BGR image
            return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        else:
            raise ValueError("Unsupported image format")
    elif isinstance(img, Image.Image):  # PIL image
        img_array = np.array(img)
        if len(img_array.shape) == 2:  # Already grayscale
            return img
        elif len(img_array.shape) == 3 and img_array.shape[2] == 3:  # RGB image
            return Image.fromarray(cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY))
        else:
            raise ValueError("Unsupported image format")
    else:
        raise TypeError("Expected input type is PIL.Image.Image or OpenCV Image")


################################################
############## OpenCV Manipulation #############
################################################

def ensure_black_on_white(img: np.ndarray) -> np.ndarray:
    """
    If the image is black with white text, invert the image.
    If the image is white with black text, return the image as is.
    """
    if isinstance(img, Image.Image):
        img = to_cv2(img)
        
    # Check if the image is binary (black and white)
    if len(img.shape) == 3 and img.shape[2] == 3:  # Grayscale image
        img = to_gray(img)
        
    # Calculate the mean pixel value to check if it's more black or white
    mean_value = np.mean(img)
    
    # If mean is closer to 255, the image is white with black text
    if mean_value > 127:  # White background with black text
        return img
    else:  # Black background with white text
        return cv2.bitwise_not(img)  # Invert the image

def _getSkewAngle(cvImage: np.ndarray) -> float:
    """Calculates the skew angle of a document using contour detection."""
    
    if cvImage is None or len(cvImage) == 0:
        return 0

    # Convert to grayscale and preprocess
    cvImage = to_cv2(cvImage)
    newImage = cvImage.copy()
    gray = to_gray(newImage)  # Ensure to_gray is properly implemented
    blur = cv2.GaussianBlur(gray, (9, 9), 0)
    thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]

    # Morphological transformation to unify text lines
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (30, 5))
    dilate = cv2.dilate(thresh, kernel, iterations=2)

    # Find contours and sort by area
    contours, _ = cv2.findContours(dilate, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return 0

    largestContour = max(contours, key=cv2.contourArea) 
    minAreaRect = cv2.minAreaRect(largestContour)
    angle = minAreaRect[-1]

    # Normalize the angle
    if angle < -45:
        angle += 90
    elif angle > 45:
        angle -= 90  # Fix extreme angles for better correction
    
    return -angle

def _rotateImage(cvImage, angle):
    """Rotates an image around its center by a given angle."""
    if not isinstance(angle, (int, float)):
        raise TypeError("Angle must be a number.")
    
    if angle == 0:
        return cvImage
    
    cvImage = to_cv2(cvImage)
    (h, w) = cvImage.shape[:2]
    center = (w // 2, h // 2)
    M = cv2.getRotationMatrix2D(center, angle, 1.0)
    return cv2.warpAffine(cvImage, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

def deskew(cvImage):
    """Deskews a given document image."""
    cvImage = to_cv2(cvImage)  # Ensure to_cv2 handles input types correctly
    angle = _getSkewAngle(cvImage)
    return _rotateImage(cvImage, -angle)

def _noise_removal(image):
    kernel = np.ones((1, 1), np.uint8)
    image = cv2.dilate(image, kernel, iterations=1)
    kernel = np.ones((1, 1), np.uint8)
    image = cv2.erode(image, kernel, iterations=1)
    image = cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel)
    image = cv2.medianBlur(image, 3)
    return (image)

def add_padding(image, left, top=None, right=None, bottom=None):
    image = to_cv2(image)
    
    if top is None and right is None and bottom is None:
        top, right, bottom = [left] * 3
    
    return cv2.copyMakeBorder(image, top, bottom, left, right, cv2.BORDER_CONSTANT, value=[255, 255, 255])

def enhance_image(image):
    img = to_cv2(image)
    img = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
    img = _noise_removal(img)
    return img

def fitz_page_to_image(page: pymupdf.Page, zoom=1, dpi=None, clip=None, colorspace="GRAY", alpha=False):
    mat = pymupdf.Matrix(zoom, zoom)
    pix = page.get_pixmap(matrix=mat, dpi=dpi, clip=clip, colorspace=colorspace, alpha=alpha)
    img = Image.frombytes("L", [pix.width, pix.height], pix.samples)
    return enhance_image(img)