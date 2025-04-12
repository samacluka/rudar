import logging
logger = logging.getLogger(__name__)

from typing import List, Dict, Any

from openai import OpenAI
import tiktoken

from app import Config
from app.models import Answer, Dimension, Prompt, Report, DataType, Parameter, Similarity, UOM, Task
from app.services.ReportParametersService import parse_and_save_json
from app.utils.units_util import get_by_conversions_leading_to

not_found_message = "I Do Not Know!"

usd_per_million_tokens = {
    'gpt-3.5-turbo':          0.5, 
    'gpt-4o-mini':            0.15,
    'gpt-4o-mini-2024-07-18': 0.15,
    'gpt-4o':                 5,   
    'gpt-4o-2024-08-06':      2.5, 
    'gpt-4o-2024-05-13':      5,
    'deepseek-chat':          0.27,
    'deepseek-reasoner':      0.55
}

def get_cost(token_count, model):
    return usd_per_million_tokens.get(model) * float(token_count) / 1000000.0

def get_num_tokens(text, model):
    try:
        encoding = tiktoken.encoding_for_model(model)
    except KeyError:
        encoding = tiktoken.encoding_for_model('gpt-4o')
    return len(encoding.encode(text))

def build_message(prompt: Prompt, similarities: List[Similarity], introduction: str, model: str):
    token_budget = 4096 - 500
    
    question = f"\n\nQuestion: {prompt}"
    
    message = introduction
    for similarity in similarities:
        next_block = f'\n\nText section:\n"""\n{similarity.block.text}\n"""'
        if (get_num_tokens(message + next_block + question, model) > token_budget):
            break
        else:
            message += next_block
    message += question
    
    return message

def get_introduction():
    return f'''
        Use the below text from the mining report to answer the subsequent question. 
        If the answer cannot be found in the text, your response should be "{not_found_message}" and nothing else.
    '''

def get_messages(prompt: Prompt, model: str):
    has_params = prompt.parameters is not None and len(prompt.parameters) > 0
    introduction = get_introduction()
    message = build_message(prompt.llm_prompt, prompt.similarities, introduction, model)
    
    messages = []
    
    if not model.startswith('deepseek'):
        system_message = "You are an expert on Canadian NI 43-101 mining reports."
        if has_params:
            system_message = "You are an expert at structured data extraction on Canadian NI 43-101 mining reports. You will be given unstructured text from a Canadian NI 43-101 mining report and should convert it into the given structure."
        
        messages.append({"role": "system", "content": system_message})
    
    messages.append({"role": "user", "content": message})
    
    return messages

def get_units_entry(parameter: Parameter):
    if parameter is not None and parameter.uom_id is not None:
        all_uom = get_by_conversions_leading_to(parameter.uom_id, 'UOM')
        parameter.uom = next((uom for uom in all_uom if parameter.uom_id == uom.id), None)
    elif parameter is not None and parameter.dimension_id is not None:
        all_uom = Dimension.get_uoms(parameter.dimension_id)
    else:
        return None
    
    all_names = [uom.get_unit() for uom in all_uom if uom is not None]
    enums = [*all_names, "null"]
    filtered_enums = [enum for enum in enums if enum is not None and enum != '']
    if filtered_enums is not None and len(filtered_enums) > 1:
        return {
            "type": "string", 
            "description": f"The unit of measurement for {parameter.variable_name}",
            "enum": filtered_enums
        }

def generate_json(parameters: List[Parameter]) -> Dict[str, Any]:
    required = []
    properties = {}
    result = {
        "type": "json_schema",
        "json_schema": {
            "name": "extracted_parameters",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {},
                "required": [],
                "additionalProperties": False
            }
        }
    }
    
    for parameter in parameters:            
        if parameter.variable_name is not None and parameter.data_type_id is not None:
            units_entry = None
            property_entry = {
                "type": None,
                "description": parameter.short_description,
            }
            
            if parameter.data_type_id == DataType.STRING:
                property_entry["type"] = "string"
                units_entry = get_units_entry(parameter)
                if units_entry is not None:
                    property_entry["enum"] = units_entry["enum"]
                    units_entry = None
            elif parameter.data_type_id == DataType.DATE:
                property_entry["type"] = "string"
                property_entry["description"] += f"\nIn the format YYYY-MM-DD"
            elif parameter.data_type_id == DataType.BOOLEAN:
                property_entry["type"] = "boolean"
            elif parameter.data_type_id == DataType.NUMBER:
                property_entry["type"] = "number"
                units_entry = get_units_entry(parameter)
        
            properties[parameter.variable_name] = property_entry
            required.append(parameter.variable_name)
            if units_entry is not None:
                properties[f'{parameter.variable_name}_units'] = units_entry
                required.append(f'{parameter.variable_name}_units')
    
    logger.info(f"OPENAI structured response parameters: {properties}")
    result["json_schema"]["schema"]["properties"] = properties
    result["json_schema"]["schema"]["required"] = required
    return result

def ask_structured(client, prompt: Prompt, report: Report, task: Task, batch_id: int):
    model=Config.LLM_STRUCTURED_OUTPUT_MODEL
    temperature = 0
    messages = get_messages(prompt, model)
    response_format = generate_json(prompt.parameters)
    
    try:
        response = client.chat.completions.create(model=model, messages=messages, temperature=temperature, response_format=response_format, stream=False)
    except Exception as e:
        logger.error(f"Failed to get OpenAI response: {e}")
        task.save_error_note(f"Failed to get OpenAI response: {e}")

    structured_processing_cost = get_cost(response.usage.total_tokens, model)
    parse_and_save_json(response.choices[0].message.content, prompt.parameters, report, task, batch_id, structured_processing_cost)
    
    unstructured_prcoessing_cost = ask_unstructure(client, prompt, report, task, batch_id)
    
    return structured_processing_cost + unstructured_prcoessing_cost
    
def ask_unstructure(client, prompt: Prompt, report: Report, task: Task, batch_id: int):
    model = Config.LLM_STANDARD_MODEL
    temperature = 0
    messages = get_messages(prompt, model)
    
    answer_message = None
    try:
        response = client.chat.completions.create(model=model, messages=messages, temperature=temperature, stream=False)
        answer_message = response.choices[0].message.content
    except Exception as e:
        logger.error(f"Failed to get OpenAI response: {e}")
        task.add_error_note(f"Failed to get OpenAI response: {e}")
        
    if answer_message.strip() == not_found_message:
        answer_message = None
        
    answer = Answer(
        batch_id=batch_id,
        report_id=report.id,
        prompt_id=prompt.id,
        answer=answer_message,
        processing_cost=get_cost(response.usage.total_tokens, model)
    )
    answer.save()
    
    return answer.processing_cost

def ask_and_save(batch_id: int, prompt: Prompt, report: Report, task: Task):
    if prompt.llm_prompt is None or prompt.similarities is None or len(prompt.similarities) <= 0:
        logger.error('Invalid LLM prompt. Will NOT proceed to LLM.')
        return None
    
    logger.info(f"Getting answer for prompt '{prompt.name}' and report {report.name}")
    
    client = OpenAI(api_key=Config.OPENAI_API_KEY, base_url=Config.OPENAI_API_BASE_URL)
    
    cost = 0
    if prompt.parameters is not None and len(prompt.parameters) > 0:
        cost = ask_structured(client, prompt, report, task, batch_id)
    else:
        cost = ask_unstructure(client, prompt, report, task, batch_id)
    
    return cost