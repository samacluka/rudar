package com.mine.planning.services.communication;

import com.mine.planning.config.AppProperties;

import com.mine.planning.models.misc.Worker;
import com.mine.planning.utils.JSON;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.util.*;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

@Service
public class RabbitMQQueueService {

    private static final Logger LOG = LoggerFactory.getLogger(RabbitMQQueueService.class);

    @Autowired
    AppProperties appProperties;

    public List<Worker> getAllWorkers() {
        try (HttpClient client = HttpClient.newHttpClient()) {
            HttpRequest request = getRequest("/api/queues");
            HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
            List<HashMap<String, Object>> parsed = JSON.parse(response.body(), List.class);

            if(parsed == null) return Collections.emptyList();

            List<Worker> workers = new ArrayList<>();
            for(HashMap<String, Object> map : parsed){
                Worker worker = mapToWorker(map);
                if(worker != null) workers.add( worker );
            }

            return workers;
        } catch (Exception e) {
            LOG.error(e.getMessage());
        }

        return Collections.emptyList();
    }

    private Worker mapToWorker(Map<String, Object> map){
        String name = (String) map.get("name");
        if(name == null || !name.startsWith("celery_")) return null;

        String[] parts = getNameParts(name);
        String presentationName = parts[0].replace("celery_", "").replace("_", " ");
        String queryString = parts[1];

        Map<Integer, Boolean> allowedSteps = getAllowedSteps(queryString);

        String node = (String) map.get("node");
        if(node != null) node = node.replace("rabbit@", "");

        Integer numConsumers = (Integer) map.get("consumers");

        Worker worker = new Worker();
        worker.setName(name);
        worker.setPresentationName(presentationName);
        worker.setNode(node);
        worker.setActive(numConsumers != null && numConsumers > 0);
        worker.setAllowedSteps(allowedSteps);

        return worker;
    }

    private static String[] getNameParts(String name) {
        String partsDelimiterRegex = ":";
        String[] parts = name.split(partsDelimiterRegex);
        if (parts.length == 2) return parts;
        else if (parts.length > 2) return new String[]{ parts[0], parts[1] };
        else if (parts.length == 1) return new String[]{ parts[0], "" };
        else return new String[]{ "", "" };
    }

    private static Map<Integer, Boolean> getAllowedSteps(String queryString) {
        Map<Integer, Boolean> allowedSteps = new HashMap<>();

        Pattern pattern = Pattern.compile("(\\d)([T|F])");
        String[] steps = queryString.split("\\.");
        if(steps.length >= 5){
            for (String step : steps) {
                Matcher matcher = pattern.matcher(step);
                if (matcher.find()) {
                    Integer stepNum = Integer.parseInt(matcher.group(1));
                    Boolean allowed = "t".equalsIgnoreCase(matcher.group(2));
                    allowedSteps.put(stepNum, allowed);
                }
            }
        }

        return allowedSteps;
    }

    private HttpRequest getRequest(String path) {
        String host = appProperties.getRabbitMQHost();
        Integer port = appProperties.getRabbitMQManagementPort();
        String protocol = port == 443 ? "https" : "http";
        String portStr = port != 80 && port != 443 ? ":" + port : "";
        String connStr = host + portStr;
        String apiUrl = String.format("%s://%s%s", protocol, connStr, path);
        String authHeader = "Basic " + Base64.getEncoder().encodeToString((appProperties.getRabbitMQUser() + ":" + appProperties.getRabbitMQPassword()).getBytes());

        return HttpRequest.newBuilder()
                .uri(URI.create(apiUrl))
                .header("Authorization", authHeader)
                .GET()
                .build();
    }
}

