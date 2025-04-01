package com.rudar.missioncontrol.services.entities;

import com.rudar.missioncontrol.models.entities.Step;
import com.rudar.missioncontrol.repositories.StepsRepository;
import com.rudar.missioncontrol.services.entities.base.BaseServiceImpl;
import org.springframework.stereotype.Service;

@Service
public class StepsService extends BaseServiceImpl<Step, StepsRepository> {

}
