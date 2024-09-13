from app.models.base import Base, Column

class Step(Base):
    __tablename__ = 'steps'
    
    REPORT_DISSECTION = 1
    EMBEDDING_GENERATION = 2
    SIMILARITIES_COMPARISON = 3
    ANSWERS_EXTRACTION = 4
    EXPRESSION_EVALUATION = 5

    name = Column('name')
    icon_name = Column('icon_name')
    order_number = Column('order_number')
    
    def __init__(self, id=None, deleted_at=None, name=None, icon_name=None, order_number=None):
        super().__init__(id, deleted_at)
        self.name = name
        self.icon_name = icon_name
        self.order_number = order_number