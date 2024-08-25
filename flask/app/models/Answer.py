from sqlalchemy import Column, ForeignKey, BigInteger, Text
from sqlalchemy.orm import relationship
from app.models.Base import Base

class Answer(Base):
    __tablename__ = 'answers'

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    report_id = Column(BigInteger, ForeignKey('reports.id'), nullable=False)
    prompt_id = Column(BigInteger, ForeignKey('prompts.id'), nullable=False)
    prompt_text = Column(Text, nullable=False)
    answer = Column(Text)

    report = relationship("Report")
    prompt = relationship("Prompt")