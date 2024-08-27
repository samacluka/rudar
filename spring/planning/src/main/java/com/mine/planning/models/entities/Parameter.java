package com.mine.planning.models.entities;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="parameters")
public class Parameter {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name="variable_name", unique=true, length=75)
    private String variableName;

    @Column(name="display_name", length=100)
    private String displayName;

    @Column(name="short_description", length=250)
    private String shortDescription;

    @Basic
    @Column(name="data_type_id", nullable=false, insertable=false, updatable=false)
    private Long dataTypeId;

    @Basic
    @Column(name="uom_id", insertable=false, updatable=false)
    private Long uomId;

    @Basic
    @Column(name="prompt_id", insertable=false, updatable=false)
    private Long promptId;

    @Column(name="order_number", nullable=false)
    private Integer orderNumber;

    @ManyToOne
    @JoinColumn(name="data_type_id")
    private DataType dataType;

    @ManyToOne
    @JoinColumn(name="uom_id")
    private UOM uom;

    @ManyToOne
    @JoinColumn(name="prompt_id")
    private Prompt prompt;

}
