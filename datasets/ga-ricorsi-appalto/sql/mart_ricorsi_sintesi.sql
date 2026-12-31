-- mart_ricorsi_sintesi — KPI ricorsi appalti per anno.
SELECT
    anno,
    COUNT(*) AS n_ricorsi,
    COUNT(DISTINCT codice_cig) AS n_gare,
    SUM(
        CASE
            WHEN importo_complessivo_gara > 0
             AND importo_complessivo_gara < 1000000000
            THEN importo_complessivo_gara
            ELSE NULL
        END
    ) AS importo_totale
FROM clean_input
GROUP BY anno
ORDER BY anno
