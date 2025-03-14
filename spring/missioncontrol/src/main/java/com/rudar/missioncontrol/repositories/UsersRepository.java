package com.rudar.missioncontrol.repositories;

import com.rudar.missioncontrol.models.entities.User;
import com.rudar.missioncontrol.repositories.base.BaseRepository;

import java.util.Optional;

public interface UsersRepository extends BaseRepository<User> {
    Optional<User> findByUserNameAndIsDeletedFalse(String userName);
}
