from sqlalchemy import Column, ForeignKey, BigInteger, String, Text, DECIMAL
from sqlalchemy.orm import relationship
from app.models.Base import Base
from app.utils.crypto_util import sha256

class Similarity(Base):
    __tablename__ = 'similarities'

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    report_id = Column(BigInteger, ForeignKey('reports.id'), nullable=False)
    block_id = Column(BigInteger, ForeignKey('blocks.id'), nullable=False)
    prompt_id = Column(BigInteger, ForeignKey('prompts.id'), nullable=False)
    prompt_text = Column(Text, nullable=False)
    hash = Column(String(64), nullable=False)
    relatedness = Column(DECIMAL(50, 20))

    report = relationship("Report")
    block = relationship("Block")
    prompt = relationship("Prompt")