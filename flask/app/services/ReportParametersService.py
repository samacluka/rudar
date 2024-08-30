import datetime
import json
from typing import List
from sqlalchemy.orm import Session
from app import get_db_session
from app.models import Parameter, ReportParameter, DataType, Report
from app.models.ReportParameter import ReportParameter
from app.utils.units_util import converter
    
def insert_report_parameters(report_parameters: List[ReportParameter]) -> List[ReportParameter]:
    session: Session = get_db_session()

    try:
        session.add_all(report_parameters)
        session.flush()
        session.commit()
        
        print(f"{len(report_parameters)} record(s) inserted successfully into report_parameters table")

    except Exception as e:
        session.rollback()
        print(f"Error while inserting blocks: {e}")
    
    return report_parameters

def parse_json_to_report_parameters(json_str: str, parameters: List[Parameter], report: Report) -> List[ReportParameter]:
    report_parameters = []
    
    parsed_json = json.loads(json_str)
    for parameter in parameters:
        notes = None
        report_param = ReportParameter()
        try:
            report_param.report_id = report.id
            report_param.parameter_id = parameter.id
            report_param.data_type_id = parameter.data_type_id
            report_param.uom_id = parameter.uom_id
            report_param.variable_name = parameter.variable_name
            report_param.display_name = parameter.display_name
        except Exception as e:
            print(f"Exception on report parameter initialization [parameter id: {parameter.id}]: {e}")
            continue
        
        try:
            if parameter.data_type_id == DataType.STRING:
                report_param.string_value = parsed_json[parameter.variable_name]
                
            elif parameter.data_type_id == DataType.DATE:
                if parsed_json[parameter.variable_name]:
                    report_param.date_value = datetime.strptime(parsed_json[parameter.variable_name], "%Y-%m-%d")
                    
            elif parameter.data_type_id == DataType.BOOLEAN:
                report_param.boolean_value = parsed_json[parameter.variable_name]
                
            elif parameter.data_type_id == DataType.NUMBER:
                if parsed_json[f"{parameter.variable_name}_units"] == "null":
                    report_param.number_value = parsed_json[parameter.variable_name]
                    notes = "The AI could not find the correct units"
                else:
                    try:
                        report_param.number_value = converter(
                            value       = parsed_json[parameter.variable_name], 
                            from_unit   = parsed_json[f"{parameter.variable_name}_units"], 
                            to_unit     = parameter.uom.get_unit()
                        )
                    except Exception as e:
                        print(f"Failed to convert units [parameter id: {parameter.id}]: {e}")
                        report_param.number_value = parsed_json[parameter.variable_name] if parsed_json[parameter.variable_name] != 0 else None
                        notes = str(e)
                    
        except Exception as e:
            print(f"Failed to populate report parameter values [parameter id: {parameter.id}]: {e}")
            notes = str(e)
            
        report_param.notes = notes
        report_parameters.append(report_param)
    
    return report_parameters
    

def parse_and_save_json(json_str: str, parameters: List[Parameter], report: Report) -> List[ReportParameter]:
    print(f"Parsing JSON: {json_str}")
    report_parameters: List[ReportParameter] = parse_json_to_report_parameters(json_str, parameters, report)
    report_parameters = insert_report_parameters(report_parameters)
    return report_parameters