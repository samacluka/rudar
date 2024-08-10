package com.mine.planning.models.entities;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Location {
    private long id;
    private String name;
    private long currencyId;

    // non-persistent fields
    private Currency currency;
}
