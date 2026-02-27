import logging
logger = logging.getLogger(__name__)

import json
from datetime import datetime
from typing import List
from app.models import Parameter, ReportParameter, DataType, Report, Task, UOM
from app.models.ReportParameter import ReportParameter
from app.services.ConversionsService import ConversionsService
from app.utils.db_util import get_db_connection

def get_by_report_id(report_id):
    logger.info(f"Getting parameters with number types for report {report_id}")
    
    with get_db_connection() as connection:
        if connection is None:
            logger.error("Couldn't establish database connection")
            return []
        
        try:
            sql = """
                SELECT
                    rp.*,
                    p.variable_name AS parameter_variable_name,
                    p.display_name AS parameter_display_name,
                    p.short_description AS parameter_short_description,
                    p.data_type_id AS parameter_data_type_id,
                    p.uom_id AS parameter_uom_id,
                    p.prompt_id AS parameter_prompt_id,
                    p.order_number AS parameter_order_number
                FROM report_parameters rp
                LEFT JOIN parameters p ON rp.parameter_id = p.id
                WHERE rp.is_deleted = 0 AND rp.report_id = %s
            """

            cursor = connection.cursor(dictionary=True)
            cursor.execute(sql, (report_id, ))
            results = cursor.fetchall()

            report_parameters = []
            for row in results:
                parameter = Parameter()
                parameter.id = row['parameter_id']
                parameter.variable_name = row['parameter_variable_name']
                parameter.display_name = row['parameter_display_name']
                parameter.short_description = row['parameter_short_description']
                parameter.data_type_id = row['parameter_data_type_id']
                parameter.uom_id = row['parameter_uom_id']
                parameter.prompt_id = row['parameter_prompt_id']
                parameter.order_number = row['parameter_order_number']
                
                report_parameter = ReportParameter()
                report_parameter.id = row['id']
                report_parameter.report_id = row['report_id']
                report_parameter.parameter_id = row['parameter_id']
                report_parameter.error_notes = row['error_notes']
                report_parameter.date_value = row['date_value']
                report_parameter.string_value = row['string_value']
                report_parameter.number_value = row['number_value']
                report_parameter.boolean_value = row['boolean_value']
                
                report_parameter.parameter = parameter
                
                report_parameters.append(report_parameter)

            return report_parameters
        except Exception as e:
            logger.error(f"Error fetching report parameters: {e}")
            return []
        finally:
            cursor.close()

def parse_json_to_report_parameters(json_str: str, parameters: List[Parameter], report: Report, task: Task, batch_id: int, processing_cost: float) -> List[ReportParameter]:
    report_parameters = []
    
    parsed_json = json.loads(json_str)
    for parameter in parameters:
        error_notes = None
        report_param = ReportParameter()
        try:
            report_param.batch_id = batch_id
            report_param.report_id = report.id
            report_param.parameter_id = parameter.id
            report_param.data_type_id = parameter.data_type_id
            report_param.prompt_id = parameter.prompt_id
            report_param.processing_cost = processing_cost
        except Exception as e:
            logger.error(f"Exception on report parameter initialization [parameter id: {parameter.id}]: {e}")
            task.save_error_note(f"Exception on report parameter initialization [parameter id: {parameter.id}]: {e}")
            continue
        
        try:
            if parameter.data_type_id == DataType.STRING:
                if parsed_json[parameter.variable_name] != "null":
                    report_param.string_value = parsed_json[parameter.variable_name]
                
            elif parameter.data_type_id == DataType.DATE:
                if parsed_json[parameter.variable_name]:
                    report_param.date_value = datetime.strptime(parsed_json[parameter.variable_name], "%Y-%m-%d")
                    
            elif parameter.data_type_id == DataType.BOOLEAN:
                report_param.boolean_value = parsed_json[parameter.variable_name]
                
            elif parameter.data_type_id == DataType.NUMBER:
                report_param.number_value = parsed_json[parameter.variable_name]
                if parameter.uom is not None:
                    if parsed_json[f"{parameter.variable_name}_units"] == "null" or parsed_json[f"{parameter.variable_name}_units"] is None:
                        error_notes = "The AI could not find the correct units"
                    else:
                        try:
                            report_param.number_value = ConversionsService.converter(
                                value       = parsed_json[parameter.variable_name], 
                                from_uom    = UOM.get_by_name(parsed_json[f"{parameter.variable_name}_units"]), 
                                to_uom      = parameter.uom,
                                task        = task
                            )
                        except Exception as e:
                            logger.error(f"Failed to convert units [parameter id: {parameter.id}]: {e}")
                            error_notes = str(e)
                    
        except Exception as e:
            error_notes = f"Failed to populate report parameter value [parameter id: {parameter.id}]: {e}"
            logger.error(error_notes)
        
        if error_notes is not None:
            task.save_error_note(error_notes, f"ERROR:{parameter.variable_name}")
            report_param.error_notes = error_notes
            
        report_parameters.append(report_param)
    
    return report_parameters
    

def parse_and_save_json(json_str: str, parameters: List[Parameter], report: Report, task: Task, batch_id: int, total_processing_cost: float) -> List[ReportParameter]:
    if json_str is None:
        return
    
    logger.info(f"Parsing JSON: {json_str}")
    processing_cost_per_parameter = total_processing_cost / len(parameters)
    report_parameters: List[ReportParameter] = parse_json_to_report_parameters(json_str, parameters, report, task, batch_id, processing_cost_per_parameter)
    report_parameters = ReportParameter.saveAll(report_parameters)
    return report_parameters