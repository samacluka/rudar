package com.mine.planning.models.grouped;

import com.mine.planning.models.entities.Currency;
import com.mine.planning.models.entities.Location;
import com.mine.planning.models.entities.UOM;
import lombok.Data;

import java.util.List;

@Data
public class StaticData {
    private List<Location> locations;
    private List<Currency> currencies;
    private List<UOM> uoms;
}
