package com.mine.planning.controllers;

import com.mine.planning.controllers.base.BaseController;
import com.mine.planning.models.entities.Evaluation;
import com.mine.planning.models.entities.Expression;
import com.mine.planning.models.requests.TestExpressionsRequest;
import com.mine.planning.services.entities.EvaluationsService;
import com.mine.planning.services.entities.ExpressionsService;
import com.mine.planning.utils.ExpressionsUtil;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.function.Function;
import java.util.stream.Collectors;

@RestController
@RequestMapping("/api/expressions")
public class ExpressionController extends BaseController<Expression> {

    ExpressionsService expressionsService;
    EvaluationsService evaluationsService;

    ExpressionController(ExpressionsService expressionsService, EvaluationsService evaluationsService){
        super(expressionsService);
        this.expressionsService = expressionsService;
        this.evaluationsService = evaluationsService;
    }

    @PostMapping("/test")
    public ResponseEntity<Map<Long, Evaluation>> testExpression(@RequestBody TestExpressionsRequest testExpressionsRequest) {
        if(testExpressionsRequest.getExpressionsMap() == null || testExpressionsRequest.getExpressionsMap().isEmpty()) return new ResponseEntity<>(Collections.emptyMap(), HttpStatus.BAD_REQUEST);
        List<Evaluation> evaluated = ExpressionsUtil.evaluateExpressions(testExpressionsRequest.getAvailableVariables(), testExpressionsRequest.getExpressionsMap());
        if(evaluated.isEmpty()) return new ResponseEntity<>(new HashMap<>(), HttpStatus.OK);
        Map<Long, Evaluation> evaluationsMap = evaluated.stream().collect(Collectors.toMap(Evaluation::getExpressionId, Function.identity(), (newValue, oldValue) -> newValue));
        return new ResponseEntity<>(evaluationsMap, HttpStatus.OK);
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        if(id == null) return ResponseEntity.badRequest().build();
        evaluationsService.deleteByExpressionIds(Collections.singletonList(id), Boolean.FALSE);
        expressionsService.deleteById(id, Boolean.FALSE);
        return ResponseEntity.noContent().build();
    }

    @DeleteMapping
    public ResponseEntity<Void> delete(@PathVariable List<Long> ids) {
        if(ids == null || ids.isEmpty()) return ResponseEntity.badRequest().build();
        evaluationsService.deleteByExpressionIds(ids, Boolean.FALSE);
        expressionsService.deleteById(ids, Boolean.FALSE);
        return ResponseEntity.noContent().build();
    }

}
