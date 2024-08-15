package com.mine.planning.controllers;

import com.mine.planning.models.entities.Evaluation;
import com.mine.planning.models.entities.Expression;
import com.mine.planning.models.requests.TestExpressionsRequest;
import com.mine.planning.services.entities.ExpressionsService;
import com.mine.planning.utils.ExpressionsUtil;
import org.springframework.beans.factory.annotation.Autowired;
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
public class ExpressionController {

    @Autowired
    ExpressionsService expressionsService;

    @GetMapping
    public ResponseEntity<List<Expression>> getAllExpressions() {
        List<Expression> expressions = expressionsService.getAll();
        if(expressions != null) {
            return new ResponseEntity<>(expressions, HttpStatus.OK);
        }
        else {
            return new ResponseEntity<>(HttpStatus.INTERNAL_SERVER_ERROR);
        }
    }

    @PostMapping
    public ResponseEntity<List<Expression>> saveExpressions(@RequestBody List<Expression> expressions) {
        if(expressions.isEmpty()) return new ResponseEntity<>(Collections.emptyList(), HttpStatus.BAD_REQUEST);
        List<Expression> newExpressions = expressionsService.save(expressions);
        return new ResponseEntity<>(newExpressions, newExpressions != null && !newExpressions.isEmpty() ? HttpStatus.OK : HttpStatus.INTERNAL_SERVER_ERROR);
    }

    @PostMapping("/test")
    public ResponseEntity<Map<Long, Evaluation>> testExpression(@RequestBody TestExpressionsRequest testExpressionsRequest) {
        if(testExpressionsRequest.getExpressionsMap() == null || testExpressionsRequest.getExpressionsMap().isEmpty()) return new ResponseEntity<>(Collections.emptyMap(), HttpStatus.BAD_REQUEST);
        List<Evaluation> evaluated = ExpressionsUtil.evaluateExpressions(testExpressionsRequest.getAvailableVariables(), testExpressionsRequest.getExpressionsMap());
        if(evaluated.isEmpty()) return new ResponseEntity<>(new HashMap<>(), HttpStatus.OK);
        Map<Long, Evaluation> evaluationsMap = evaluated.stream().collect(Collectors.toMap(Evaluation::getExpressionId, Function.identity(), (newValue, oldValue) -> newValue));
        return new ResponseEntity<>(evaluationsMap, HttpStatus.OK);
    }

    @DeleteMapping
    public ResponseEntity<Void> deleteExpressions(@RequestBody List<Long> ids) {
        expressionsService.deleteByIds(ids, Boolean.FALSE);
        return new ResponseEntity<>(HttpStatus.OK);
    }

}
