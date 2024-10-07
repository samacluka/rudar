import pandas as pd
import pdfplumber
import os

# Helper function to get the name of the PDF file without the extension
def get_pdf_name(pdf_path):
    return os.path.splitext(os.path.basename(pdf_path))[0]

# Check if DataFrame is empty. Meaning extraction likely failed.
def check_empty(df):
    return not df.empty  # Return True if not empty

# Check for excessive NaN values in the DataFrame.
def check_nan_values(df, threshold=0.5):
    nan_ratio = df.isnull().mean().mean()
    return nan_ratio <= threshold  # Return True if within threshold

# Check for row length consistency
def check_row_length_consistency(df, threshold=0.5):
    row_lengths = df.apply(lambda row: row.count(), axis=1)
    return row_lengths.std() <= threshold  # Return True if within threshold

# Check for a valid header (i.e., the first row isn't mostly NaN)
def check_header(df, threshold=0.5):
    header = df.iloc[0]  # Assume the first row is the header
    return header.isnull().mean() <= threshold  # Return True if header is valid

# Check for value uniformity (e.g., too many repeated values)
def check_value_uniformity(df, threshold=0.9):
    most_common_value_ratio = df.apply(lambda col: col.value_counts(normalize=True).max()).mean()
    return most_common_value_ratio <= threshold  # Return True if within threshold

# Check if the DataFrame looks like a table (minimum rows/columns)
def check_table_structure(df, min_rows=2, min_cols=2):
    return df.shape[0] >= min_rows and df.shape[1] >= min_cols  # Return True if valid

# Check if DataFrame has more than 1 row and 1 column
def check_minimum_size(df, min_rows=2, min_cols=2):
    return df.shape[0] >= min_rows and df.shape[1] >= min_cols  # Return True if valid

# Main function to evaluate the success of the extraction by applying multiple checks
def evaluate_extraction(df):
    # Apply all the checks
    if not check_empty(df):
        return False, "DataFrame is empty."
    
    if not check_nan_values(df, threshold=0.5):
        return False, "Too many NaN values."
    
    if not check_row_length_consistency(df):
        return False, "Row length inconsistency."
    
    if not check_table_structure(df):
        return False, "Table structure is invalid (too few rows/columns)."
    
    if not check_value_uniformity(df):
        return False, "Highly repetitive values."
    
    if not check_header(df):
        return False, "Header seems invalid or missing."
    
    # Check minimum size for rows and columns
    if not check_minimum_size(df, min_rows=2, min_cols=2):
        return False, "DataFrame must have more than one row and one column."
    
    return True, "Extraction successful."

# Function to extract tables from a PDF
def extract_tables_from_pdf(pdf_path):
    tables = []
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                # Use find_tables() to get both the table and its bounding box
                for table in page.find_tables():
                    df = pd.DataFrame(table.extract())  # Convert table to DataFrame
                    tables.append((df, page, table.bbox))  # Append the table DataFrame, page, and bounding box
        return tables
    except Exception as e:
        print(f"Error extracting tables: {e}")
        return []

#---------------------------------------------------------------------------------------------
#
# NOTE: This function needs to change depending on the extraction service we decide to use.
# this is right now hardcoded for pdfplumber
#
# Function to save a "screenshot" of the invalid table area in the PDF
def save_table_screenshot(page, bbox, index, output_folder):
    # Convert bbox to image and save it
    cropped_page = page.within_bbox(bbox)
    image = cropped_page.to_image()

    # Create the output file path
    output_image_path = os.path.join(output_folder, f"failed_table_{index}.png")
    
    # Save the image to the specified folder
    image.save(output_image_path)
    print(f"Screenshot of failed table saved to {output_image_path}")
#---------------------------------------------------------------------------------------------

# Function to evaluate tables from a PDF
def evaluate_tables_from_pdf(pdf_path, output_folder='failed_table_images'):
    tables = extract_tables_from_pdf(pdf_path)
    results = {}

    # Get the PDF name without the extension to create a subfolder
    pdf_name = get_pdf_name(pdf_path)
    
    # Create the parent folder and subfolder for the PDF
    pdf_output_folder = os.path.join(output_folder, pdf_name)
    os.makedirs(pdf_output_folder, exist_ok=True)
    
    for i, (table, page, bbox) in enumerate(tables):
        valid, message = evaluate_extraction(table)
        results[f"Table {i+1}"] = (valid, message)
        
        # If table is invalid, save the screenshot
        if not valid:
            save_table_screenshot(page, bbox, i + 1, pdf_output_folder)
    
    return results

# Main script execution
if __name__ == "__main__":
    pdf_path = "./test-reports/Test-3.pdf" # File name here
    if os.path.exists(pdf_path):
        results = evaluate_tables_from_pdf(pdf_path)
        for table_name, (is_valid, message) in results.items():
            print(f"{table_name}: {message}")
    else:
        print("The specified file does not exist.")
