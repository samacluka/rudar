from collections import deque

from app.models.Conversion import Conversion, Task
from app.utils.expressions_util import ExpressionsUtil

def converter(value: float, from_uom: int, to_uom: int, task: Task) -> float:
    if from_uom is None or not from_uom.id:
        raise ValueError("From-Unit cannot be None to convert")
    elif to_uom is None or not to_uom.id:
        raise ValueError("To-Unit cannot be None to convert")
    elif from_uom.id == to_uom.id:
        return value
    
    conversions = Conversion.get_conversions(from_uom.id)
    conv_path = find_conversion_path(conversions, from_uom.id, to_uom.id)
    
    if conv_path is None:
        raise ValueError(f"No possible path provided to convert from {from_uom.name} to {to_uom.name}")
    
    return ExpressionsUtil.evaluate_conversions(value, conv_path, task)


def find_conversion_path(conversions, from_uom_id, to_uom_id):
    if from_uom_id == to_uom_id:
        return None
    
    # Build adjacency list
    adj = {}
    for conv in conversions:
        if conv.from_uom_id not in adj:
            adj[conv.from_uom_id] = []
        adj[conv.from_uom_id].append(conv)
    
    # Initialize BFS
    visited = set()
    queue = deque()
    queue.append((from_uom_id, []))
    visited.add(from_uom_id)
    
    while queue:
        current_uom, current_path = queue.popleft()
        
        # Check if current_uom has any outgoing conversions
        if current_uom not in adj:
            continue
        
        for conv in adj[current_uom]:
            next_uom = conv.to_uom_id
            if next_uom == to_uom_id:
                return current_path + [conv]
            if next_uom not in visited:
                visited.add(next_uom)
                queue.append((next_uom, current_path + [conv]))
    
    # If no path found
    return None