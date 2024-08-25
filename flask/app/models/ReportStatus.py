from sqlalchemy import Column, BigInteger, String, Text
from app.models.Base import Base
from sqlalchemy.orm import relationship

class ReportStatus(Base):
    __tablename__ = 'report_statuses'
    
    UNPROCESSED = 1
    PROCESSING = 2
    PROCESSED = 3
    FAILED = 4

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(250))
    description = Column(Text)