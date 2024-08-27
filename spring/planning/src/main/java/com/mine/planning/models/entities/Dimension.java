package com.mine.planning.models.entities;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Entity
@Table(name="dimension")
public class Dimension {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name="name", length=100)
    private String name;

    @Column(name="pint_name", length=100)
    private String pintName;

    @Column(name="from_pint")
    private Boolean fromPint;

    @OneToMany(mappedBy="dimension")
    private List<UOM> uoms;
}
