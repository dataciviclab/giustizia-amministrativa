WITH base AS (
SELECT
    cast_bigint("ANNO_DEPOSITO_RICORSO") AS anno,
    cast_bigint("CODICE_SEDE") AS codice_sede,
    normalize_string("NOME_SEDE") AS nome_sede,
    cast_bigint("CODICE_SEZIONE") AS codice_sezione,
    normalize_string("NOME_SEZIONE") AS nome_sezione,
    cast_bigint("NUMERO_RICORSO") AS numero_ricorso,
    TRY_CAST("DATA_DEPOSITO_RICORSO" AS DATE) AS data_deposito_ricorso,
    normalize_string("CLASSIFICAZIONE_RICORSO") AS classificazione_ricorso,
    normalize_string("CODICE_CIG") AS codice_cig,
    normalize_string("CODICE_ACCORDO_QUADRO") AS codice_accordo_quadro,
    normalize_string("NUMERO_GARA") AS numero_gara,
    normalize_string("OGGETTO_GARA") AS oggetto_gara,
    -- Importi in formato STANDARD (punto decimale, nessuna virgola migliaia):
    -- es. "84976869.76". NON usare normalize_italian_number, che rimuove i punti
    -- e moltiplica il valore per 10^n (con lo sniffing DOUBLE la colonna ha un
    -- solo punto → DOUBLE, e la macro pubblicava importi ×10..×10^10).
    cast_double("IMPORTO_COMPLESSIVO_GARA") AS importo_complessivo_gara,
    cast_bigint("NUMERO_LOTTI_COMPONENTI") AS numero_lotti_componenti,
    normalize_string("OGGETTO_LOTTO") AS oggetto_lotto,
    cast_double("IMPORTO_LOTTO") AS importo_lotto,
    normalize_string("STATO_GARA") AS stato_gara,
    normalize_string("SETTORE") AS settore,
    normalize_string("LUOGO_ISTAT") AS luogo_istat,
    normalize_string("PROVINCIA") AS provincia,
    TRY_CAST("DATA_PUBBLICAZIONE" AS DATE) AS data_pubblicazione,
    TRY_CAST("DATA_SCADENZA_OFFERTA" AS DATE) AS data_scadenza_offerta,
    normalize_string("CF_AMMINISTRAZIONE_APPALTANTE") AS cf_amministrazione_appaltante,
    normalize_string("DENOMINAZIONE_AMMINISTRAZIONE_APPALTANTE") AS denominazione_amministrazione_appaltante
FROM raw_input
-- Scarta righe vuote introdotte da null_padding (righe malformate/footer nei CSV)
WHERE anno IS NOT NULL
)
-- Il grano ricorso × CIG può avere più righe di fonte per lo stesso CIG
-- (attributi di gara/SA varianti o righe ripetute): `occorrenza` è un
-- identificativo tecnico di riga, non un ranking, e preserva tutte le righe.
SELECT *,
    ROW_NUMBER() OVER (
        PARTITION BY anno, codice_sede, numero_ricorso, codice_cig
        ORDER BY codice_sezione, nome_sezione, data_deposito_ricorso, classificazione_ricorso,
                 codice_accordo_quadro, numero_gara, oggetto_gara, importo_complessivo_gara,
                 numero_lotti_componenti, oggetto_lotto, importo_lotto, stato_gara, settore,
                 luogo_istat, provincia, data_pubblicazione, data_scadenza_offerta,
                 cf_amministrazione_appaltante, denominazione_amministrazione_appaltante,
                 nome_sede
    ) AS occorrenza
FROM base
