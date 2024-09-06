package com.mine.planning.repositories;

import com.mine.planning.models.entities.Expression;
import com.mine.planning.repositories.base.BaseRepository;

import java.util.List;

public interface ExpressionsRepository extends BaseRepository<Expression> {

    List<Expression> findAllByDeletedAtIsNullOrderByOrderNumberAsc();
}
