from app.models.base import Base, Column

class TaskStatus(Base):
    __tablename__ = 'tast_statuses'
    
    QUEUED = 1
    EXECUTING = 2
    COMPLETED = 3
    TERMINATED = 4
    CRITICAL_FAILURE = 5
    GENERAL_FAILURE = 6

    name = Column('name')
    description = Column('description')
    
    def __init__(self, id=None, deleted_at=None, name=None, description=None):
        super().__init__(id, deleted_at)
        self.name = name
        self.description = description