import time
import pandas as pd
from pdf_service import get_blocks_from_pdf
from ai_service import generate_embeddings

def main():
    # File path to the PDF
    file_path = r"C:\Users\Ana\OneDrive - IR INSTITUT ZA VESTACKU INTELIGENCIJU SRBIJE\Desktop\LUKA_PROJ\pdfs\jds_-_maritime_hammerdown_2022_fs_technical_report.pdf"

    # Extract blocks from PDF
    blocks = get_blocks_from_pdf(file_path)

    # Convert blocks to DataFrame
    blocks_df = pd.DataFrame(blocks)

    # Extract text values from blocks
    blocks_values = list(blocks_df['text'])

    # Start timing
    start_time = time.time()

    # Generate embeddings
    embeddings = generate_embeddings(blocks_values)

    # End timing
    end_time = time.time()

    # Calculate elapsed time
    elapsed_time = end_time - start_time

    # Print elapsed time
    print(f"Time taken to generate embeddings: {elapsed_time} seconds")

    # Optionally: Save embeddings to a file
    # pd.DataFrame(embeddings).to_csv('embeddings.csv', index=False)

if __name__ == "__main__":
    main()




