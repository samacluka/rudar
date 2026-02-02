import logging
logger = logging.getLogger(__name__)

import json
import copy
from typing import List, Dict, Any

from openai import OpenAI
from openai.types.chat import ChatCompletionMessage

from app import Config
from app.models import Answer, Block, Dimension, Prompt, Report, DataType, Parameter, Similarity, Task
from app.services.ReportParametersService import parse_and_save_json
from app.services.SearchService import SearchService
from app.services.ConversionsService import ConversionsService
from app.utils.cost_util import get_input_cost, get_output_cost
from app.utils.url_util import get_deepseek_url, get_openai_url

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
            
            {self._gen_example()}
        """
        logger.info(f"System Prompt: {sys_prompt}")
        return sys_prompt

    def get_final_attempt_message(self):
        return { "role": "user", "content": "FINAL ATTEMPT: Provide your best final answer now based on all information gathered." }

    def get_chained_answer_messages(self, prompt: Prompt) -> List[Dict[str, Any]]:
        if prompt is None:
            return []

        chained_answers = getattr(prompt, "chained_answers", None)
        if not chained_answers:
            return []

        lines = []
        for chained_answer in chained_answers:
            if chained_answer is None:
                continue

            if isinstance(chained_answer, dict):
                answer_text = chained_answer.get("answer")
                prompt_name = chained_answer.get("prompt_name")
                prompt_text = chained_answer.get("prompt_text")
            else:
                answer_text = getattr(chained_answer, "answer", None)
                chained_prompt = getattr(chained_answer, "prompt", None)
                prompt_name = getattr(chained_prompt, "name", None) if chained_prompt else None
                prompt_text = getattr(chained_prompt, "text", None) if chained_prompt else None

            if answer_text is None or str(answer_text).strip() == "":
                continue

            label = prompt_name or prompt_text or "Related prompt"

            if prompt_text and prompt_text != label:
                lines.append(f"- {label}: {answer_text}\n  Prompt: {prompt_text}")
            else:
                lines.append(f"- {label}: {answer_text}")

        if not lines:
            return []

        return [
            {
                "role": "user",
                "content": "Here are answers to related prompts that may help:\n" + "\n".join(lines)
            }
        ]
    
    def gen_augmentation(self, similarities: List[Similarity]) -> str:
        if similarities is None:
            return None
        
        sections = set()
        for sim in similarities:
            if sim and sim.block and sim.block.text and sim.block.text.strip() != "":
                sections.add(f"{MessageFormatter.SECTION_DELIMITER}{sim.block.text}")
                
        return MessageFormatter.LINE_BREAK.join(sections)

    def gen_tool_message(self, tool_call, similarities: List[Similarity] = None, error_msg: str = "") -> Dict[str, Any]:
        content = error_msg 
        
        if similarities is not None:
            content = self.gen_augmentation(similarities)
            
        return {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "name": tool_call.function.name,
            "content": content
        }
        
    def get_messages_for_structured_response(self, messages: List, prompt: Prompt) -> List[dict]:
        msgs = []
        for msg in messages:
            if isinstance(msg, ChatCompletionMessage) and msg.role == "assistant" and msg.content is not None and len(msg.content) > 0:
                msgs.append({"role": "user", "content": msg.content})
                
        if len(msgs) == 0:
            return None
        
        return [
            {
                "role": "system",
                "content": f"""
                    The user is trying to answer the question: `{prompt.text}`.
                    The following content should contain the answer to this question.
                    Format the answer according to the schema.
                    If the answer is not provided (especially if you see "{MessageFormatter.NOT_FOUND_MSG}" in the content), use null.
                """
            },
            *msgs
        ]
        
    def _get_allowed_units(self, parameter: Parameter):
        if parameter is not None and parameter.uom_id is not None:
            all_uom = ConversionsService.get_by_conversions_leading_to(parameter.uom_id, 'UOM')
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
                
                units = self._get_allowed_units(parameter)

                description = parameter.short_description
                value_schema = {"type": base_type}
                
                if parameter.data_type_id == DataType.DATE:
                    description = f"{description}\nUse the ISO format `YYYY-MM-DD`."
                
                if parameter.data_type_id == DataType.STRING and units:
                    value_schema["enum"] = units

                property_entry = {
                    "description": description,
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

    def _gen_example(self) -> Dict[str, bool]:    
        data_types = set()    
        for param in self.parameters:
            if param.data_type_id:
                data_types.add(param.data_type_id)
        
        question = "What species of lizard was being examined?"
        chunks = []
        expected = MessageFormatter.NOT_FOUND_MSG
        
        chunks.append("Photosynthesis in plants was not studied.")
        
        if DataType.STRING in data_types:
            question = "What was the name of the protein being researched?"
            chunks.append("The protein studied was Cyclin-Dependent Kinase 2.")
            expected = "Cyclin-Dependent Kinase 2"
        
        if DataType.NUMBER in data_types:
            question = "What was the dividion rate of the cells?"
            chunks.append("Cell division rate was 24 per day.")
            expected = "24 per day"
            
        chunks.append("DNA replication mechanisms were not examined.")
        
        if DataType.BOOLEAN in data_types:
            question = "Did the cells contain a mitochondria?"
            chunks.append("Mitochondria were present.")
            expected = "Yes, the cells did contain mitochondria"
        
        if DataType.DATE in data_types:
            question = "When did the research begin?"
            chunks.append("Research began March 15, 2023.")
            expected = "Research began March 15, 2023"
        
        if len(data_types) == 0:
            question = "Where was the research conducted?"
            chunks.append("The study was conducted at the Institute for Cellular Studies.")
            expected = "Institute for Cellular Studies"
            
        chunks.append("The role of ribosomes was discussed but not documented.")
        
        sims = []
        for chunk in chunks:
            b = Block(text=chunk)
            s = Similarity()
            s.block = b
            sims.append(s)
        
        content = self.gen_augmentation(sims)
        
        return f"""
            Here is an example (biology for subject matter):
            
            Given the following question:
            ```
            {question}
            ```
            
            And text sections from tool usage:
            ```
            {content}
            ```
            
            Your answer should be:
            ```
            {expected}
            ```
        """

class AgentState:
    """Manages the conversation history, token costs, and iteration count."""    
    def __init__(self, prompt: Prompt, formatter: MessageFormatter, max_iterations: int = 6):
        self.prompt = prompt
        self.formatter = formatter
        chained_messages = formatter.get_chained_answer_messages(prompt)
        self.messages = [
            {"role": "system", "content": formatter.get_system_prompt(max_iterations)},
            *chained_messages,
            {"role": "user", "content": prompt.text}
        ]
        self.iteration = 0
        self.max_iterations = max_iterations
        self.free_text_cost = 0.0
        self.structured_cost = 0.0
        self.free_text_content = None
        self.structured_content = None
        self.last_similarities = None
        self.has_params = prompt.parameters is not None and len(prompt.parameters) > 0
        self.search_history = set()
    
    def _get_key(self, tool_call):
        args = json.loads(tool_call.function.arguments)
        key = (
            tool_call.function.name,  # tool
            args.get('query', ''),    # query
            args.get('page', 0),      # page
            args.get('size', 0)       # size
        )
        return key
    
    def add_search_to_history(self, tool_call):
        """Record search attempts to prevent redundancy."""
        key = self._get_key(tool_call)
        self.search_history.add(key)
    
    def is_query_redundant(self, tool_call) -> bool:
        """Check if a query was previously searched."""
        key = self._get_key(tool_call)
        return key in self.search_history
        
    def update_post_llm_response(self, completion, is_structured: bool = False):
        self.update_cost(completion.model, completion.usage, is_structured)
        self.add_message(completion.choices[0].message)
        
        content = completion.choices[0].message.content
        if is_structured:
            self.structured_content = content
        else:
            self.free_text_content = content

    def update_post_tool_usage(self, tool_call, similarities: List[Similarity] = None, error_msg: str = ""):
        self.last_similarities = similarities
        tool_msg = self.formatter.gen_tool_message(tool_call, similarities, error_msg)
        self.add_message(tool_msg)
    
    def add_message(self, message: Any):
        self.messages.append(message)

    def add_final_attempt_message(self):
        self.add_message(self.formatter.get_final_attempt_message())

    @property
    def total_cost(self) -> float:
        return self.free_text_cost + self.structured_cost

    def update_cost(self, model: str, usage: Any, is_structured: bool = False):
        cost = get_input_cost(model, usage.prompt_tokens) + get_output_cost(model, usage.completion_tokens)
        if is_structured:
            self.structured_cost += cost
        else:
            self.free_text_cost += cost
    
    def is_valid_free_text(self) -> bool:
        """Checks if the free text result is meaningful."""
        return self.free_text_content and self.free_text_content.strip() != MessageFormatter.NOT_FOUND_MSG

    def is_valid_structured_content(self) -> bool:
        """Checks if the structured result is meaningful and valid."""
        if not self.structured_content or self.structured_content.strip() == MessageFormatter.NOT_FOUND_MSG:
            return False
        
        try:
            data = json.loads(self.structured_content)
            if isinstance(data, dict) and all(value is None for value in data.values()):
                return False
        except (json.JSONDecodeError, TypeError):
            return False
        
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
            similarities = SearchService.vector(args.get("query"), self.report_id, args.get("page", 0), args.get("size", 10))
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
                            "page": {"type": "integer", "default": 0},
                            "size": {"type": "integer", "default": 10}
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
        self.state = AgentState(prompt, self.formatter, 10)
        self.search_tool = SearchTool(report.id)
        self.deepseek = OpenAI(api_key=Config.DEEPSEEK_API_KEY, base_url=get_deepseek_url()) if Config.DEEPSEEK_API_KEY is not None else None
        self.openai = OpenAI(api_key=Config.OPENAI_API_KEY, base_url=get_openai_url()) if Config.OPENAI_API_KEY is not None else None

    def _call_reasoning_llm(self, common_args: dict):
        if self.deepseek is None:
            return None
        
        args = copy.deepcopy(common_args)
        args['model'] = 'deepseek-reasoner'
        args['extra_body'] = {"thinking": {"type": "enabled"}}
        return self.deepseek.chat.completions.create(**args)
    
    def _call_structuring_llm(self):
        if self.openai is None:
            return None

        args = {
            'model': 'gpt-5-mini',
            'messages': self.formatter.get_messages_for_structured_response(self.state.messages, self.state.prompt),
            'response_format': self.formatter.response_format
        }
        
        if args['messages'] is None:
            return None
        
        return self.openai.chat.completions.create(**args)
        
    def _call_llm(self):
        args = { 'tools': self.search_tool.get_definitions() }
        
        is_final_attempt = self.state.iteration == self.state.max_iterations
        
        if is_final_attempt:
            args['tool_choice'] = 'none'
            self.state.add_final_attempt_message()
            
        args['messages'] = self.state.messages
        
        completion = self._call_reasoning_llm(args)
        if completion is not None:
            self.state.update_post_llm_response(completion)
            print(f"DeepSeek: resp={str(completion.choices[0].message.content)}")
        else:
            print("Failed to initiate DeepSeek call.")
            return None
        
        if self.state.has_params and completion.choices[0].message.content:
            completion = self._call_structuring_llm()
            if completion is not None:
                self.state.update_post_llm_response(completion, is_structured=True)
                print(f"OpenAI: format={str(self.formatter.response_format['json_schema']['schema']['properties'])} resp={str(completion.choices[0].message.content)}")
            else:
                print("Failed to initiate OpenAI call.")
                return None
        
        return completion.choices[0].message
    
    def _call_tool(self, tool_call):
        args = json.loads(tool_call.function.arguments)
        query = args.get('query', '')
        
        if self.state.is_query_redundant(tool_call):
            logger.info(f"Skipping redundant query: '{query}'")
            self.state.update_post_tool_usage(tool_call, error_msg="This search appears in previous attempts. Try a different approach or more specific terms.")
            return
        
        similarities = None
        error_msg = None
        
        logger.info(f"Calling {tool_call.function.name} with '{query}'")
        self.state.add_search_to_history(tool_call)
        
        try:
            similarities = self.search_tool.call(tool_call.function.name, args)
            logger.info(f"Found {len(similarities) if similarities else 0} similarities")
        except Exception as e:
            logger.error(f"Tool execution failed: {e}")
            error_msg = f"Error executing tool: {str(e)}. Please try a different search query."
        
        self.state.update_post_tool_usage(tool_call, similarities, error_msg)
    
    def run(self) -> AgentState:
        logger.info(f"Prompt Name: {self.state.prompt.name} | Prompt Text: {self.state.prompt.text}")
        
        while self.state.iteration < self.state.max_iterations:
            self.state.iteration += 1
            
            logger.info(f"*********************")
            logger.info(f"*** Iteration #{self.state.iteration} ***")
            logger.info(f"*********************")
            
            msg = self._call_llm()
            
            if msg is None:
                print("No response from LLM.")
                continue

            if msg.tool_calls:
                for tool_call in msg.tool_calls:
                    self._call_tool(tool_call)
            elif msg.content is not None and len(msg.content.strip()) > 0:
                logger.info(f"Final answer: '{self.state.free_text_content}' | {self.state.structured_content}")
                break
        
        return self.state

def ask_and_save(batch_id: int, prompt: Prompt, report: Report, task: Task):
    agent = Agent(report, prompt)
    state = agent.run()
    
    state.commit_last_similarities()

    answer_text = state.free_text_content if state.is_valid_free_text() else None
    answer = Answer(
        batch_id=batch_id,
        report_id=report.id,
        prompt_id=prompt.id,
        answer=answer_text,
        processing_cost=state.free_text_cost
    )
    answer.save()

    if state.has_params and state.is_valid_structured_content():
        parse_and_save_json(
            state.structured_content, 
            prompt.parameters, 
            report, 
            task, 
            batch_id, 
            state.structured_cost
        )
    
    return state.total_cost