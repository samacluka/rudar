# Agentic LLM Refactor Plan

## Overview
Transform the current RAG system in `LLMService.py` from a single-shot retrieval-augmented generation approach to an agentic model where the LLM can autonomously decide when and how to search for information using available tools.

## Current System Analysis

### Existing Architecture
- **Single-shot RAG**: One vector search → One LLM call → Answer
- **Fixed workflow**: Pre-defined prompt, single similarity search, immediate LLM query
- **Limited context**: Token budget constrains amount of retrieved information
- **No iteration**: Cannot refine searches based on intermediate results

### Key Components to Refactor
1. `ask_and_save()` method (maintain signature)
2. `ask_structured()` and `ask_unstructure()` functions
3. Message building and token management
4. Search integration with `SearchService.py`

## Design Goals

### Functional Requirements
- Maintain existing `ask_and_save(batch_id, prompt, report, task)` signature
- Enable LLM to perform multiple searches iteratively
- Preserve structured and unstructured output capabilities
- Maintain cost tracking and error handling

### Non-Functional Requirements
- Minimal performance impact for simple questions
- Robust error handling for tool failures
- Comprehensive logging of agent decisions
- Token usage optimization
- Backward compatibility with existing prompts

## Detailed Implementation Plan

### Phase 1: Foundation Infrastructure

#### 1.1 Tool Definition Framework
```python
class SearchTool:
    def __init__(self, search_service, report_id):
        self.search_service = search_service
        self.report_id = report_id
    
    def vector_search(self, query: str, top_n: int = 10) -> List[Similarity]:
        """Perform vector similarity search"""
        
    def lucene_search(self, query: str, page: int = 0, size: int = 10) -> Dict:
        """Perform full-text search"""
```

#### 1.2 Agent State Management
```python
class AgentState:
    def __init__(self, question: str, max_iterations: int = 5):
        self.question = question
        self.iterations = 0
        self.search_history = []
        self.current_context = []
        self.final_answer = None
        self.reasoning_trace = []
```

#### 1.3 OpenAI Function Calling Setup
- Define tool schemas for vector and lucene searches
- Implement tool response parsing
- Create tool execution framework with error handling

### Phase 2: Core Agent Logic

#### 2.1 Agent System Prompts
```python
def get_agent_system_prompt():
    return """
    You are an expert research assistant specializing in Canadian NI 43-101 mining reports.
    
    Your task is to answer questions about mining reports using the available search tools.
    
    Available tools:
    1. vector_search(query, top_n) - Find semantically similar content
    2. lucene_search(query, page, size) - Find exact matches
    
    Workflow:
    1. Analyze the question to determine search strategy
    2. Use appropriate tools to gather relevant information
    3. Evaluate if gathered information is sufficient
    4. If insufficient, refine search strategy and repeat
    5. Provide final answer based on collected information
    
    If the answer cannot be found after thorough searching, respond with "I Do Not Know!"
    """
```

#### 2.2 Iterative Search Loop
```python
def run_agent_loop(client, question: str, report_id: int, max_iterations: int = 5):
    state = AgentState(question, max_iterations)
    
    while state.iterations < max_iterations and not state.final_answer:
        # Build context-aware prompt
        messages = build_agent_messages(state)
        
        # Execute with tools
        response = client.chat.completions.create(
            model=Config.LLM_AGENT_MODEL,
            messages=messages,
            tools=get_tool_schemas(),
            tool_choice="auto"
        )
        
        # Process tool calls and response
        state = process_agent_response(response, state)
    
    return state
```

#### 2.3 Context Management
- Implement smart context accumulation
- Prevent duplicate information
- Manage token budgets dynamically
- Prioritize relevant search results

### Phase 3: Integration with Existing System

#### 3.1 Refactor `ask_and_save()`
```python
def ask_and_save(batch_id: int, prompt: Prompt, report: Report, task: Task):
    # Validate inputs (existing logic)
    if prompt.llm_prompt is None or prompt.similarities is None:
        logger.error('Invalid LLM prompt. Will NOT proceed to LLM.')
        return None
    
    # Determine if agentic approach is needed
    use_agent = should_use_agent(prompt)
    
    if use_agent:
        cost = ask_agentically(client, prompt, report, task, batch_id)
    else:
        # Fall back to existing logic for simple cases
        if prompt.parameters is not None and len(prompt.parameters) > 0:
            cost = ask_structured(client, prompt, report, task, batch_id)
        else:
            cost = ask_unstructure(client, prompt, report, task, batch_id)
    
    return cost
```

#### 3.2 Structured Output Integration
- Adapt agent to handle structured parameter extraction
- Implement tool-augmented structured extraction
- Maintain existing JSON schema generation

### Phase 4: Advanced Features

#### 4.1 Search Strategy Optimization
```python
class SearchStrategy:
    def recommend_initial_search(self, question: str) -> Dict:
        """Recommend best initial search approach"""
        
    def refine_search_query(self, previous_results: List, question: str) -> str:
        """Generate refined search queries based on previous results"""
        
    def evaluate_search_sufficiency(self, context: List, question: str) -> bool:
        """Determine if current context is sufficient for answering"""
```

#### 4.2 Multi-modal Search
- Combine vector and lucene searches intelligently
- Implement search result fusion
- Handle conflicting information

#### 4.3 Learning and Adaptation
- Track search success patterns
- Adapt search strategies based on question types
- Implement caching for repeated searches

### Phase 5: Testing and Validation

#### 5.1 Unit Tests
- Test individual tool functions
- Validate agent state management
- Test search strategy logic

#### 5.2 Integration Tests
- End-to-end agent workflows
- Backward compatibility tests
- Performance benchmarks

## Risk Mitigation

### Technical Risks
- **Increased token usage**: Implement smart fallback to simple RAG
- **Tool execution failures**: Robust error handling and retry logic
- **Response latency**: Async tool execution and caching

### Business Risks
- **Cost management**: Detailed cost tracking and budget controls
- **Accuracy degradation**: A/B testing and gradual rollout
- **User experience**: Maintain existing response formats

## Success Metrics

### Quantitative
- Answer accuracy improvement (target: +15%)
- Complex question handling (target: +80% success rate)
- Token usage efficiency (target: <20% increase)
- Response time (target: <3s for simple questions)

### Qualitative
- User satisfaction with complex answers
- Reduced "I Do Not Know" responses
- Better handling of multi-faceted questions

## Future Enhancements

### Short-term (3 months)
- Multi-report search capabilities
- Question decomposition for complex queries
- Search result confidence scoring

### Long-term (6+ months)
- Integration with external data sources
- Custom tool development framework
- Advanced reasoning chains

## Conclusion

This refactoring will transform the system from a simple RAG to a sophisticated agentic approach capable of handling complex, multi-step information retrieval tasks. The phased implementation ensures minimal disruption while progressively adding capabilities.

The key success factors will be:
1. Careful cost management
2. Robust error handling
3. Comprehensive testing
4. Gradual rollout with monitoring

This approach positions the system to handle increasingly complex queries while maintaining the reliability and efficiency of the current implementation.