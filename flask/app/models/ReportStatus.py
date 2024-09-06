from app.models.base import Base, Column

class ReportStatus(Base):
    __tablename__ = 'report_statuses'
    
    UNPROCESSED = 1
    PROCESSING = 2
    PROCESSED = 3
    FAILED = 4

    name = Column('name')
    description = Column('description')
    
    def __init__(self, id=None, deleted_at=None, name=None, description=None):
        super().__init__(id, deleted_at)
        self.name = name
        self.description = description