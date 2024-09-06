package com.mine.planning.models.grouped;

import com.mine.planning.models.entities.Constant;
import com.mine.planning.models.entities.DataType;
import com.mine.planning.models.entities.Expression;
import com.mine.planning.models.entities.Parameter;
import lombok.*;

import java.util.List;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
public class MathData {

    @ToString.Exclude
    private List<MathFunction> functions;

    @ToString.Exclude
    private List<DataType> dataTypes;

    @ToString.Exclude
    private List<Constant> constants;

    @ToString.Exclude
    private List<Parameter> parameters;

    @ToString.Exclude
    private List<Expression> expressions;

}
