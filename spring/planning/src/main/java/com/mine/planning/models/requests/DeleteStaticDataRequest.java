package com.mine.planning.models.requests;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class DeleteStaticDataRequest {
    private List<Long> currencyIds;
    private List<Long> locationIds;
    private List<Long> uomIds;
}
