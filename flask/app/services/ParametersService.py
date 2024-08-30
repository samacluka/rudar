from typing import List
from sqlalchemy.orm import Session, joinedload
from app import get_db_session
from app.models import Parameter

class ParametersService:
    
    @staticmethod
    def get_all_parameters_with_uoms() -> List[Parameter]:
        session: Session = get_db_session()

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
        
        