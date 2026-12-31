-- mart_top_gare_cig — Top 20 gare per importo per anno.
-- Stessa selezione/ordinamento della pagina Appalti, con tie-break deterministico
-- (importo DESC, codice_cig, nome_sede, oggetto_gara): sui pari importo al
-- cutoff la vecchia query senza tie-break poteva scegliere righe diverse.
WITH ranked AS (
    SELECT
        anno,
        ROW_NUMBER() OVER (
            PARTITION BY anno
            ORDER BY importo_complessivo_gara DESC, codice_cig, nome_sede, oggetto_gara
        ) AS rank,
        codice_cig,
        oggetto_gara,
        importo_complessivo_gara,
        nome_sede,
        denominazione_amministrazione_appaltante,
        provincia,
        settore
    FROM clean_input
    WHERE codice_cig IS NOT NULL
      AND importo_complessivo_gara > 0
      AND importo_complessivo_gara < 1000000000
)
SELECT
    anno,
    rank,
    codice_cig,
    oggetto_gara,
    importo_complessivo_gara,
    nome_sede,
    denominazione_amministrazione_appaltante,
    provincia,
    settore
FROM ranked
WHERE rank <= 20
ORDER BY anno, rank
