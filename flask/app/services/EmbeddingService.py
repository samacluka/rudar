import logging
logger = logging.getLogger(__name__)

from sentence_transformers import SentenceTransformer, util
from scipy import spatial
import pandas as pd
import torch
from app import Config

total_memory = 0
if torch.cuda.is_available():
    device = torch.device("cuda")
    torch.cuda.empty_cache()
    gpu_properties = torch.cuda.get_device_properties(device)
    total_memory = gpu_properties.total_memory  # Total memory in bytes
    print(f"CUDA is available. Using GPU: {torch.cuda.get_device_name(device)}")
    print(f"Total CUDA Memory: {total_memory / (1024 ** 2):.2f} MB")
else:
    device = torch.device("cpu")
    print("CUDA is not available. Using CPU.")

# all-MiniLM-L6-v2  --> small
# all-mpnet-base-v2  --> medium
# avsolatorio/GIST-large-Embedding-v0  --> large
embedding_model = SentenceTransformer(Config.EMBEDDING_MODEL, revision=None, device=device)

def cleanup():
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

def calculate_batch_size():
    """Calculate a suitable batch size based on GPU memory."""
    base_batch_size = 1
    memory_per_sample = 2 * 1024 * 1024 * 1024  # Approx memory usage per sample in bytes (this is an estimate)
    max_batch_size = total_memory // memory_per_sample
    batch_size = max(base_batch_size, min(max_batch_size, 64))  # Max 64 for safety
    return batch_size

def generate_embeddings(texts, batch_size = None, _depth = 0):
    logger.info(f"Generating embeddings for {len(texts)} texts.")

    if _depth > 10:
        cleanup()
        raise RuntimeError("Maximum recurision depth exceeded. CUDA Embedding is not working as expected.")

    if batch_size is None:
        batch_size = calculate_batch_size()

    if batch_size < 1:
        batch_size = 1

    if isinstance(texts, pd.Series):
        texts = texts.tolist()
    
    all_res = []
    for i in range(0, len(texts), batch_size):
        batch = texts[i:i + batch_size]
        try:
            res = embedding_model.encode(batch, convert_to_tensor=False, device=device)
            all_res.extend(res.tolist())
        except Exception as e:
            logger.error(f"An error occurred: {e}")
            return generate_embeddings(texts, batch_size=batch_size // 2, _depth=_depth+1)
        
    cleanup()
    return all_res


def get_top_search_results(
    query_embedding,
    df: pd.DataFrame,
    relatedness_fn=lambda x, y: 1 - spatial.distance.cosine(x, y),
    top_n: int = 100,
    embeddingColumn: str = 'embedding'
):
    
    top_n = min(top_n, len(df))
    
    objs_and_relatednesses = [
        (row, relatedness_fn(query_embedding, row[embeddingColumn]))
        for i, row in df.iterrows()
    ]
    objs_and_relatednesses.sort(key=lambda x: x[1], reverse=True)
    objs = [{**row, 'relatedness': f} for row, f in objs_and_relatednesses]
    return objs[:top_n]

# Load the pre-trained Sentence Transformer model for paraphrase detection and sentence similarity. (header detection)
paraphrase_model = SentenceTransformer('paraphrase-MiniLM-L6-v2', device=device)

def get_text_similarity(text1, text2):
        try:
            # Calculate cosine similarity between the two embeddings
            embeddings = paraphrase_model.encode([text1, text2])
            return util.pytorch_cos_sim(embeddings[0], embeddings[1]).item()
        except Exception as e:
            logger.error(e)
            return 0