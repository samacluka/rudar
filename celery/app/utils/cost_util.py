from app import Config

rates_by_model = {
    "gpt-5.2": {"input": 1.75, "cached": 0.175, "ouput": 14},
    "gpt-5.1": {"input": 1.25, "cached": 0.125, "ouput": 10},
    "gpt-5": {"input": 1.25, "cached": 0.125, "ouput": 10},
    "gpt-5-mini": {"input": 0.25, "cached": 0.025, "ouput": 2},
    "gpt-5-nano": {"input": 0.05, "cached": 0.0005, "ouput":0.40},
    "gpt-5.2-pro": {"input": 21, "cached": 0, "ouput": 168},
    "gpt-5-pro": {"input": 15, "cached": 0, "ouput": 120},
    "gpt-4.1": {"input": 2, "cached": 0.50, "ouput": 8},
    "gpt-4.1-mini": {"input": 0.40, "cached": 0.10, "ouput": 1.60},
    "gpt-4.1-nano": {"input": 0.10, "cached": 0.025, "ouput": 0.40},
    "gpt-4o": {"input": 2.50, "cached": 1.25, "ouput": 10},
    "gpt-4o-2024-05-13": {"input": 5, "cached": 0, "ouput": 15},
    "gpt-4o-mini": {"input": 0.15, "cached": 0.075, "ouput": 0.60},
    "o1": {"input": 15, "cached": 7.50, "ouput": 60},
    "o1-pro": {"input": 150, "cached": 0, "ouput": 600},
    "o3-pro": {"input": 20, "cached": 0, "ouput": 80},
    "o3": {"input": 2, "cached": 0.50, "ouput": 8},
    "o4-mini": {"input": 1.10, "cached": 0.275, "ouput": 4.40},
    "o3-mini": {"input": 1.10, "cached": 0.55, "ouput": 4.40},
    "o1-mini": {"input": 1.10, "cached": 0.55, "ouput": 4.40},
    
    "deepseek-chat": {"input": 0.028, "cached": 0.28, "ouput": 0.42},
    "deepseek-reasoner": {"input": 0.028, "cached": 0.28, "ouput": 0.42}
}

def get_input_cost(model: str, tokens: int) -> float:
    return _get_cost(model, tokens, "input")

def get_output_cost(model: str, tokens: int) -> float:
    return _get_cost(model, tokens, "output")

def get_cached_cost(model: str, tokens: int) -> float:
    return _get_cost(model, tokens, "cached")

def _get_cost(model: str, tokens: int, type: str = None) -> float:
    if type is None: 
        return 0
    
    rates_by_type = rates_by_model.get(model, {})
    rate = rates_by_type.get(type, 0)
    return (tokens / 1_000_000) * rate