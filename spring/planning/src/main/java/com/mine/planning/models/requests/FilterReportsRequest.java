package com.mine.planning.models.requests;

import com.mine.planning.models.entities.Expression;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.Map;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class FilterReportsRequest {

    private Map<String, Filter> filters;

    public String generateWhereConditions(){
        
    }

}
