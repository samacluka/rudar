package com.mine.planning.services.entities;

import com.mine.planning.models.entities.Similarity;
import com.mine.planning.repositories.SimilaritiesRepository;
import com.mine.planning.services.entities.base.BaseServiceImpl;
import jakarta.persistence.EntityManager;
import jakarta.persistence.PersistenceContext;
import jakarta.persistence.TypedQuery;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class SimilaritiesService extends BaseServiceImpl<Similarity, SimilaritiesRepository> {

    private static final Logger LOG = LoggerFactory.getLogger(SimilaritiesService.class);

    @PersistenceContext
    private EntityManager entityManager;

    public List<Similarity> getByReportId(Long reportId) {
        String jpql = """
            SELECT s
            FROM Similarity s
            JOIN FETCH s.block b
            JOIN FETCH s.prompt p
            WHERE s.deletedAt IS NULL
              AND b.deletedAt IS NULL
              AND b.reportId = :reportId
            ORDER BY p.orderNumber, s.relatedness DESC
        """;

        TypedQuery<Similarity> query = entityManager.createQuery(jpql, Similarity.class);
        query.setParameter("reportId", reportId);
        return query.getResultList();
    }


    public void deleteByReportId(long reportId, boolean hard) {
        if(hard) {
            this.repository.deleteByReportId(reportId);
        } else {
            this.repository.softDeleteByReportId(reportId);
        }
    }

}
