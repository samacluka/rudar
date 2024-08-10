package com.mine.planning.models;

import lombok.Data;

import java.util.List;

@Data
public class StaticData {
    private List<Location> locations;
    private List<Currency> currencies;
    private List<UOM> uoms;
}
