from sqlalchemy import Column, ForeignKey, BigInteger, String, Text
from sqlalchemy.dialects.mysql import INTEGER, BOOLEAN
from sqlalchemy.orm import relationship
from app.models.Base import Base

class Report(Base):
    __tablename__ = 'reports'

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), unique=True, nullable=False)
    report_status_id = Column(BigInteger, ForeignKey('report_statuses.id'), nullable=False)
    notes = Column(Text)
    processing_milliseconds = Column(INTEGER(unsigned=True))
    is_ignored = Column(BOOLEAN, default=False, nullable=False)
    processing_cost = Column(INTEGER(unsigned=True))

    status = relationship("ReportStatus")