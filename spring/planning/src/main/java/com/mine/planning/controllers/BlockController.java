package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Block;
import com.mine.planning.services.entities.BlockService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@RestController
@RequestMapping("/api/blocks")
public class BlockController extends BaseController<Block> {

    private final BlockService blockService;

    BlockController(BlockService blockService){
        super(blockService);
        this.blockService = blockService;
    }

    @GetMapping("/byReportId")
    public ResponseEntity<List<Block>> getAllBlocks(@RequestParam Long reportId){
        return ResponseEntity.ok( blockService.getNonDeletedByReportId(reportId) );
    }

}
