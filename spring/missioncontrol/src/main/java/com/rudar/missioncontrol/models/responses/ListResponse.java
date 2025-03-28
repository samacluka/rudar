package com.rudar.missioncontrol.models.responses;

import lombok.*;

import java.util.Collections;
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

    public static <R> ListResponse<R> empty(Class<R> clazz){
        return new ListResponse<R>(Collections.emptyList(), 0);
    }
}
