# -*- coding: utf-8 -*-

import os

from sentence_transformers import SentenceTransformer
from scipy import spatial
import pandas as pd
import numpy as np
from openai import OpenAI
import tiktoken
from joblib import Parallel, delayed
from report_parameters_service import ReportParametersService

### EMBEDDING ###

# embedding_model = SentenceTransformer('all-MiniLM-L6-v2') # small
# embedding_model = SentenceTransformer('all-mpnet-base-v2') @ medium
embedding_model = SentenceTransformer("avsolatorio/GIST-large-Embedding-v0", revision=None) # large

def generate_embedding(text):
    return embedding_model.encode(text, convert_to_tensor=False)

def generate_embeddings(blocks, n_jobs=6):
    embeddings = Parallel(n_jobs=n_jobs)(delayed(generate_embedding)(block) for block in blocks)
    return embeddings

# def generate_embeddings(blocks):
#     return embedding_model.encode(blocks, convert_to_tensor=False)
# def generate_embeddings(blocks, batch_size=1):
#     embeddings = []
#     for i in range(0, len(blocks), batch_size):
#         batch = blocks[i:i+batch_size]
#         batch_embeddings = embedding_model.encode(batch, convert_to_tensor=False)
#         embeddings.extend(batch_embeddings)
#         print(i)
#     return np.array(embeddings)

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

def ask(prompt_d):
    if not prompt_d['prompt'] or not prompt_d['blocks'] or len(prompt_d['blocks']) <= 0:
        print('Invalid LLM prompt. Will NOT proceed to LLM.')
        return None
    
    client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    token_budget = 4096 - 500
    
    prompt = prompt_d['prompt']
    blocks = prompt_d['blocks']
    not_found_message = '!IDK!'
    temperature = 0.5
    output_format = None
    
    has_params = ('parameters' in prompt_d) and len(prompt_d['parameters']) > 0
    if has_params:
        temperature = 0.0
        output_format = ReportParametersService.generate_json(prompt_d['parameters'])
    
    introduction = 'Use the below text from the mining report to answer the subsequent question. '
    if output_format:
        introduction += f'Along with your answer, respond with a JSON object in the format: `{output_format}`. To fit this JSON structure convert values to the specified units-of-measure/format if neccessary. '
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
    
    response = client.chat.completions.create(model=llm_model, messages=messages, temperature=temperature)
    response_message = response.choices[0].message.content
    
    report_params = []
    if response_message == not_found_message:
        response_message = None
    elif has_params:
        report_params, json_string = ReportParametersService.process_answer_and_parse_json(response_message, prompt_d['parameters'])
        if json_string:
            response_message.replace(json_string, "")
        
    return response_message, report_params