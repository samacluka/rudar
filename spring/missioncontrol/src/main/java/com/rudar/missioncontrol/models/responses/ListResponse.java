package com.rudar.missioncontrol.models.responses;

import lombok.*;

import java.util.List;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
public class ListResponse<T> {
    @ToString.Exclude
    private List<T> listData;

    @ToString.Exclude
    private Integer totalRows;
}
