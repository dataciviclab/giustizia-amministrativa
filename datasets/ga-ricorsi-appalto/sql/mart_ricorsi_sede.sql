-- mart_ricorsi_sede — Ricorsi appalti per anno e sede.
SELECT
    anno,
    nome_sede,
    COUNT(*) AS n_ricorsi
FROM clean_input
GROUP BY anno, nome_sede
ORDER BY anno, n_ricorsi DESC
