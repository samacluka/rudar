# -*- coding: utf-8 -*-

import os

from sentence_transformers import SentenceTransformer
from scipy import spatial
import pandas as pd

from openai import OpenAI
import tiktoken

### EMBEDDING ###

# embedding_model = SentenceTransformer('all-MiniLM-L6-v2') # small
# embedding_model = SentenceTransformer('all-mpnet-base-v2') @ medium
embedding_model = SentenceTransformer("avsolatorio/GIST-large-Embedding-v0", revision=None) # large

def generate_embeddings(blocks):
    return embedding_model.encode(blocks, convert_to_tensor=False)

def get_top_search_results(
    query_embedding,
    df: pd.DataFrame,
    relatedness_fn=lambda x, y: 1 - spatial.distance.cosine(x, y),
    top_n: int = 100
) -> tuple[list[str], list[float]]:
    
    top_n = min(top_n, len(df))
    
    objs_and_relatednesses = [
        (row, relatedness_fn(query_embedding, row["embedding"]))
        for i, row in df.iterrows()
    ]
    objs_and_relatednesses.sort(key=lambda x: x[1], reverse=True)
    objs = [{**row, 'relatedness': f} for row, f in objs_and_relatednesses]
    return objs[:top_n]


### LLM ###

llm_model = 'gpt-3.5-turbo' # $0.5 / million tokens
#llm_model = 'gpt-4o-mini' # $0.15 / million tokens

def num_tokens(text, model):
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(text))

def ask(prompt_blocks_dict):
    prompt = prompt_blocks_dict['prompt']
    output_format = prompt_blocks_dict['output_format'].strip() if prompt_blocks_dict['output_format'] else None
    blocks = prompt_blocks_dict['blocks']
    not_found_message = '!IDK!'
    
    if not prompt or not blocks or len(blocks) <= 0:
        return None
    
    client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    token_budget = 4096 - 500
    
    introduction = 'Use the below text from the mining report to answer the subsequent question. '
    if output_format:
        introduction += f'If you have an answer, respond with a JSON object in the format: `{output_format}`. '
    introduction += f'If the answer cannot be found in the text, your response should be "{not_found_message}" and nothing else. '
    
    question = f"\n\nQuestion: {prompt}"
    message = introduction
    for block in blocks:
        next_block = f'\n\nText section:\n"""\n{block}\n"""'
        if (num_tokens(message + next_block + question, llm_model) > token_budget):
            break
        else:
            message += next_block
    message += question
    messages = [{"role": "system", "content": "You answer questions about the mining report."}, {"role": "user", "content": message}]
    response = client.chat.completions.create(
        model=llm_model,
        messages=messages,
        temperature=0.5)
    response_message = response.choices[0].message.content
    if response_message == not_found_message:
        response_message = None
    return response_message