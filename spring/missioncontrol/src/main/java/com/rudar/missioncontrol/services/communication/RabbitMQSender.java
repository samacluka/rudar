package com.rudar.missioncontrol.services.communication;

import com.rudar.missioncontrol.config.AppProperties;
import com.rudar.missioncontrol.models.entities.Batch;
import com.rudar.missioncontrol.models.entities.Task;
import com.rudar.missioncontrol.utils.JSON;
import com.rudar.missioncontrol.utils.StringUtil;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.amqp.core.Message;
import org.springframework.amqp.core.MessageDeliveryMode;
import org.springframework.amqp.core.MessageProperties;
import org.springframework.amqp.rabbit.core.RabbitTemplate;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;

import static com.rudar.missioncontrol.utils.StringUtil.leftPad;

@Service
public class RabbitMQSender {

    private static final Logger LOG = LoggerFactory.getLogger(RabbitMQSender.class);

    @Autowired
    RabbitTemplate rabbitTemplate;

    @Autowired
    AppProperties appProperties;

    public void processReport(Batch batch, List<Task> tasks) {
        for(Task task : tasks){
            processReport(batch, task);
        }
    }

    public void processReport(Batch batch, Task task) {
        if (batch == null || task == null) {
            LOG.error("NOT SENDING TASK. Missing inputs.");
            return;
        }

        String celeryTaskId = String.format("Batch#%s_Report#%s", StringUtil.leftPad(batch.getId()), StringUtil.leftPad(task.getReportId()));

        Map<String, Object> headers = new HashMap<>();
        headers.put("lang", "py");
        headers.put("task", "process_report");
        headers.put("id", celeryTaskId);

        MessageProperties messageProperties = new MessageProperties();
        messageProperties.setContentType(MessageProperties.CONTENT_TYPE_JSON);
        messageProperties.setContentEncoding("utf-8");
        messageProperties.setDeliveryMode(MessageDeliveryMode.PERSISTENT);
        messageProperties.setPriority(1);
        messageProperties.setHeaders(headers);

        Map<String, Object> kwargs = new HashMap<>();
        kwargs.put("batch_id", batch.getId());
        kwargs.put("task_id", task.getId());

        Map<String, Object> messageBody = new HashMap<>();
        messageBody.put("args", new Object[0]);
        messageBody.put("kwargs", kwargs);

        String messageBodyJson = JSON.stringify(messageBody);
        if(messageBodyJson == null) throw new RuntimeException("Unable to serialize rabbit message");
        Message message = new Message(messageBodyJson.getBytes(), messageProperties);

        rabbitTemplate.convertAndSend(batch.getWorkerName(), message);
    }

    public void rescanDrive() {
        String id = UUID.randomUUID().toString();

        Map<String, Object> headers = new HashMap<>();
        headers.put("lang", "py");
        headers.put("task", "rescan_drive");
        headers.put("id", id);

        MessageProperties messageProperties = new MessageProperties();
        messageProperties.setCorrelationId(id);
        messageProperties.setContentType(MessageProperties.CONTENT_TYPE_JSON);
        messageProperties.setContentEncoding("utf-8");
        messageProperties.setDeliveryMode(MessageDeliveryMode.PERSISTENT);
        messageProperties.setPriority(10);
        messageProperties.setHeaders(headers);

        Map<String, Object> messageBody = new HashMap<>();
        messageBody.put("args", new Object[0]);
        messageBody.put("kwargs", new HashMap<>());

        String messageBodyJson = JSON.stringify(messageBody);
        if(messageBodyJson == null) throw new RuntimeException("Unable to serialize rabbit message");
        Message message = new Message(messageBodyJson.getBytes(), messageProperties);

        rabbitTemplate.convertAndSend("default_task_queue", message);
    }

    public void copyDB(String target) {
        String id = UUID.randomUUID().toString();

        Map<String, Object> headers = new HashMap<>();
        headers.put("lang", "py");
        headers.put("task", "copydb");
        headers.put("id", id);

        MessageProperties messageProperties = new MessageProperties();
        messageProperties.setCorrelationId(id);
        messageProperties.setContentType(MessageProperties.CONTENT_TYPE_JSON);
        messageProperties.setContentEncoding("utf-8");
        messageProperties.setDeliveryMode(MessageDeliveryMode.PERSISTENT);
        messageProperties.setPriority(10);
        messageProperties.setHeaders(headers);

        Map<String, Object> kwargs = new HashMap<>();
        kwargs.put("target", target);

        Map<String, Object> messageBody = new HashMap<>();
        messageBody.put("args", new Object[0]);
        messageBody.put("kwargs", kwargs);

        String messageBodyJson = JSON.stringify(messageBody);
        if(messageBodyJson == null) throw new RuntimeException("Unable to serialize rabbit message");
        Message message = new Message(messageBodyJson.getBytes(), messageProperties);

        rabbitTemplate.convertAndSend("default_task_queue", message);
    }
}
