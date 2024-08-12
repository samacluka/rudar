package com.mine.planning.models.grouped;

import com.mine.planning.models.entities.Constant;
import com.mine.planning.models.entities.DataType;
import com.mine.planning.models.entities.Expression;
import com.mine.planning.models.entities.Parameter;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class MathData {
    private List<MathFunction> functions;
    private List<DataType> dataTypes;
    private List<Constant> constants;
    private List<Parameter> parameters;
    private List<Expression> expressions;
}
