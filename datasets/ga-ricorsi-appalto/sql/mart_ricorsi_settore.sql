-- mart_ricorsi_settore — Ricorsi appalti per anno e settore.
SELECT
    anno,
    settore,
    COUNT(*) AS n_ricorsi
FROM clean_input
WHERE settore IS NOT NULL
GROUP BY anno, settore
ORDER BY anno, n_ricorsi DESC
