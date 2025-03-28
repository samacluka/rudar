package com.rudar.missioncontrol.models.lucene;

public record SearchResult(
    Long reportId,
    String reportName,
    Long blockId,
    String textSnippet
) {}