# -*- coding: utf-8 -*-

import os
import pandas as pd
import time

from multiprocessing import Pool, cpu_count

from pdf_service import get_blocks_from_pdf
from ai_service import generate_embeddings, get_top_search_results, ask
from db import insert_blocks, insert_similarities, get_all_prompts, get_blocks_by_report_id, get_prompts_with_similarities_text_by_report_id, insert_answers, save_prompt_embeddings, insert_report_parameters
from crypto import sha256

### GLOBALS ###

num_workers = min(4, cpu_count())

### PRIVATE ###

def build_hash_map(list_of_dicts):
    hash_map = {}
    
    for entry in list_of_dicts:
        hash_value = entry.get('hash')
        id_value = entry.get('id')
        if hash_value is not None and id_value is not None:
            hash_map[hash_value] = id_value
    
    return hash_map

def get_blocks(file_name):
    blocks = get_blocks_from_pdf(file_name)
    print(f'Found {len(blocks)} blocks')
    print('Building block dataframe')
    blocks = pd.DataFrame(blocks)
    
    print(f'Generating block embeddings with {num_workers} workers using multiprocessing')
    # Reset the index of the DataFrame
    blocks.reset_index(drop=True, inplace=True)
    
    # Batch the blocks into num_workers groups
    batch_size = len(blocks) // num_workers + (len(blocks) % num_workers > 0)
    batches = [blocks['text'][i:i + batch_size].reset_index(drop=True) for i in range(0, len(blocks), batch_size)]
    
    with Pool(processes=num_workers) as pool:
        embeddings_batches = pool.map(generate_embeddings, batches)
    
    # Flatten the list of lists to a single list of embeddings
    embeddings = [embedding for batch in embeddings_batches for embedding in batch]
    blocks['embedding'] = embeddings
    return blocks

def get_similarities(blocks, prompts, hash_map):
    similarities = []
    for prompt in prompts:
        if not prompt['search_embedding']:
            print('Prompt Search Embedding is empty. Generating and committing to database.')
            query_embedding = generate_embeddings(prompt['search_prompt']).tolist()
            prompt['search_embedding'] = query_embedding
            save_prompt_embeddings([prompt])
        
        results = get_top_search_results(prompt['search_embedding'], blocks, top_n=10)
        for result in results:
            hash_key = sha256(result['text'])
            if hash_key in hash_map:
                similarities.append({'block_id': hash_map[hash_key], 'prompt_id': prompt['id'], 'prompt': prompt['search_prompt'], 'relatedness': result['relatedness']})
            else:
                print(f"Key {hash_key} not found in hash_map.")
    
    return similarities

### PUBLIC ###

def generate_prompt_embeddings(prompt_ids):
    if len(prompt_ids) == 0:
        return True
    
    prompts = get_all_prompts()
    short_list = []
    for prompt in prompts:
        if prompt['id'] in prompt_ids:
            prompt['search_embedding'] = generate_embeddings(prompt['search_prompt'])
            short_list.append(prompt)
            
    return save_prompt_embeddings(short_list)
            

def process_report(file_name, report_id):
    start_time = time.time()
    print('Getting prompts for report: ', report_id)
    prompts = get_all_prompts()
    print('Extracting blocks')
    blocks = get_blocks(file_name)
    print('Commiting blocks to database')
    inserted = insert_blocks(blocks.to_dict('records'), report_id)
    hash_map = build_hash_map(inserted)
    print('Getting similarities')
    similarities = get_similarities(blocks, prompts, hash_map)
    print('Comitting similarities to database')
    insert_similarities(similarities)
    ask_llm(report_id)
    minutes, seconds = divmod(time.time() - start_time, 60)
    print(f'Finished Processing Report in {int(minutes)} minutes and {seconds:.6f} seconds')
    
def ask_llm(report_id):
    if not os.getenv('OPENAI_API_KEY'):
        print('No open ai key. Skipping LLM.')
        return
    
    print(f'Asking LLM for report {report_id}')
    prompts = get_prompts_with_similarities_text_by_report_id(report_id)
    answers = []
    for prompt in prompts:
        if 'llm_prompt' in prompt and 'blocks' in prompt and len(prompt['blocks']) > 0:
            answer, report_params = ask(prompt)
            answers.append({'report_id': report_id, 'prompt_id': prompt['id'], 'prompt': prompt['llm_prompt'], 'answer': answer})
            if report_params and len(report_params) > 0:
                insert_report_parameters(report_id, report_params)
                
    insert_answers(answers)
    
def searchPDF(report_id, prompt):
    print(f'Getting blocks for report {report_id}')
    blocks = get_blocks_by_report_id(report_id)
    blocks = pd.DataFrame(blocks)
    print('Generating query embedding')
    prompt_embedding = generate_embeddings(prompt).tolist()
    print('Searching PDF')
    forDB = []
    retVal = []
    results = get_top_search_results(prompt_embedding, blocks, top_n=10)
    for result in results:
        forDB.append({'block_id': result['id'], 'prompt_id': None, 'prompt': prompt, 'relatedness': result['relatedness']})
        retVal.append({'promptText': prompt, 'block': {'id': result['id'], 'pageNum': result['page_num'], 'text': result['text']}, 'relatedness': result['relatedness']})
        
    print('Comitting similarities to database')
    insert_similarities(forDB)

    return retVal
    
    