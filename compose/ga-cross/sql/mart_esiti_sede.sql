-- mart_esiti_sede — Esiti per sede e classificazione (anno × sede × materia).
SELECT
    anno,
    codice_sede,
    nome_sede,
    classificazione_ricorso,
    pervenuti,
    definiti,
    accoglimenti,
    rigetti
FROM clean_input
WHERE classificazione_ricorso IS NOT NULL
ORDER BY anno, nome_sede, pervenuti DESC
