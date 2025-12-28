import logging
logger = logging.getLogger(__name__)

import json
from typing import List, Dict, Any

from openai import OpenAI

from app import Config
from app.models import Answer, Dimension, Prompt, Report, DataType, Parameter, Similarity, Task
from app.services.ReportParametersService import parse_and_save_json
from app.services.SearchService import SearchService
from app.utils.units_util import get_by_conversions_leading_to
from app.utils.cost_util import get_input_cost, get_output_cost

class MessageFormatter:
    
    NOT_FOUND_MSG = "I Do Not Know!"
    SECTION_DELIMITER = "--- Section ---\n"
    LINE_BREAK = "\n"
    
    def __init__(self, parameters: List[Parameter]):
        self.has_params = parameters is not None and len(parameters) > 0
        self.parameters = parameters
        self.response_format = self._get_response_format() if self.has_params else None
        
    def get_system_prompt(self, max_num_iteration) -> str:
        sys_prompt = f"""
            You are an expert research assistant specializing in Canadian NI 43-101 mining reports.
            
            You have {max_num_iteration} iterative agentic attempts to answer the user's question.

            Workflow:
            - Use tools to get information about the report
            - Modify your search query as necessary (use multiple tools per iteration)
            - Stop when confident
            - If answer cannot be found, reply exactly: "{MessageFormatter.NOT_FOUND_MSG}"
            
            Here is an example:
            {self._get_example()}
        """
        logger.info(f"System Prompt: {sys_prompt}")
        return sys_prompt
    
    @staticmethod
    def get_section_str(text: str) -> str:
        return f"{MessageFormatter.SECTION_DELIMITER}{text}"
    
    @staticmethod
    def get_context_str(similarities: List[Similarity]) -> str:
        return MessageFormatter.LINE_BREAK.join([MessageFormatter.get_section_str(r.block.text) for r in similarities])
        
    @staticmethod
    def _get_allowed_units(parameter: Parameter):
        if parameter is not None and parameter.uom_id is not None:
            all_uom = get_by_conversions_leading_to(parameter.uom_id, 'UOM')
            parameter.uom = next((uom for uom in all_uom if parameter.uom_id == uom.id), None)
        elif parameter is not None and parameter.dimension_id is not None:
            all_uom = Dimension.get_uoms(parameter.dimension_id)
        else:
            return None
        
        all_names = [uom.get_name() for uom in all_uom if uom is not None]
        filtered = [name for name in all_names if name and name.strip() != '']
        return filtered if len(filtered) > 0 else None

    def _get_response_format(self) -> Dict[str, Any]:
        required = []
        properties = {}
        
        for parameter in self.parameters:            
            if parameter.variable_name and parameter.data_type_id:
                base_type = "string"
                if parameter.data_type_id == DataType.BOOLEAN: base_type = "boolean"
                elif parameter.data_type_id == DataType.NUMBER: base_type = "number"
                
                units = MessageFormatter._get_allowed_units(parameter)

                value_schema = {"type": base_type}
                
                if parameter.data_type_id == DataType.DATE:
                    value_schema["format"] = "date"
                
                if parameter.data_type_id == DataType.STRING and units:
                    value_schema["enum"] = units

                property_entry = {
                    "description": parameter.short_description,
                    "anyOf": [
                        {"type": "null"},
                        value_schema
                    ]
                }

                properties[parameter.variable_name] = property_entry
                required.append(parameter.variable_name)
                
                if units and parameter.data_type_id == DataType.NUMBER:
                    properties[f'{parameter.variable_name}_units'] = {
                        "description": f"The unit of measurement for {parameter.variable_name}",
                        "anyOf": [
                            {"type": "null"},
                            {
                                "type": "string",
                                "enum": units
                            }
                        ]
                    }
                    required.append(f'{parameter.variable_name}_units')
        
        return {
            "type": "json_schema",
            "json_schema": {
                "name": "extracted_parameters",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": properties,
                    "required": required,
                    "additionalProperties": False
                }
            }
        }

    def _get_example(self) -> Dict[str, bool]:    
        data_types = set()    
        for param in self.parameters:
            if param.data_type_id:
                data_types.add(param.data_type_id)
        
        question = "What species of lizard was being examined?"
        chunks = []
        params = []
        expected = MessageFormatter.NOT_FOUND_MSG
        
        chunks.append("Photosynthesis in plants was not studied.")
        
        if DataType.STRING in data_types:
            question = "What was the name of the protein being researched?"
            chunks.append("The protein studied was Cyclin-Dependent Kinase 2.")
            params.append({"proteinName": "Cyclin-Dependent Kinase 2"})
        
        if DataType.NUMBER in data_types:
            question = "What was the dividion rate of the cells?"
            chunks.append("Cell division rate was 24 per day.")
            params.append({"divisionRate": 24, "divisionRate_units": "Each per day"})
            
        chunks.append("DNA replication mechanisms were not examined.")
        
        if DataType.BOOLEAN in data_types:
            question = "Did the cells contain a mitochondria?"
            chunks.append("Mitochondria were present.")
            params.append({"containMitochondria": True})
        
        if DataType.DATE in data_types:
            question = "When did the research begin?"
            chunks.append("Research began March 15, 2023.")
            params.append({"researchStartDate": "2024-03-15"})
        
        if len(data_types) == 0:
            question = "Where was the research conducted?"
            chunks.append("The study was conducted at the Institute for Cellular Studies.")
            expected = "Institute for Cellular Studies"
            
        chunks.append("The role of ribosomes was discussed but not documented.")
        
        chunks = [MessageFormatter.get_section_str(chunk) for chunk in chunks]
        content = MessageFormatter.SECTION_DELIMITER + ' '.join(chunks)
        
        return f"""
            Given the following question:
            ```
            {question}
            ```
            
            And text sections from tool usage:
            ```
            {content}
            ```
            
            And your answer should be:
            ```
            {expected}
            ```
        """

class AgentState:
    """Manages the conversation history, token costs, and iteration count."""    
    def __init__(self, model: str, prompt: Prompt, formatter: MessageFormatter, max_iterations: int = 6):
        self.model = model
        self.prompt = prompt
        self.messages = [
            {"role": "system", "content": formatter.get_system_prompt(max_iterations)},
            {"role": "user", "content": prompt.text}
        ]
        self.iterations = 0
        self.max_iterations = max_iterations
        self.total_cost = 0.0
        self.final_content = None
        self.last_similarities = None
        
    def update(self, completion):
        self.update_cost(completion.usage)
        self.add_message(completion.choices[0].message)

    def add_message(self, message: Any):
        self.messages.append(message)

    def update_cost(self, usage: Any):
        self.total_cost += get_input_cost(usage.prompt_tokens) + get_output_cost(usage.completion_tokens)
    
    def set_last_similarities(self, similarities: List[Similarity]):
        self.last_similarities = similarities
    
    def is_valid_final_content(self) -> bool:
        """Checks if the result is meaningful or just a 'Not Found' state."""
        if not self.final_content or self.final_content.strip() == MessageFormatter.NOT_FOUND_MSG:
            return False
            
        try:
            data = json.loads(self.final_content)
            if isinstance(data, dict):
                if all(value is None for value in data.values()):
                    return False
        except (json.JSONDecodeError, TypeError):
            pass
            
        return True

    def commit_last_similarities(self):
        if not self.last_similarities or len(self.last_similarities) == 0:
            return
        
        for similarity in self.last_similarities:
            similarity.prompt_id = self.prompt.id
    
        Similarity.saveAll(self.last_similarities)
    
class SearchTool:
    """Encapsulates the search logic for the agent."""
    def __init__(self, report_id: int):
        self.report_id = report_id

    def call(self, name: str, args: Dict) -> List[Similarity]:
        similarities = []
        if name == "vector_search":
            top_n = min(args.get("top_n", 10), 25)
            similarities = SearchService.vector(args.get("query"), self.report_id, top_n)
        elif name == "lucene_search":
            similarities = SearchService.query(args.get("query"), self.report_id, args.get("page", 0), args.get("size", 10))
        else:
            return "Error: Unknown tool."
        
        return similarities

    @staticmethod
    def get_definitions():
        return [
            {
                "type": "function",
                "function": {
                    "name": "vector_search",
                    "description": "Find sections of the report based on meaning or concepts.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {"type": "string"},
                            "top_n": {"type": "integer", "default": 10}
                        },
                        "required": ["query"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "lucene_search",
                    "description": "Find sections containing exact keywords, dates, or numbers.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {"type": "string"},
                            "page": {"type": "integer", "default": 0},
                            "size": {"type": "integer", "default": 10}
                        },
                        "required": ["query"]
                    }
                }
            }
        ]

class Agent:
    def __init__(self, report: Report, prompt: Prompt):
        self.formatter = MessageFormatter(prompt.parameters)
        self.state = AgentState(Config.LLM_AGENT_MODEL, prompt, self.formatter)
        self.search_tool = SearchTool(report.id)
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY, base_url=Config.OPENAI_API_BASE_URL)
        
    def _call_llm(self):
        model = self.state.model
        # if self.formatter.response_format is not None and len(self.formatter.response_format) > 0:
        #     model = 'gpt-5-mini'
        
        args = {
            'model': model,
            'messages': self.state.messages,
            'tools': self.search_tool.get_definitions()
        }
        
        if 'deepseek' in args['model']:
            args['extra_body'] = {"thinking": {"type": "enabled"}}
        else:
            args['response_format'] = self.formatter.response_format
        
        return self.client.chat.completions.create(**args)
    
    def run(self) -> AgentState:
        logger.info(f"User Prompt: {self.state.prompt.text}")
        
        while self.state.iterations < self.state.max_iterations:
            self.state.iterations += 1
            
            completion = self._call_llm()
            
            self.state.update(completion)
            msg = completion.choices[0].message
            
            logger.info(f"Iteration #{self.state.iterations} | prompt = {self.state.prompt.name}")

            if msg.tool_calls:
                for tool_call in msg.tool_calls:
                    similarities = None
                    result = None
                    try:
                        args = json.loads(tool_call.function.arguments)
                        logger.info(f"Iteration #{self.state.iterations} | calling {tool_call.function.name} with '{args.get('query', '')}'")
                        similarities = self.search_tool.call(tool_call.function.name, args)
                        logger.info(f"Iteration #{self.state.iterations} | Found {len(similarities)} similarities")
                    except Exception as e:
                        logger.error(f"Iteration #{self.state.iterations} | Tool execution failed: {e}")
                        result = f"Error executing tool: {str(e)}. Please try a different search query."
                    
                    if similarities is not None:
                        self.state.set_last_similarities(similarities)
                    
                    self.state.add_message({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": tool_call.function.name,
                        "content": MessageFormatter.get_context_str(similarities) if similarities is not None else result
                    })
                continue # continue while loop
            
            logger.info(f"Iteration #{self.state.iterations} | final answer = '{msg.content}'")
            
            self.state.final_content = msg.content
            break
        
        return self.state

def ask_and_save(batch_id: int, prompt: Prompt, report: Report, task: Task):
    agent = Agent(report, prompt)
    state = agent.run()
    
    state.commit_last_similarities()
    
    has_params = prompt.parameters is not None and len(prompt.parameters) > 0
    if has_params:
        if not state.is_valid_final_content():
            return state.total_cost
        
        parse_and_save_json(
            state.final_content, 
            prompt.parameters, 
            report, 
            task, 
            batch_id, 
            state.total_cost
        )
    else:
        answer_text = state.final_content if state.is_valid_final_content() else None
        answer = Answer(
            batch_id=batch_id,
            report_id=report.id,
            prompt_id=prompt.id,
            answer=answer_text,
            processing_cost=state.total_cost
        )
        answer.save()
    
    return state.total_cost