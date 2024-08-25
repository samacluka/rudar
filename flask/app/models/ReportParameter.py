from sqlalchemy import Column, ForeignKey, BigInteger, String, DECIMAL, TIMESTAMP
from sqlalchemy.dialects.mysql import BOOLEAN
from sqlalchemy.orm import relationship
from app.models.Base import Base

class ReportParameter(Base):
    __tablename__ = 'report_parameters'

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    report_id = Column(BigInteger, ForeignKey('reports.id'), nullable=False)
    parameter_id = Column(BigInteger, ForeignKey('parameters.id'), nullable=False)
    data_type_id = Column(BigInteger, ForeignKey('data_types.id'), nullable=False)
    uom_id = Column(BigInteger, ForeignKey('uoms.id'), nullable=False)
    variable_name = Column(String(75))
    display_name = Column(String(100))
    notes = Column(String(300))
    date_value = Column(TIMESTAMP)
    string_value = Column(String(250))
    number_value = Column(DECIMAL(50, 20))
    boolean_value = Column(BOOLEAN)

    report = relationship("Report")
    parameter = relationship("Parameter")
    data_type = relationship("DataType")
    uom = relationship("UOM")

