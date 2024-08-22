package com.mine.planning.services.communication;

import com.mine.planning.models.requests.GeneratePromptEmbeddingsRequest;
import com.mine.planning.models.requests.ProcessReportRequest;
import com.mine.planning.models.responses.ProcessReportResponse;
import com.mine.planning.models.responses.SuccessResponse;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.net.http.HttpResponse;
import java.util.List;

@Service
public class FlaskService {

    private static final Logger LOG = LoggerFactory.getLogger(FlaskService.class);

    @Value("${flask.host}")
    private String flaskHost;

    @Value("${flask.port}")
    private String flaskPort;

    @Autowired
    private HttpClientService httpClientService;

    public String processReport(String reportName, Long reportId){
        ProcessReportRequest processReportRequest = new ProcessReportRequest(reportName, reportId);
        String url = buildURL("/api/processReport");
        try {
            LOG.info("Request sent to " + url);
            ProcessReportResponse processReportResponse = httpClientService.post(url, processReportRequest, ProcessReportResponse.class).body();
            return processReportResponse.getErrorMessage();
        } catch(Exception e){
            LOG.error(e.getMessage());
            return e.getMessage();
        }
    }

    public Boolean generatePromptEmbeddings(List<Long> ids){
        if(ids == null || ids.isEmpty()) return Boolean.TRUE;
        GeneratePromptEmbeddingsRequest generatePromptEmbeddingsRequest = new GeneratePromptEmbeddingsRequest(ids);
        String url = buildURL("/api/generatePromptEmbeddings");
        try {
            LOG.info("Request sent to " + url);
            return httpClientService.post(url, generatePromptEmbeddingsRequest, SuccessResponse.class).body().getSuccess();
        } catch(Exception e){
            LOG.error(e.getMessage());
            return Boolean.FALSE;
        }
    }

    private String buildURL(String api){
        return String.format("http://%s:%s%s", flaskHost, flaskPort, api);
    }

}
