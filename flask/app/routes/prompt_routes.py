from typing import List
from flask import Blueprint, request, jsonify
from app.models import Prompt
from app.services import PromptsService

prompt_bp = Blueprint('prompts', __name__)

@prompt_bp.route('/api/prompts/embeddings/generate', methods=['POST'])
def generatePromptEmbeddings():
    body = request.json
    prompt_ids = body['prompt_ids']
    prompts: List[Prompt] = PromptsService.generate_and_save_prompt_embeddings_by_ids(prompt_ids)
    prompts_with_non_null_embeddings = [prompt.id for prompt in prompts if prompt.search_embedding is not None]
    return jsonify({'success': len(prompts_with_non_null_embeddings) == len(prompt_ids)})