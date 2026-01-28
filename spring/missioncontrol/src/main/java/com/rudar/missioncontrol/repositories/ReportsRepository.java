package com.rudar.missioncontrol.repositories;

import com.rudar.missioncontrol.models.entities.Report;
import com.rudar.missioncontrol.repositories.base.BaseRepository;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.util.List;

public interface ReportsRepository extends BaseRepository<Report> {
    Page<Report> findByNotesContaining(String searchTerm, Pageable pageable);

    @Query("SELECT r FROM Report r WHERE r.id >= :minId AND r.id < :maxId")
    List<Report> findByIdRange(@Param("minId") Long minId, @Param("maxId") Long maxId);
}
