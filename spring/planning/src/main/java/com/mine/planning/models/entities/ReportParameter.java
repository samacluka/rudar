package com.mine.planning.models.entities;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.Date;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class ReportParameter {

    private Long id;
    private Long reportId;
    private Long parameterId;
    private Long dataTypeId;
    private Long uomId;
    private String variableName;
    private String displayName;
    private String notes;
    private Date dateValue;
    private String stringValue;
    private Double numberValue;
    private Boolean booleanValue;

}
