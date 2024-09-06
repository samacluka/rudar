from typing import List
from app.models import Parameter, UOM

class ParametersService:
    
    @staticmethod
    def get_all_parameters_with_uoms() -> List[Parameter]:
        parameters: List[Parameter] = Parameter.getAll()
        uom_ids = [parameter.uom_id for parameter in parameters]
        uoms: List[UOM] = UOM.getByIds(uom_ids)
        uom_map = {uom.id: uom for uom in uoms}
        for parameter in parameters:
            parameter.uom = uom_map.get(parameter.uom_id, None)
        return parameters
        