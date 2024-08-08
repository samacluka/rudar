package com.mine.planning.services.communication;

import com.mine.planning.models.requests.GeneratePromptEmbeddingsRequest;
import com.mine.planning.models.requests.ProcessReportRequest;
import com.mine.planning.models.responses.SuccessResponse;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class FlaskService {

    @Value("${flask.host}")
    private String flaskHost;

    @Value("${flask.port}")
    private String flaskPort;

    @Autowired
    private HttpClientService httpClientService;

    public void processReport(String reportName, Long reportId){
        ProcessReportRequest processReportRequest = new ProcessReportRequest(reportName, reportId);
        String url = String.format("http://%s:%s%s", flaskHost, flaskPort, "/api/processReport");
        httpClientService.post(url, processReportRequest);
    }

    public Boolean generatePromptEmbeddings(List<Long> ids){
        GeneratePromptEmbeddingsRequest generatePromptEmbeddingsRequest = new GeneratePromptEmbeddingsRequest(ids);
        String url = String.format("http://%s:%s%s", flaskHost, flaskPort, "/api/generatePromptEmbeddings");
        return httpClientService.post(url, generatePromptEmbeddingsRequest, SuccessResponse.class).body().getSuccess();
    }

}
