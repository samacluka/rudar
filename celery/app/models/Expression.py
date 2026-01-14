from app.models.base import Base, Column

class Expression(Base):
    __tablename__ = 'expressions'

    variable_name = Column('variable_name')
    display_name = Column('display_name')
    short_description = Column('short_description')
    expression = Column('expression')
    uom_id = Column('uom_id')
    data_type_id = Column('data_type_id')
    order_number = Column('order_number')
    
    report = None
    evaluation = None
    
    def __init__(self, id=None, deleted_at=None, variable_name=None, display_name=None, short_description=None, expression=None, uom_id=None, data_type_id=None, order_number=None):
        super().__init__(id, deleted_at)
        self.variable_name = variable_name
        self.display_name = display_name
        self.short_description = short_description
        self.expression = expression
        self.uom_id = uom_id
        self.data_type_id = data_type_id
        self.order_number = order_number