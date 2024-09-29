package com.mine.planning.repositories;

import com.mine.planning.models.entities.User;
import com.mine.planning.repositories.base.BaseRepository;

import java.util.Optional;

public interface UsersRepository extends BaseRepository<User> {
    Optional<User> findByUserNameAndDeletedAtIsNull(String userName);
}
