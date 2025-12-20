import re
import math
import torch
import numpy as np

import tiktoken
import pytesseract
from nltk.tokenize import sent_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from transformers import BertTokenizer, BertModel

from app.services.EmbeddingService import get_fast_text_similarity
from app.services.PDFService.utils.globals import download_punkt, download_stopwords, get_nlp_pipeline
from app.services.PDFService.utils.images import fitz_page_to_image, deskew
from app.config import Config

####################################################################################
################################### LOAD ###########################################
####################################################################################

download_punkt()
download_stopwords()
nlp = get_nlp_pipeline()

#######################################################################################
################################### HELPERS ###########################################
#######################################################################################

def _get_num_tokens(text):
    try:
        encoding = tiktoken.encoding_for_model(Config.LLM_STANDARD_MODEL)
    except KeyError:
        encoding = tiktoken.encoding_for_model('gpt-4o')
    return len(encoding.encode(text))

def _calculate_num_clusters(text, max_clusters=150, min_clusters=10, words_per_cluster=500):
    """
    Calculates the number of clusters dynamically based on the length of the input text.
    
    Args:
        text (str): Cleaned text extracted from the PDF.
        max_clusters (int): Maximum number of clusters to create.
        min_clusters (int): Minimum number of clusters to create.
        words_per_cluster (int): Target number of words per cluster.
    
    Returns:
        int: Calculated number of clusters.
    """
    # Count the number of words in the text
    word_count = len(text.split())
    
    # Calculate the number of clusters based on words per cluster
    num_clusters = math.ceil(word_count / words_per_cluster)
    
    # Ensure the number of clusters is within the specified bounds
    return min(max(num_clusters, min_clusters), max_clusters)

def _generate_embeddings(sentences, model, tokenizer):
    """
    Generate embeddings for a list of sentences using a pre-trained transformer model.
    
    Args:
        sentences (list): List of sentences to generate embeddings for.
        model (BertModel): Pretrained BERT model.
        tokenizer (BertTokenizer): Pretrained BERT tokenizer.
    
    Returns:
        np.ndarray: Embedding vectors for each sentence.
    """
    embeddings = []
    for sentence in sentences:
        inputs = tokenizer(sentence, return_tensors='pt', truncation=True, padding=True, max_length=512)
        with torch.no_grad():
            outputs = model(**inputs)
            embeddings.append(outputs.last_hidden_state.mean(dim=1).squeeze().numpy())
    
    return np.array(embeddings)

def _split_chunk_by_max_tokens(chunk, max_tokens):
    """
    Splits a chunk of text into smaller chunks if it exceeds the max_tokens limit.
    
    Args:
        chunk (str): The text chunk to split.
        max_tokens (int): Maximum number of tokens per chunk.
    
    Returns:
        list: List of smaller text chunks.
    """
    sentences = sent_tokenize(chunk)
    sub_chunks = []
    current_chunk = []
    current_length = 0
    
    for sentence in sentences:
        sentence_length = _get_num_tokens(sentence)
        
        if current_length + sentence_length <= max_tokens:
            current_chunk.append(sentence)
            current_length += sentence_length
        else:
            sub_chunks.append(' '.join(current_chunk))
            current_chunk = [sentence]
            current_length = sentence_length
    
    if current_chunk:
        sub_chunks.append(' '.join(current_chunk))
    
    return sub_chunks

#######################################################################################
##################################### MAIN ############################################
#######################################################################################

def extract_text_from_pdf(doc):
    """
    Extracts text from a PDF file using PyMuPDF, prioritizing native extraction
    and falling back to OCR if needed. Ensures processing is limited to the cropbox.
    
    Args:
        pdf_path (str): Path to the PDF file.
    
    Returns:
        str: Extracted text from the PDF.
    """
    extracted_text = ""
    
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        page_map = {}
        current_index = 0
        
        # Extract text from the cropbox
        text = "\n".join(block[4] for block in page.get_text("blocks"))
        
        # If no text is found, use OCR
        if not text.strip():
            img = fitz_page_to_image(page, dpi=400)
            img = deskew(img)
            text = pytesseract.image_to_string(img, lang="eng", config="--psm 6 --oem 1") 
            
        if text.strip():
            page_map[current_index] = page_num + 1  # Store the starting index and its corresponding page number
            extracted_text += text + "\n"
            current_index += len(extracted_text)
    
    return extracted_text.strip(), page_map

def clean_text(text):
    """
    Cleans the text minimally by removing extra whitespace and preserving special characters, numbers, and formatting.
    
    Args:
        text (str): Raw text extracted from the PDF.
    
    Returns:
        str: Cleaned text.
    """
    text = re.sub(r'\n+', '\n', text)  # Replace multiple newlines with a single newline
    text = re.sub(r'\s+', ' ', text)   # Replace multiple spaces with a single space
    return text.strip()

def chunk_text_tfidf(text, max_tokens=512):
    """
    Chunks text using TF-IDF vectorization and clustering.
    
    Args:
        text (str): Cleaned text extracted from the PDF.
        max_tokens (int): Maximum number of tokens per chunk.
    
    Returns:
        list: List of clustered text chunks.
    """
    num_clusters = _calculate_num_clusters(text)
    sentences = sent_tokenize(text)
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(sentences)
    
    kmeans = KMeans(n_clusters=num_clusters, random_state=42, n_init=20)
    labels = kmeans.fit_predict(tfidf_matrix)
    
    clustered_chunks = [[] for _ in range(num_clusters)]
    for sentence, label in zip(sentences, labels):
        clustered_chunks[label].append(sentence)
    
    final_chunks = []
    for cluster in clustered_chunks:
        if cluster:
            chunk = " ".join(cluster)
            if _get_num_tokens(chunk) > max_tokens:
                sub_chunks = _split_chunk_by_max_tokens(chunk, max_tokens)
                final_chunks.extend([{"text": sub_chunk, "page_number": None} for sub_chunk in sub_chunks if sub_chunk.strip()])
            else:
                if chunk.strip():
                    final_chunks.append({"text": chunk, "page_number": None})
    
    return final_chunks

def chunk_text_semantic_bert(text, max_tokens=512):
    """
    Chunks text using semantic embeddings and clustering.
    
    Args:
        text (str): Cleaned text extracted from the PDF.
        max_tokens (int): Maximum number of tokens per chunk.
    
    Returns:
        list: List of clustered text chunks.
    """
    sentences = sent_tokenize(text)
    num_clusters = _calculate_num_clusters(text)
    
    # Load pre-trained BERT model and tokenizer
    tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
    model = BertModel.from_pretrained('bert-base-uncased')
    
    # Generate sentence embeddings
    sentence_embeddings = _generate_embeddings(sentences, model, tokenizer)
    
    # Perform clustering
    kmeans = KMeans(n_clusters=num_clusters, random_state=42, n_init=20)
    labels = kmeans.fit_predict(sentence_embeddings)
    
    # Organize sentences into clusters
    clustered_chunks = [[] for _ in range(num_clusters)]
    for sentence, label in zip(sentences, labels):
        clustered_chunks[label].append(sentence)
    
    final_chunks = []
    for cluster in clustered_chunks:
        if cluster:
            chunk = " ".join(cluster)
            if _get_num_tokens(chunk) > max_tokens:
                sub_chunks = _split_chunk_by_max_tokens(chunk, max_tokens)
                final_chunks.extend([{"text": sub_chunk, "page_number": None} for sub_chunk in sub_chunks if sub_chunk.strip()])
            else:
                if chunk.strip():
                    final_chunks.append({"text": chunk, "page_number": None})
    
    return final_chunks

def chunk_text_semantic_textrank(text, max_tokens=512):
    """
    Chunks text using TextRank for semantic extraction.
    
    Args:
        text (str): Cleaned text extracted from the PDF.
        max_tokens (int): Maximum number of tokens per chunk.
    
    Returns:
        list: List of clustered text chunks.
    """
    num_clusters = _calculate_num_clusters(text)
    doc = nlp(text)
    
    if not hasattr(doc._, "textrank"):
        raise RuntimeError("TextRank is not properly registered in SpaCy.")
    
    ranked_sentences = [str(sent) for sent in doc._.textrank.summary(limit_phrases=15, limit_sentences=len(sent_tokenize(text)))]
    
    final_chunks = []
    for i in range(num_clusters):
        chunk = ' '.join(ranked_sentences[i::num_clusters])
        if chunk.strip():  # Ensure the chunk is not empty
            if _get_num_tokens(chunk) > max_tokens:
                sub_chunks = _split_chunk_by_max_tokens(chunk, max_tokens)
                final_chunks.extend([{"text": sub_chunk, "page_number": None} for sub_chunk in sub_chunks if sub_chunk.strip()])
            else:
                final_chunks.append({"text": chunk, "page_number": None})
    
    return final_chunks

def chunk_text_fixed_token_size(text, page_map, max_tokens=512, page_offset=0):
    """
    Chunks the text into smaller segments using NLTK's sentence tokenizer, ensuring logical coherence.
    
    Args:
        text (str): Cleaned text extracted from the PDF.
        page_map (dict): Mapping of text indices to page numbers.
        max_tokens (int): Maximum number of tokens per chunk.
        page_offset (int): Offset to add to the page number.
    
    Returns:
        list: List of dictionaries containing text chunks and approximate starting page numbers.
    """
    sentences = sent_tokenize(text)
    chunks = []
    current_chunk = []
    current_length = 0
    start_index = 0
    
    for sentence in sentences:
        sentence_length = _get_num_tokens(sentence)  # Approximate token count
        
        if current_length + sentence_length <= max_tokens:
            current_chunk.append(sentence)
            current_length += sentence_length
        else:
            # Determine the starting page for this chunk
            page_number = max([page for idx, page in page_map.items() if idx <= start_index], default=1)
            chunk_text = ' '.join(current_chunk)
            if chunk_text.strip():  # Ensure the chunk is not empty
                chunks.append({"text": chunk_text, "page_number": page_number + page_offset})
            current_chunk = [sentence]
            current_length = sentence_length
            start_index += len(chunk_text)
    
    if current_chunk:
        page_number = max([page for idx, page in page_map.items() if idx <= start_index], default=1)
        chunk_text = ' '.join(current_chunk)
        if chunk_text.strip():  # Ensure the chunk is not empty
            chunks.append({"text": chunk_text, "page_number": page_number + page_offset})
    
    return chunks

########################################################################################
#################################### NATURAL ###########################################
########################################################################################

def _is_incomplete_sentence(text):
    """
    Determines if a text fragment ends in an incomplete sentence.
    """
    sentences = sent_tokenize(text)
    if not sentences:
        return False
    last_sentence = sentences[-1]
    return not last_sentence.endswith(('.', '!', '?'))

def _remove_single_newlines(text):
    """
    Removes unwanted newlines that are not true paragraph breaks.
    """
    return re.sub(r'(?<!\n)\n(?!\n)', '', text)  # Replace single newlines with space

def _should_merge_paragraphs(prev_paragraph, next_paragraph, similarity_threshold=0.65):
    """
    Determines if two paragraphs should be merged based on similarity and sentence structure.
    """
    similarity = get_fast_text_similarity(prev_paragraph, next_paragraph)
    
    # Increase similarity score if the previous paragraph ends in an incomplete sentence
    # or the next paragraph starts with a lowercase letter
    if _is_incomplete_sentence(prev_paragraph) and (next_paragraph and next_paragraph[0].islower()):
        similarity += 0.3
    
    return similarity > similarity_threshold

def _filter_meaningless_blocks(text_blocks, min_length=10):
    """
    Filters text blocks by removing incomplete or meaningless text

    Args:
        text_blocks (list): A list of dictionaries with "text" and "page_number" keys.
        min_length (int, optional): Minimum character length. Defaults to 10.
    """
    def is_meaningful(text):
        """Checks if text is meaningful using NLP heuristics."""
        doc = nlp(text)
        return any(token.is_alpha for token in doc)  # Ensure there's at least one word
    
    return [block for block in text_blocks if len(block["text"]) >= min_length and is_meaningful(block["text"])]

def _add_overlap_to_blocks(text_blocks, overlap_sentences=0):
    """
    Processing text blocks by creating sentence overlaps between neighboring blocks.
    
    Args:
        text_blocks (list): A list of dictionaries with "text" and "page_number" keys.
        overlap_sentences (int): Number of sentences to use for overlap.
    
    Returns:
        list: A processed list of text blocks with filtering and overlap applied.
    """
    if not overlap_sentences or overlap_sentences <= 0:
        return text_blocks
    
    processed_blocks = []
    
    for i, block in enumerate(text_blocks):
        sentences = sent_tokenize(block["text"])
        
        if i > 0:
            prev_sentences = sent_tokenize(text_blocks[i - 1]["text"])
            sentences = prev_sentences[-overlap_sentences:] + sentences
        
        if i < len(text_blocks) - 1:
            next_sentences = sent_tokenize(text_blocks[i + 1]["text"])
            sentences += next_sentences[:overlap_sentences]
        
        processed_text = " ".join(sentences)
        processed_blocks.append({"text": processed_text, "page_number": block["page_number"]})
    
    return processed_blocks

def chunk_text_natural(doc):
    """
    Extracts text from a PyMuPDF document while preserving the document's natural structure as closely as possible.
    
    Args:
        doc (fitz.Document): A PyMuPDF document object.
    
    Returns:
        list: A list of dictionaries with "text" and "page_number" keys, representing paragraphs.
    """
    text_blocks = []
    prev_paragraph = None
    prev_page_num = None
    
    for page_num, page in enumerate(doc):
        # Extract text blocks with their bounding boxes
        blocks = page.get_text("blocks")
        
        # Clean and process each block
        clean_blocks = []
        for block in blocks:
            x0, y0, x1, y1, text, block_no, block_type = block
            if block_type == 0:  # Block type 0 is text
                text = _remove_single_newlines(text.strip())  # Clean up the text
                if text:  # Only process non-empty text
                    clean_blocks.append(text)
        
        # If there are no blocks on this page, skip to the next page
        if not clean_blocks:
            continue
        
        # Compare the last block of the previous page with the first block of the current page
        if prev_paragraph is not None:
            first_block_current_page = clean_blocks[0]
            if _should_merge_paragraphs(prev_paragraph, first_block_current_page):
                # Merge the last block of the previous page with the first block of the current page
                prev_paragraph += " " + first_block_current_page
                # Remove the first block of the current page since it's now part of the previous paragraph
                clean_blocks.pop(0)
            else:
                # Add the previous paragraph to the list
                text_blocks.append({"text": prev_paragraph, "page_number": prev_page_num})
                prev_paragraph = None
                prev_page_num = None
        
        # Add all blocks on the current page to the text_blocks list
        for i, block in enumerate(clean_blocks):
            if i == len(clean_blocks) - 1:
                # Save the last block of the current page for comparison with the next page
                prev_paragraph = block
                prev_page_num = page_num
            else:
                # Add all other blocks as separate paragraphs
                text_blocks.append({"text": block, "page_number": page_num})
    
    # Add the last remaining paragraph
    if prev_paragraph:
        text_blocks.append({"text": prev_paragraph, "page_number": prev_page_num})
    
    return text_blocks

#####################################################################################
#################################### MAIN ###########################################
#####################################################################################

def get_doc_text_chunked(doc, page_offset, max_tokens=512):
    if Config.CHUNKING_STRATEGY.upper() == 'NATURAL':
        blocks = chunk_text_natural(doc)
        blocks = _filter_meaningless_blocks(blocks)
        blocks = _add_overlap_to_blocks(blocks, Config.OVERLAP_SENTENCES)
        return blocks
    
    if Config.CHUNKING_STRATEGY.upper() in ['BERT', 'TEXTRANK', 'TFIDF', 'SENTENCE']:
        raw_text, page_map = extract_text_from_pdf(doc)
        cleaned_text = clean_text(raw_text)
    else:
        raise ValueError("Invalid Chunking Strategy")
    
    if Config.CHUNKING_STRATEGY.upper() == 'BERT':
        return chunk_text_semantic_bert(cleaned_text, max_tokens)
    elif Config.CHUNKING_STRATEGY.upper() == 'TEXTRANK':
        return chunk_text_semantic_textrank(cleaned_text, max_tokens)
    elif Config.CHUNKING_STRATEGY.upper() == 'TFIDF':
        return chunk_text_tfidf(cleaned_text, max_tokens)
    elif Config.CHUNKING_STRATEGY.upper() == 'FIXED_TOKEN_SIZE':
        return chunk_text_fixed_token_size(cleaned_text, page_map, max_tokens, page_offset)
    else:
        raise ValueError("Invalid Chunking Strategy")