import logging
logger = logging.getLogger(__name__)

from app.models.base import Base, Column

class ReportParameter(Base):
    __tablename__ = 'report_parameters'

    batch_id = Column('batch_id')
    report_id = Column('report_id')
    parameter_id = Column('parameter_id')
    prompt_id = Column('prompt_id')
    error_notes = Column('error_notes')
    processing_cost = Column('processing_cost')
    date_value = Column('date_value')
    string_value = Column('string_value')
    number_value = Column('number_value')
    boolean_value = Column('boolean_value')

    report = None
    parameter = None
    prompt = None
    data_type = None
    uom = None
    
    def __init__(self, id=None, deleted_at=None, batch_id=None, report_id=None, parameter_id=None, error_notes=None, processing_cost=None, date_value=None, string_value=None, number_value=None, boolean_value=None):
        super().__init__(id, deleted_at)
        self.batch_id = batch_id
        self.report_id = report_id
        self.parameter_id = parameter_id
        self.error_notes = error_notes
        self.processing_cost = processing_cost
        self.date_value = date_value
        self.string_value = string_value
        self.number_value = number_value
        self.boolean_value = boolean_value
        
    @classmethod
    def beforeInsertHook(cls, connection, insert_instances):
        logger.info(f"Deleting old report parameters by report and parameter")
        cursor = connection.cursor()
        seen = set()
        update_query = f"CALL _delete_report_parameters_by_report_and_parameter(%s, %s);"
        for instance in insert_instances:
            values = (instance.report_id, instance.parameter_id)
            if values in seen and not all(values):
                logger.info(f"Skipping deletion hook for: {values}")
                continue
            seen.add(values)
            cursor.execute(update_query, values)
        