package com.mine.planning.services.communication;

import com.mine.planning.config.AppProperties;
import com.mine.planning.models.requests.GeneratePromptEmbeddingsRequest;
import com.mine.planning.models.requests.ProcessReportRequest;
import com.mine.planning.models.responses.ProcessReportResponse;
import com.mine.planning.models.responses.SuccessResponse;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class FlaskService {

    private static final Logger LOG = LoggerFactory.getLogger(FlaskService.class);

    @Autowired
    private AppProperties appProperties;

    @Autowired
    private HttpClientService httpClientService;

    public ProcessReportResponse processReport(Long reportId){
        ProcessReportRequest processReportRequest = new ProcessReportRequest(reportId);
        String url = buildURL("/api/reports/process");
        try {
            LOG.info("Request sent to " + url);
            return httpClientService.post(url, processReportRequest, ProcessReportResponse.class).body();
        } catch(Exception e){
            LOG.error(e.getMessage());
            return new ProcessReportResponse(Boolean.FALSE, e.getMessage(), null);
        }
    }

    public Boolean generatePromptEmbeddings(List<Long> ids){
        if(ids == null || ids.isEmpty()) return Boolean.TRUE;
        GeneratePromptEmbeddingsRequest generatePromptEmbeddingsRequest = new GeneratePromptEmbeddingsRequest(ids);
        String url = buildURL("/api/prompts/embeddings/generate");
        try {
            LOG.info("Request sent to " + url);
            return httpClientService.post(url, generatePromptEmbeddingsRequest, SuccessResponse.class).body().getSuccess();
        } catch(Exception e){
            LOG.error(e.getMessage());
            return Boolean.FALSE;
        }
    }

    private String buildURL(String api){
        return String.format("http://%s:%s%s", appProperties.getFlaskHost(), appProperties.getFlaskPort(), api);
    }

}
