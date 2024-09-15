import logging
logger = logging.getLogger()

from sentence_transformers import SentenceTransformer
from scipy import spatial
import pandas as pd
import torch
from app import Config

if torch.cuda.is_available():
    device = torch.device("cuda:0")
    print(f"CUDA is available. Using GPU: {torch.cuda.get_device_name(device)}")
else:
    device = torch.device("cpu")
    print("CUDA is not available. Using CPU.")

# all-MiniLM-L6-v2  --> small
# all-mpnet-base-v2  --> medium
# avsolatorio/GIST-large-Embedding-v0  --> large
embedding_model = SentenceTransformer(Config.EMBEDDING_MODEL, revision=None, device=device)

def generate_embeddings(texts):
    if isinstance(texts, pd.Series):
        texts = texts.tolist()
        
    return embedding_model.encode(texts, convert_to_tensor=False)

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
