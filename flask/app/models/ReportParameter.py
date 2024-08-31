from app.models.base import Base, Column

class ReportParameter(Base):
    __tablename__ = 'report_parameters'

    report_id = Column('report_id')
    parameter_id = Column('parameter_id')
    data_type_id = Column('data_type_id')
    uom_id = Column('uom_id')
    variable_name = Column('variable_name')
    display_name = Column('display_name')
    notes = Column('notes')
    date_value = Column('date_value')
    string_value = Column('string_value')
    number_value = Column('number_value')
    boolean_value = Column('boolean_value')

    report = None
    parameter = None
    data_type = None
    uom = None
    
    def __init__(self, id=None, deleted_at=None, report_id=None, parameter_id=None, data_type_id=None, uom_id=None, variable_name=None, display_name=None, notes=None, date_value=None, string_value=None, number_value=None, boolean_value=None):
        super().__init__(id, deleted_at)
        self.report_id = report_id
        self.parameter_id = parameter_id
        self.data_type_id = data_type_id
        self.uom_id = uom_id
        self.variable_name = variable_name
        self.display_name = display_name
        self.notes = notes
        self.date_value = date_value
        self.string_value = string_value
        self.number_value = number_value
        self.boolean_value = boolean_value
        