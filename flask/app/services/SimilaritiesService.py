from typing import List
import pandas as pd
from sqlalchemy.orm import Session

from app import get_db_session
from app.models import Block, Prompt, Similarity, Report
from app.services import PromptsService
from app.services.EmbeddingService import get_top_search_results
from app.utils.crypto_util import sha256

def insert_similarities(similarities: List[Similarity]):
    if not similarities:
        print('No similarities to commit')
        return
    
    session: Session = get_db_session()
    
    for similarity in similarities:
            similarity.hash = sha256(similarity.prompt_text)

    try:
        session.add_all(similarities)
        session.flush()
        session.commit()
        print(f"{len(similarities)} record(s) inserted successfully into similarities table")

    except Exception as e:
        session.rollback()
        print(f"Error occurred: {e}")
    
    return similarities

def generate_and_save_similarities(blocks: List[Block], prompts: List[Prompt], report: Report):
    blockDict = [
        {column.name: getattr(block, column.name) for column in Block.__table__.columns}
        for block in blocks
    ]
    
    blockDf = pd.DataFrame(blockDict)
    
    prompts_to_generate_embeddings_for = [prompt for prompt in prompts if prompt.search_embedding is None]
    prompt_ids_to_generate_embeddings_for = [prompt.id for prompt in prompts_to_generate_embeddings_for]
    if len(prompts_to_generate_embeddings_for) > 0:
        print(f'Prompt Search Embedding is empty for {prompt_ids_to_generate_embeddings_for}. Generating and committing to database.')
        unModifiedPrompts = [prompt for prompt in prompts if prompt.id not in prompt_ids_to_generate_embeddings_for]
        modifiedPrompts = PromptsService.generate_and_save_prompt_embeddings(prompts_to_generate_embeddings_for)
        prompts = unModifiedPrompts + modifiedPrompts
    
    similarities: List[Similarity] = []
    for prompt in prompts:
        results = get_top_search_results(prompt.search_embedding, blockDf, top_n=10)
        for result in results:
            similarities.append(
                Similarity(
                    report_id=report.id,
                    block_id=result['id'],
                    prompt_id=prompt.id,
                    prompt_text=prompt.search_prompt,
                    relatedness=result['relatedness']
                )
            )
    
    print("num similarities: ", len(similarities))
    return insert_similarities(similarities)
    