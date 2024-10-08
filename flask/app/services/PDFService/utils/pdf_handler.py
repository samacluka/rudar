import pymupdf

# def get_pdf_document(path: str, name: str):
#     return read_pdf(path, name)

#Local testing version
def get_pdf_document(file_path):
    try:
        return pymupdf.open(file_path)
    except Exception as e:
        print(f'Failed to read local file {file_path}.')
        return None

