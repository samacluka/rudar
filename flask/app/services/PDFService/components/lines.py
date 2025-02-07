import re
import math
import tiktoken
import torch
import numpy as np

import pytesseract
from nltk.tokenize import sent_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from transformers import BertTokenizer, BertModel

from app.services.PDFService.utils.globals import download_punkt, download_stopwords, get_nlp_pipeline
from app.services.PDFService.utils.images import fitz_page_to_image, deskew, to_cv2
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

encoding = tiktoken.encoding_for_model(Config.LLM_STANDARD_MODEL)
def _get_num_tokens(text):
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
        rect = page.cropbox  # Restrict to cropbox area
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

def chunk_text_sentence(text, page_map, max_tokens=512, page_offset=0):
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

def get_doc_text_chunked(doc, page_offset, max_tokens=512):
    raw_text, page_map = extract_text_from_pdf(doc)
    cleaned_text = clean_text(raw_text)
    
    if Config.CHUNKING_STRATEGY.upper() == 'BERT':
        return chunk_text_semantic_bert(cleaned_text, max_tokens)
    elif Config.CHUNKING_STRATEGY.upper() == 'TEXTRANK':
        return chunk_text_semantic_textrank(cleaned_text, max_tokens)
    elif Config.CHUNKING_STRATEGY.upper() == 'TFIDF':
        return chunk_text_tfidf(cleaned_text, max_tokens)

    return chunk_text_sentence(cleaned_text, page_map, max_tokens, page_offset)