from app.models.base import Base, Column

class Parameter(Base):
    __tablename__ = 'parameters'

    variable_name = Column('variable_name')
    display_name = Column('display_name')
    short_description = Column('short_description')
    data_type_id = Column('data_type_id')
    prompt_id = Column('prompt_id')
    uom_id = Column('uom_id')
    dimension_id = Column('dimension_id')
    order_number = Column('order_number')

    data_type = None
    prompt = None
    uom = None
    dimension = None
    
    def __init__(self, id=None, deleted_at=None, variable_name=None, display_name=None, short_description=None, data_type_id=None, prompt_id=None, uom_id=None, dimension_id=None, order_number=None):
        super().__init__(id, deleted_at)
        self.variable_name = variable_name
        self.display_name = display_name
        self.short_description = short_description
        self.data_type_id = data_type_id
        self.prompt_id = prompt_id
        self.uom_id = uom_id
        self.dimension_id = dimension_id
        self.order_number = order_number