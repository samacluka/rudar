package com.mine.planning.repositories;

import com.mine.planning.models.entities.Prompt;
import com.mine.planning.repositories.base.BaseRepository;

import java.util.List;

public interface PromptsRepository extends BaseRepository<Prompt> {

    List<Prompt> findAllByDeletedAtIsNullOrderByOrderNumberAsc();

}
