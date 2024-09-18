package com.mine.planning.models.responses;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;
import lombok.ToString;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class SystemSettings {
    @ToString.Exclude
    private Boolean isDiskEnabled;
}
