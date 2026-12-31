-- mart_esiti_per_sede_tipo — Pareri consultivi per sede, tipo ed esito.
SELECT
    anno,
    codice_sede,
    nome_sede,
    tipo_provvedimento,
    esito_provvedimento,
    COUNT(*) AS totale
FROM clean_input
WHERE esito_provvedimento IS NOT NULL
GROUP BY anno, codice_sede, nome_sede, tipo_provvedimento, esito_provvedimento
ORDER BY anno, nome_sede, tipo_provvedimento, totale DESC
