package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.mine.planning.models.grouped.QueryConditions;
import com.mine.planning.models.requests.ReportListRequest;
import com.mine.planning.utils.CryptoUtil;
import com.mine.planning.utils.JSON;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class Filter {

    private Long id;
    private String name;

    @JsonIgnore
    private String requestJson;
    private ReportListRequest request;

    private String hash;
    private Boolean favourite;

    public String getRequestJson() {
        if((this.requestJson == null || this.requestJson.isBlank()) && this.request != null){
            this.requestJson = JSON.stringify(this.request);
        }
        return requestJson;
    }

    public void setRequestJson(String requestJson) {
        this.request = JSON.parse(requestJson, ReportListRequest.class);
        this.requestJson = requestJson;
    }

    public ReportListRequest getRequest(){
        if(this.request == null && this.requestJson != null && !this.requestJson.isBlank()){
            this.request = JSON.parse(this.requestJson, ReportListRequest.class);
        }
        return this.request;
    }

    public void setRequest(ReportListRequest request){
        this.requestJson = JSON.stringify(request);
        this.hash = CryptoUtil.SHA256(this.requestJson);
        this.request = request;
    }

    public String getHash(){
        if(this.hash == null && this.requestJson != null && !this.requestJson.isBlank()){
            this.hash = CryptoUtil.SHA256(this.requestJson);
        } else if(this.hash == null && this.request != null) {
            this.requestJson = JSON.stringify(this.request);
            this.hash = CryptoUtil.SHA256(this.requestJson);
        }
        return this.hash;
    }

    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    public static class AgModel {
        private Object filter;
        private Object filterTo;
        private String filterType;
        private String type;
        private String dateFrom;
        private String dateTo;

        private List<Filter.AgModel> conditions;
        private String operator;
    }

}
