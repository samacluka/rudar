# -*- coding: utf-8 -*-

import os

from sentence_transformers import SentenceTransformer
from scipy import spatial
import pandas as pd

from openai import OpenAI
import tiktoken

import re

from report_parameters_service import ReportParametersService

from dateutil import parser

### EMBEDDING ###

# embedding_model = SentenceTransformer('all-MiniLM-L6-v2') # small
# embedding_model = SentenceTransformer('all-mpnet-base-v2') @ medium
embedding_model = SentenceTransformer("avsolatorio/GIST-large-Embedding-v0", revision=None) # large

def generate_embeddings(texts):
    if isinstance(texts, pd.Series):
        texts = texts.tolist()
        
    return embedding_model.encode(texts, convert_to_tensor=False)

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

cost_per_million_tokens = {
    'gpt-3.5-turbo': 0.5,
    'gpt-4o-mini': 0.15
}

def get_cost_estimate(token_count):
    return cost_per_million_tokens.get(llm_model) * float(token_count) / 1000000.0

def get_num_tokens(text):
    encoding = tiktoken.encoding_for_model(llm_model)
    return len(encoding.encode(text))

def build_message(prompt, blocks, introduction):
    token_budget = 4096 - 500
    
    question = f"\n\nQuestion: {prompt}"
    
    message = introduction
    for block in blocks:
        next_block = f'\n\nText section:\n"""\n{block}\n"""'
        if (get_num_tokens(message + next_block + question) > token_budget):
            break
        else:
            message += next_block
    message += question
    
    return message

def get_introduction(output_format, not_found_message):
    introduction = 'Use the below text from the mining report to answer the subsequent question. '
    if output_format:
        introduction += f'Along with your answer respond with a JSON object in the format: `{output_format}`. To fit this JSON structure convert values to the specified units-of-measure/format if neccessary. This is very important, DO NOT forget to convert to the correct unit-of-measure/format. '
    introduction += f'If the answer cannot be found in the text, your response should be "{not_found_message}" and nothing else. '
    return introduction    

def get_examples():
    parameters = [[
        {'variable_name': 'discoveryDate', 'short_description': 'The date of discovery', 'data_type_id': ReportParametersService.DATA_TYPE_DATE, 'uom_id': ReportParametersService.UOM_DATE, 'uom_name': 'Date', 'uom_abbreviation': 'date', 'uom_description': 'A specific moment in time with precision to the day'},
        {'variable_name': 'isOxygen', 'short_description': 'Whether or not the element is Oxygen', 'data_type_id': ReportParametersService.DATA_TYPE_BOOLEAN, 'uom_id': ReportParametersService.UOM_BOOLEAN, 'uom_name': 'Boolean', 'uom_abbreviation': 'bool', 'uom_description': 'A value that is either True or False'},
        {'variable_name': 'element', 'short_description': 'The chemical element abbreviation', 'data_type_id': ReportParametersService.DATA_TYPE_STRING, 'uom_id': 6, 'uom_name': 'Element Symbol', '': 'N/A', 'uom_description': 'The shorthand for chemical elements'}
    ],
    [
        {'variable_name': 'peakDemand', 'short_description': 'The mass of ore that was mined', 'data_type_id': ReportParametersService.DATA_TYPE_NUMBER, 'uom_id': 5, 'uom_name': 'Gigawatts', 'uom_abbreviation': 'GW', 'uom_description': 'One thousand megawatts. Or in other words, one billion watts.'},
        {'variable_name': 'province', 'short_description': 'The name of the specified Canadian province', 'data_type_id': ReportParametersService.DATA_TYPE_STRING, 'uom_id': ReportParametersService.UOM_VOID, 'uom_name': 'Void', 'uom_abbreviation': 'N/A', 'uom_description': 'No units applicable'},
        {'variable_name': 'provinceAbbreviation', 'short_description': 'The abbreviation of the specified Canadian province', 'data_type_id': ReportParametersService.DATA_TYPE_STRING, 'uom_id': ReportParametersService.UOM_VOID, 'uom_name': 'Void', 'uom_abbreviation': 'N/A', 'uom_description': 'No units applicable'}
    ]]
    prompts = [
        'What is the persons date of birth?',
        'What are the ore tonnes and ounces that are measured and indicated?'
    ]
    blocks = [
        ['Oxygen was discovered independently by Swedish chemist Carl Wilhelm Scheele on December 16th, 1771. However, the name "oxygen" was coined in 1777 by French chemist Antoine Lavoisier, who recognized oxygen as a chemical element.'],
        ['In August 2019, the Ontario electric grid reached a peak demand of 74,820 MW – the highest value ever recorded. Similar peaks were reached in August 2020 and 2021.'],
    ]
    desired_ouput = [
        '{"discoveryDate": "1771-12-16", "isOxygen": True, "element": "O"}',
        '{"peakDemand": 0.07482, "province": "Ontario", "provinceAbbreviation": "ON"}'
    ]
    
    messages = []
    for i in range(len(parameters)):
        ouput_format = ReportParametersService.generate_json(parameters[i])
        introduction = get_introduction(ouput_format, '!IDK!')
        example_input = build_message(prompts[i], blocks[i], introduction)
        example_message = f'Given the input: \'\'\'{example_input}\'\'\', I expect the output: \'\'\'{desired_ouput[i]}\'\'\'.'
        messages.append({"role": "user", "content": example_message})
    
    return messages
    

def get_messages(prompt_d, not_found_message):
    temperature = 0.5
    output_format = None
    
    has_params = ('parameters' in prompt_d) and len(prompt_d['parameters']) > 0
    if has_params:
        temperature = 0.0
        output_format = ReportParametersService.generate_json(prompt_d['parameters'])
    
    introduction = get_introduction(output_format, not_found_message)
    message = build_message(prompt_d['llm_prompt'], prompt_d['blocks'], introduction)
    num_tokens = get_num_tokens(message) + 275 + 262 # ++ the examples
    estimated_cost = get_cost_estimate(num_tokens)
    print(f"Expected cost for prompt {prompt_d['id']}: {estimated_cost} USD")
    
    messages = [
        {"role": "system", "content": "You answer questions about this Canadian NI 43-101 mining report."},
        *get_examples(),
        {"role": "user", "content": message}
    ]
    
    return messages, temperature, has_params

def ask(prompt_d):
    if 'llm_prompt' not in prompt_d or 'blocks' not in prompt_d or len(prompt_d['blocks']) <= 0:
        print('Invalid LLM prompt. Will NOT proceed to LLM.')
        return None
    
    client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    not_found_message = '!IDK!'
    
    messages, temperature, has_params = get_messages(prompt_d, not_found_message)
    
    response = client.chat.completions.create(model=llm_model, messages=messages, temperature=temperature)
    response_message = response.choices[0].message.content
    
    report_params = []
    if response_message == not_found_message:
        response_message = None
    elif has_params:
        report_params, json_string = ReportParametersService.process_answer_and_parse_json(response_message, prompt_d['parameters'])
        if json_string:
            response_message = response_message.replace(json_string, "")
            response_message = re.sub(r'```json\s*?```', "", response_message)
    
    return response_message, report_params