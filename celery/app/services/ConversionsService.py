from typing import List
from collections import deque

from app.models import Conversion, Task, UOM
from app.services import EvaluationsService

class ConversionsService:
    
    @staticmethod
    def converter(value: float, from_uom: int, to_uom: int, task: Task) -> float:
        if from_uom is None or not from_uom.id:
            raise ValueError("From-Unit cannot be None to convert")
        elif to_uom is None or not to_uom.id:
            raise ValueError("To-Unit cannot be None to convert")
        elif from_uom.id == to_uom.id:
            return value
        
        conversions = ConversionsService.get_by_conversions_leading_to(to_uom.id, 'CONVERSION')
        conv_path = ConversionsService.find_conversion_path(conversions, from_uom.id, to_uom.id)
        
        if conv_path is None:
            raise ValueError(f"No possible path provided to convert from {from_uom.name} to {to_uom.name}")
        
        return EvaluationsService.evaluate_conversions(value, conv_path, task)

    @staticmethod
    def get_by_conversions_leading_to(id: int, clazz: str) -> List:
        if id is None:
            return []
        
        query = f"""
            WITH RECURSIVE connected_uoms(uom_id) AS (
                SELECT id 
                FROM uoms 
                WHERE id = %s AND NOT(is_deleted)
                
                UNION
                
                SELECT c.from_uom_id
                FROM conversions c
                JOIN connected_uoms ltu ON c.to_uom_id = ltu.uom_id
                JOIN uoms u_from ON u_from.id = c.from_uom_id AND NOT u_from.is_deleted
                WHERE NOT c.is_deleted
            )

            
            """
            
        if clazz.lower() == 'uom':
            query += """
                SELECT *
                FROM uoms
                WHERE NOT is_deleted
                AND id IN (SELECT uom_id FROM connected_uoms);
            """
            
            return UOM.execute_select_query(query, (id,))
        
        elif clazz.lower() == 'conversion':
            query += """
                SELECT c.*
                FROM conversions c
                WHERE NOT(c.is_deleted)
                AND ( c.from_uom_id IN (SELECT uom_id FROM connected_uoms) OR c.to_uom_id IN (SELECT uom_id FROM connected_uoms) );
            """
            
            return Conversion.execute_select_query(query, (id,))
        
        else:
            raise ValueError("clazz can be either `UOM` or `CONVERSION`")

    @staticmethod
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
