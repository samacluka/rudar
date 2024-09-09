package com.mine.planning.models.responses;

import lombok.*;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class SystemSettings {
    @ToString.Exclude
    private Boolean isDiskEnabled;
}
