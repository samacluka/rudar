package com.mine.planning.services.communication;

import com.mine.planning.config.AppProperties;
import com.mine.planning.models.entities.Batch;
import com.mine.planning.models.entities.Report;
import com.mine.planning.models.entities.Task;
import com.mine.planning.utils.JSON;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.amqp.core.Message;
import org.springframework.amqp.core.MessageDeliveryMode;
import org.springframework.amqp.core.MessageProperties;
import org.springframework.amqp.rabbit.core.RabbitTemplate;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.*;

import static com.mine.planning.utils.StringUtil.removeWhiteSpace;
import static com.mine.planning.utils.StringUtil.leftPad;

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

        Map<String, Object> headers = new HashMap<>();
        headers.put("lang", "py");
        headers.put("task", "process_report");
        headers.put("id", task.getCeleryTaskId());
        headers.put("root_id", batch.getCeleryTaskId());
        headers.put("parent_id", batch.getCeleryTaskId());

        MessageProperties messageProperties = new MessageProperties();
        messageProperties.setCorrelationId(task.getCeleryTaskId());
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

        rabbitTemplate.convertAndSend("celery", message);
    }

    public void registerBatch(Batch batch) {
        if (batch == null) {
            LOG.error("NOT SENDING TASK. Missing inputs.");
            return;
        }

        Map<String, Object> headers = new HashMap<>();
        headers.put("lang", "py");
        headers.put("task", "register_batch");
        headers.put("id", batch.getCeleryTaskId());

        MessageProperties messageProperties = new MessageProperties();
        messageProperties.setCorrelationId(batch.getCeleryTaskId());
        messageProperties.setContentType(MessageProperties.CONTENT_TYPE_JSON);
        messageProperties.setContentEncoding("utf-8");
        messageProperties.setDeliveryMode(MessageDeliveryMode.PERSISTENT);
        messageProperties.setPriority(9);
        messageProperties.setHeaders(headers);

        Map<String, Object> kwargs = new HashMap<>();
        kwargs.put("batch_id", batch.getId());

        Map<String, Object> messageBody = new HashMap<>();
        messageBody.put("args", new Object[0]);
        messageBody.put("kwargs", kwargs);

        String messageBodyJson = JSON.stringify(messageBody);
        if(messageBodyJson == null) throw new RuntimeException("Unable to serialize rabbit message");
        Message message = new Message(messageBodyJson.getBytes(), messageProperties);

        rabbitTemplate.convertAndSend("celery", message);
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

        rabbitTemplate.convertAndSend("celery", message);
    }
}
