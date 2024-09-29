package com.mine.planning.models.entities;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.mine.planning.models.entities.base.BaseModel;
import com.mine.planning.models.filters.ListQuery;
import com.mine.planning.utils.CryptoUtil;
import com.mine.planning.utils.JSON;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import jakarta.persistence.Transient;
import lombok.*;

@Getter
@Setter
@ToString
@NoArgsConstructor
@AllArgsConstructor
@JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
@JsonInclude(JsonInclude.Include.NON_NULL)
@Entity
@Table(name="filters")
public class Filter extends BaseModel {

    @Column(name="name", length=200)
    private String name;

    @JsonIgnore
    @Getter(AccessLevel.NONE)
    @Setter(AccessLevel.NONE)
    @Column(name="request_json")
    private String requestJson;

    @Getter(AccessLevel.NONE)
    @Setter(AccessLevel.NONE)
    @Transient
    private ListQuery request;

    @Getter(AccessLevel.NONE)
    @Column(name="hash", length=64)
    private String hash;

    @Column(name="favourite", nullable=false)
    private Boolean favourite;

    public String getRequestJson() {
        if((this.requestJson == null || this.requestJson.isBlank()) && this.request != null){
            this.requestJson = JSON.stringify(this.request);
        }
        return requestJson;
    }

    public void setRequestJson(String requestJson) {
        this.request = JSON.parse(requestJson, ListQuery.class);
        this.requestJson = requestJson;
    }

    public ListQuery getRequest(){
        if(this.request == null && this.requestJson != null && !this.requestJson.isBlank()){
            this.request = JSON.parse(this.requestJson, ListQuery.class);
        }
        return this.request;
    }

    public void setRequest(ListQuery request){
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
}
