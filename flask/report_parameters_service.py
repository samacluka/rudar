import json
import re
from dateutil import parser
from typing import List, Dict, Any

class ReportParametersService:
    
    UOM_VOID = 1
    UOM_DATE = 2
    UOM_BOOLEAN = 3
    
    DATA_TYPE_STRING = 1
    DATA_TYPE_DATE = 2
    DATA_TYPE_NUMBER = 3
    DATA_TYPE_BOOLEAN = 4
    
    @staticmethod
    def generate_json(parameters: List[Dict[str, Any]]) -> str:
        result = {}
        for parameter in parameters:
            variable_name = parameter.get('variable_name')
            short_description = parameter.get('short_description')
            data_type_id = parameter.get('data_type_id')
            uom_id = parameter.get('uom_id')
            uom_name = parameter.get('uom_name')
            uom_abbreviation = parameter.get('uom_abbreviation')
            uom_description = parameter.get('uom_descripton')
            
            if variable_name and data_type_id:
                has_uom = False
                uom = ''
                if uom_id != ReportParametersService.UOM_VOID and uom_id != ReportParametersService.UOM_DATE and uom_id != ReportParametersService.UOM_BOOLEAN:
                    has_uom = uom_name and uom_description
                    uom = f" in the unit of measure: [name: '{uom_name}', abbreviation: '{uom_abbreviation}', description: '{uom_description}']"
                
                has_sd = False
                if short_description:
                    has_sd = True
                    sd = f"described as: '{short_description}'"
                    
                if data_type_id == ReportParametersService.DATA_TYPE_STRING:
                    result[variable_name] = f"<a string {sd if has_sd else ''} {uom if has_uom else ''}>"
                elif data_type_id == ReportParametersService.DATA_TYPE_DATE:
                    result[variable_name] = f"<a date-string in YYYY-MM-DD format {sd if has_sd else ''}>"
                elif data_type_id == ReportParametersService.DATA_TYPE_NUMBER:
                    result[variable_name] = f"<a number {sd if has_sd else ''} {uom if has_uom else ''}>"
                elif data_type_id == ReportParametersService.DATA_TYPE_BOOLEAN:
                    result[variable_name] = f"<a boolean represented as either true or false {sd if has_sd else ''}>"
        
        return json.dumps(result, indent=4)

    @staticmethod
    def process_answer_and_parse_json(answer: str, dict_list: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        # Step 1: Extract JSON from the string
        json_pattern = r'\{(?:[^{}]|\{[^{}]*\})*\}'
        match = re.search(json_pattern, answer)
        if not match:
            return []

        json_string = match.group()

        # Step 2: Convert list of dictionaries to a dictionary with variable_name as key and data_type_name as value
        expected_types = {item["variable_name"]: item["data_type_id"] for item in dict_list}
        parameter_ids = {item["variable_name"]: item["parameter_id"] for item in dict_list}
        

        # Step 3: Call parse_json method from JsonService and return the result
        return ReportParametersService.parse_json(json_string, expected_types, parameter_ids), json_string

    @staticmethod
    def parse_json(json_string: str, expected_types: Dict[str, str], parameter_ids: Dict[str, int]) -> List[Dict[str, Any]]:
        """
        Parses the provided JSON string and checks for the expected variable types.
        Returns a list of dictionaries that match the expected types.
        """
        parsed_json = json.loads(json_string)
        result = []

        for key, value in parsed_json.items():
            expected_type = expected_types.get(key)
            parameter_id = parameter_ids.get(key)
            if expected_type and parameter_id:
                # Attempt to convert the value to the expected type
                try:
                    if expected_type == ReportParametersService.DATA_TYPE_STRING:
                        value = str(value)
                    elif expected_type == ReportParametersService.DATA_TYPE_NUMBER:
                        value = float(value)
                    elif expected_type == ReportParametersService.DATA_TYPE_DATE:
                        date_obj = parser.parse(value)
                        value = date_obj.strftime("%Y-%m-%d")
                    elif expected_type == ReportParametersService.DATA_TYPE_BOOLEAN:
                        value = bool(value)
                    else:
                        continue  # Skip if type is not recognized

                    result.append({"parameter_id": parameter_id, "variable_name": key, "value": value, "data_type_id": expected_type})
                except ValueError:
                    continue  # Skip if conversion fails

        return result
