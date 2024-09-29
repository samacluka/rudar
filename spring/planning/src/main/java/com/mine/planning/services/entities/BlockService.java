package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Block;
import com.mine.planning.repositories.BlocksRepository;
import com.mine.planning.services.entities.base.BTRServiceImpl;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class BlockService extends BTRServiceImpl<Block, BlocksRepository>  {

    private static final Logger LOG = LoggerFactory.getLogger(BlockService.class);

    public List<Block> getNonDeletedByReportId(Long reportId){
        return this.repository.findByReportIdAndDeletedAtIsNullOrderByPageNumberAsc(reportId);
    }

}
