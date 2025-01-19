import io
import torch
import pandas as pd
import pytesseract
from img2table.ocr import TesseractOCR
from img2table.document import Image as Img
from pdf2image import convert_from_path
from PIL import Image, ImageOps
from collections import Counter
from transformers import TableTransformerForObjectDetection, AutoModelForObjectDetection
from torchvision import transforms
from torchvision.ops import box_iou
from tqdm.auto import tqdm

class MaxResize(object):
    def __init__(self, max_size=800):
        self.max_size = max_size

    def __call__(self, image):
        width, height = image.size
        current_max_size = max(width, height)
        current_max_size = current_max_size if current_max_size != 0 else 1
        scale = self.max_size / current_max_size
        resized_image = image.resize((int(round(scale*width)), int(round(scale*height))))
        return resized_image
    
def box_cxcywh_to_xyxy(x):
    x_c, y_c, w, h = x.unbind(-1)
    b = [(x_c - 0.5 * w), (y_c - 0.5 * h), (x_c + 0.5 * w), (y_c + 0.5 * h)]
    return torch.stack(b, dim=1)
    
def rescale_bboxes(out_bbox, size):
    img_w, img_h = size
    b = box_cxcywh_to_xyxy(out_bbox)
    b = b * torch.tensor([img_w, img_h, img_w, img_h], dtype=torch.float32)
    return b

def outputs_to_objects(outputs, img_size, id2label):
    m = outputs.logits.softmax(-1).max(-1)
    pred_labels = list(m.indices.detach().cpu().numpy())[0]
    pred_scores = list(m.values.detach().cpu().numpy())[0]
    pred_bboxes = outputs['pred_boxes'].detach().cpu()[0]
    pred_bboxes = [elem.tolist() for elem in rescale_bboxes(pred_bboxes, img_size)]

    objects = []
    for label, score, bbox in zip(pred_labels, pred_scores, pred_bboxes):
        class_label = id2label[int(label)]
        if not class_label == 'no object':
            if score > 0.9:
                objects.append({'label': class_label, 
                                'score': float(score),
                                'bbox': [float(elem) for elem in bbox]})

    return objects

def get_cell_coordinates_by_row(table_data):
    # Extract rows and columns
    rows = [entry for entry in table_data if entry['label'] == 'table row']
    columns = [entry for entry in table_data if entry['label'] == 'table column']

    # Sort rows and columns by their Y and X coordinates, respectively
    rows.sort(key=lambda x: x['bbox'][1])
    columns.sort(key=lambda x: x['bbox'][0])

    # Function to find cell coordinates
    def find_cell_coordinates(row, column):
        cell_bbox = [column['bbox'][0], row['bbox'][1], column['bbox'][2], row['bbox'][3]]
        return cell_bbox

    def merge_bboxes(bbox1, bbox2):
        x1 = min(bbox1[0], bbox2[0])  # Left-bound
        y1 = min(bbox1[1], bbox2[1])  # Top-bound
        x2 = max(bbox1[2], bbox2[2])  # Right-bound
        y2 = max(bbox1[3], bbox2[3])  # Bottom-bound
        return [x1, y1, x2, y2]
    
    OVERLAP_THRESHOLD = 15
    merged_columns = []
    for i, column in enumerate(columns):
        if i == 0:
            merged_columns.append(column)
        else:
            prev_column = merged_columns[-1]
            # Check if columns overlap horizontally
            diff =  prev_column['bbox'][2] - column['bbox'][0]
            if diff >= OVERLAP_THRESHOLD:
                # Merge the current column with the previous one
                merged_bbox = merge_bboxes(prev_column['bbox'], column['bbox'])
                merged_columns[-1]['bbox'] = merged_bbox
            else:
                # No overlap, so append the current column as is
                merged_columns.append(column)

    # Merge overlapping rows
    merged_rows = []
    for i, row in enumerate(rows):
        if i == 0:
            merged_rows.append(row)
        else:
            prev_row = merged_rows[-1]
            # Check if rows overlap vertically
            diff = prev_row['bbox'][3] - row['bbox'][1] 
            if diff >= OVERLAP_THRESHOLD:
                # Merge the current row with the previous one
                merged_bbox = merge_bboxes(prev_row['bbox'], row['bbox'])
                merged_rows[-1]['bbox'] = merged_bbox
            else:
                # No overlap, so append the current row as is
                merged_rows.append(row)
    # Generate cell coordinates and count cells in each row
    cell_coordinates = []

    for row in merged_rows:
        row_cells = []
        for column in merged_columns:
            cell_bbox = find_cell_coordinates(row, column)
            row_cells.append({'column': column['bbox'], 'cell': cell_bbox})

        # Sort cells in the row by X coordinate
        row_cells.sort(key=lambda x: x['column'][0])

        # Append row information to cell_coordinates
        cell_coordinates.append({'row': row['bbox'], 'cells': row_cells, 'cell_count': len(row_cells)})

    # Sort rows from top to bottom
    cell_coordinates.sort(key=lambda x: x['row'][1])

    return cell_coordinates

def calculate_area(bbox):
    """Calculate the area of a bounding box [x1, y1, x2, y2]."""
    x1, y1, x2, y2 = bbox
    return (x2 - x1) * (y2 - y1)

def calculate_intersection(cell_bbox, spanning_bbox):
    """Calculate the area of the intersection between two bounding boxes."""
    x1 = max(cell_bbox[0], spanning_bbox[0])
    y1 = max(cell_bbox[1], spanning_bbox[1])
    x2 = min(cell_bbox[2], spanning_bbox[2])
    y2 = min(cell_bbox[3], spanning_bbox[3])

    # Ensure there is an actual intersection
    if x1 < x2 and y1 < y2:
        return (x2 - x1) * (y2 - y1)
    return 0  # No intersection

def is_more_than_50_percent_within(cell_bbox, spanning_bbox):
    """Check if more than 50% of the cell's area is within the spanning cell."""
    cell_area = calculate_area(cell_bbox)
    intersection_area = calculate_intersection(cell_bbox, spanning_bbox)
    
    # Check if the intersection area is more than 50% of the cell's area
    return intersection_area > (0.5 * cell_area)

def get_dominant_color(pixels):
    """
    Determine the dominant color from a list of pixel values.
    """
    # Use Counter to count the frequency of each color
    counter = Counter(pixels)
    
    # Return the most common color
    dominant_color = counter.most_common(1)[0][0]
    
    return dominant_color

def extract_edge_pixels(image, side, sample_size=5):
    """
    Extract the first 'sample_size' pixels along the specified side of the image.
    
    :param image: The input image.
    :param side: The side to extract pixels from ("top", "right", "bottom", "left").
    :param sample_size: The number of pixels to sample along the edge.
    :return: A list of pixel values along the edge.
    """
    width, height = image.size
    pixels = image.load()
    
    edge_pixels = []

    if side == "top":
        for x in range(width):
            for y in range(sample_size):
                edge_pixels.append(pixels[x, y])
    elif side == "right":
        for y in range(height):
            for x in range(width - sample_size, width):
                edge_pixels.append(pixels[x, y])
    elif side == "bottom":
        for x in range(width):
            for y in range(height - sample_size, height):
                edge_pixels.append(pixels[x, y])
    elif side == "left":
        for y in range(height):
            for x in range(sample_size):
                edge_pixels.append(pixels[x, y])
    
    return edge_pixels

def add_padding_with_dominant_colors(image, padding_size):
    """
    Add padding to the image independently for each side, using the dominant color 
    detected along the edge of that side.
    
    :param image: The input image.
    :param padding_size: The size of the padding to add (in pixels) to each side.
    :return: A new image with padding added.
    """
    # Extract the dominant colors for each side
    top_color = get_dominant_color(extract_edge_pixels(image, "top"))
    right_color = get_dominant_color(extract_edge_pixels(image, "right"))
    bottom_color = get_dominant_color(extract_edge_pixels(image, "bottom"))
    left_color = get_dominant_color(extract_edge_pixels(image, "left"))
    
    # Apply padding with the dominant color for each side
    padded_image = ImageOps.expand(image, border=(0, padding_size, 0, 0), fill=top_color)
    
    # Apply right padding
    padded_image = ImageOps.expand(padded_image, border=(0, 0, padding_size, 0), fill=right_color)
    
    # Apply bottom padding
    padded_image = ImageOps.expand(padded_image, border=(0, 0, 0, padding_size), fill=bottom_color)
    
    # Apply left padding
    padded_image = ImageOps.expand(padded_image, border=(padding_size, 0, 0, 0), fill=left_color)
    

    return padded_image

def scale_image(pil_image, scale_factor=2):
    width, height = pil_image.size
    new_width = int(width * scale_factor)
    new_height = int(height * scale_factor)
    return pil_image.resize((new_width, new_height), Image.LANCZOS)

def apply_ocr(cell_coordinates, cropped_table, spanning_cells):
    # let's OCR row by row
    # custom_config = r'--oem 3 --psm 6'
    data = dict()
    max_num_columns = 0
    for idx, row in enumerate(tqdm(cell_coordinates)):
      row_text = []
      for cell in row["cells"]:
      
        if len(spanning_cells) > 0:  
            for span_cell in spanning_cells:
                spanning_bbox = span_cell["bbox"]
                if is_more_than_50_percent_within(cell["cell"], spanning_bbox):
                    # If more than 50% of the cell is within the spanning cell, apply OCR to the spanning cell
                    cell_image = cropped_table.crop(spanning_bbox)
                    break
                else:
                # If no spanning cell is found, apply OCR to the original cell
                    cell_image = cropped_table.crop(cell["cell"])
        else:
            cell_image = cropped_table.crop(cell["cell"])

        padding_size = 5
        scale_factor = 2
        # cell_image = remove_lines_from_table(cell_image, line_length_ratio=0.3)
        cell_image = add_padding_with_dominant_colors(cell_image, padding_size)
        cell_image = scale_image(cell_image, scale_factor)
        text = pytesseract.image_to_string(cell_image)
        row_text.append(text.strip())
      if len(row_text) > max_num_columns:
          max_num_columns = len(row_text)

      data[idx] = row_text

    print("Max number of columns:", max_num_columns)

    # pad rows which don't have max_num_columns elements
    # to make sure all rows have the same number of columns
    for row, row_data in data.copy().items():
        if len(row_data) != max_num_columns:
          row_data = row_data + ["" for _ in range(max_num_columns - len(row_data))]
        data[row] = row_data

    return data
        
def objects_to_crops(img, tokens, objects, class_thresholds, padding=10):
    """
    Process the bounding boxes produced by the table detection model into
    cropped table images and cropped tokens.
    """

    table_crops = []
    for obj in objects:
        if obj['score'] < class_thresholds[obj['label']]:
            continue

        cropped_table = {}

        bbox = obj['bbox']
        bbox = [bbox[0]-padding, bbox[1]-padding, bbox[2]+padding, bbox[3]+padding]

        cropped_img = img.crop(bbox)

        table_tokens = [token for token in tokens if box_iou(token['bbox'], bbox).item() >= 0.5]
        for token in table_tokens:
            token['bbox'] = [token['bbox'][0]-bbox[0],
                             token['bbox'][1]-bbox[1],
                             token['bbox'][2]-bbox[0],
                             token['bbox'][3]-bbox[1]]

        # If table is predicted to be rotated, rotate cropped image and tokens/words:
        if obj['label'] == 'table rotated':
            cropped_img = cropped_img.rotate(270, expand=True)
            for token in table_tokens:
                bbox = token['bbox']
                bbox = [cropped_img.size[0]-bbox[3]-1,
                        bbox[0],
                        cropped_img.size[0]-bbox[1]-1,
                        bbox[2]]
                token['bbox'] = bbox

        cropped_table['image'] = cropped_img
        cropped_table['tokens'] = table_tokens

        table_crops.append(cropped_table)

    return table_crops

def convert_img_to_fitz_bbox(bbox, img, page):
    if bbox is None or img is None or page is None:
        return bbox
    
    cx0, cy0, cx1, cy1 = page.cropbox
    x_scale = img.width / page.mediabox.width
    y_scale = img.height / page.mediabox.height
    
    return [
        bbox[0]/x_scale - cx0,
        bbox[1]/y_scale - cy0,
        bbox[2]/x_scale - cx0,
        bbox[3]/y_scale - cy0
    ]
        
def get_table_imgs(page, path, page_num):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = AutoModelForObjectDetection.from_pretrained("microsoft/table-transformer-detection", revision="no_timm").to(device)
    images = convert_from_path(path, first_page=page_num, last_page=page_num, dpi=500)
    
    if(len(images) == 0):
        return [], []
    
    image = images[0]
    detection_transform = transforms.Compose([
        MaxResize(2000),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])

    pixel_values = detection_transform(image).unsqueeze(0)
    pixel_values = pixel_values.to(device)
    
    with torch.no_grad():
        outputs = model(pixel_values)

    id2label = model.config.id2label
    id2label[len(model.config.id2label)] = "no object"
    
    objects = outputs_to_objects(outputs, image.size, id2label)
    tokens = []
    detection_class_thresholds = {
        "table": 0.5,
        "table rotated": 0.5,
        "no object": 10
    }
    crop_padding = 5
    
    table_bboxes = [convert_img_to_fitz_bbox(obj['bbox'], image, page) for obj in objects]
    tables_crops = objects_to_crops(image, tokens, objects, detection_class_thresholds, padding=crop_padding)
    
    table_imgs = []
    for tc in tables_crops:
        ct = tc['image'].convert('RGB')
        border_size = 1
        border_color = (0,0,0)
        padding_size = 15
        padding_color=(255, 255, 255)
        ct = ImageOps.expand(ct, border=border_size, fill=border_color)
        ct = ImageOps.expand(ct, border=padding_size, fill=padding_color)
        table_imgs.append(ct)
    
    return table_imgs, table_bboxes

def per_cell_ocr_to_dataframe(img, df):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    structure_model = TableTransformerForObjectDetection.from_pretrained("microsoft/table-structure-recognition-v1.1-all").to(device)
    structure_model.to(device)

    structure_transform = transforms.Compose([
        MaxResize(2000),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])
         
    pixel_values = structure_transform(img).unsqueeze(0)
    pixel_values = pixel_values.to(device)
    
    with torch.no_grad():
      outputs = structure_model(pixel_values)
      
    structure_id2label = structure_model.config.id2label
    structure_id2label[len(structure_id2label)] = "no object"

    cells = outputs_to_objects(outputs, img.size, structure_id2label)
    
    cell_coordinates = get_cell_coordinates_by_row(cells)
    cell_coordinates = cell_coordinates if cell_coordinates is not None else []
    spanning_cells = [cell for cell in cells if cell["label"] == "table spanning cell"]
    
    num_rows = len(cell_coordinates)
    num_cols = cell_coordinates[0]['cell_count'] if num_rows else 0
    num_cells = num_rows * num_cols
    
    if num_cells > df.size:
        data = apply_ocr(cell_coordinates, img, spanning_cells)
        rows = list(data.values())
        return pd.DataFrame(rows)
    
    return df


def img_to_bytes(img):
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    return buffer.getvalue()

def img_to_df(img):
    """
    Extracts tables from a given PIL image using TesseractOCR and returns a pandas DataFrame.

    :param image: PIL image containing a table
    :return: pandas DataFrame of the extracted table
    """
    tesseract = TesseractOCR()

    # Create an Image object from the provided PIL image
    img_doc = Img(src=img_to_bytes(img))

    # Extract tables from the image
    extracted_tables = img_doc.extract_tables(ocr=tesseract,
                                              implicit_rows=False,
                                              implicit_columns=False,
                                              borderless_tables=True,
                                              min_confidence=20)

    if extracted_tables:
        tables_df = []
        for table in extracted_tables:
            tables_df.append(table.df)
            
        return pd.concat(tables_df)

    return pd.DataFrame()

def df_to_html(df):
    df = df.map(lambda x: x.replace('\n', '').strip() if isinstance(x, str) else x)
    html_buffer = io.StringIO()
    df.to_html(html_buffer, index=False, header=False)
    return html_buffer.getvalue()

def get_table_htmls(page, path, page_num):
    imgs, bboxes = get_table_imgs(page, path, page_num)
    htmls = []
    for img in imgs:
        table_df = img_to_df(img)
        table_df = per_cell_ocr_to_dataframe(img, table_df)
        htmls.append(df_to_html(table_df))
    return htmls, bboxes
    