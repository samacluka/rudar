package com.mine.planning.repositories;

import com.mine.planning.models.entities.Block;
import com.mine.planning.repositories.base.BTRRepository;

import java.util.List;

public interface BlocksRepository extends BTRRepository<Block> {

    List<Block> findByReportIdAndDeletedAtIsNullOrderByPageNumberAsc(Long reportId);

}
