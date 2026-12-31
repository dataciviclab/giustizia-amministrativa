-- mart_ricorsi_classificazione — Ricorsi appalti per anno e classificazione.
SELECT
    anno,
    classificazione_ricorso,
    COUNT(*) AS n_ricorsi
FROM clean_input
WHERE classificazione_ricorso IS NOT NULL
GROUP BY anno, classificazione_ricorso
ORDER BY anno, n_ricorsi DESC
