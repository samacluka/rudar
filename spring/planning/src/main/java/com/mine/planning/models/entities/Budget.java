package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonProperty;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Budget {
    private long id;
    private String title;
    private Double total;
    private long locationId;

    @JsonProperty("isTemplate") // serialization bug fix
    private boolean isTemplate;

    // non-persistent fields
    private List<BudgetLine> lines;
    private Location location;

    public boolean isCreate(){
        return this.getId() <= 0L;
    }

    public boolean isUpdate(){
        return this.getId() > 0L;
    }
}
