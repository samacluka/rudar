from typing import List
from sqlalchemy.orm import Session, aliased, joinedload
from flask import g
from app.models import Parameter,  UOM

class ParametersService:
    
    @staticmethod
    def get_all_parameters_with_uoms() -> List[Parameter]:
        session: Session = g.db_session
        uom_alias = aliased(UOM)

        try:
            parameters = (
                session.query(Parameter)
                .options(joinedload(Parameter.uom))
                .all()
            )

            return parameters
        
        except Exception as e:
            print(f"Failed to get parameters: {e}")
            return []
        
        