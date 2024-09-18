import logging
logger = logging.getLogger()

from sentence_transformers import SentenceTransformer
from scipy import spatial
import pandas as pd
import torch
from app import Config

if torch.cuda.is_available():
    device = torch.device("cuda")
    torch.cuda.empty_cache()
    print(f"CUDA is available. Using GPU: {torch.cuda.get_device_name(device)}")
    print(f"CUDA Memory allocated: {torch.cuda.memory_allocated()} bytes")
    print(f"CUDA Memory cached: {torch.cuda.memory_reserved()} bytes")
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

def generate_embeddings(texts, batch_size = 1, _depth = 0):
    logger.info(f"Generating embeddings for {len(texts)} texts.")

    if _depth > 10:
        raise RuntimeError("Maximum recurision depth exceeded. CUDA Embedding is not working as expected.")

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
