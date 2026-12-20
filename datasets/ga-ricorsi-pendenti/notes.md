# ga-ricorsi-pendenti — Note tecniche

## Fonte

OpenGA CKAN `{sede}-ricorsi-pendenti-per-periodo` per tutte le 33 sedi
(CdS ×2 — giurisdizionale/consultivo —, CGA ×2, TAR, TRGA). Il source
concatena le risorse storiche e annuali; il config runna `years: [2026]`.

## Grano clean

`anno × mese × codice_sede` (da `ANNO_MESE_RIFERIMENTO` YYYYMM): stock
mensile dichiarato di ricorsi pendenti in giudizio a fine mese.

## Chiave clean

- Chiave naturale: `[anno, mese, codice_sede]`, verificata unica su 2.211 righe (0 duplicati).
- `not_null` su `anno`, `mese`, `numero_ricorsi_pendenti`.

## Copertura

La fonte copre 2020-2023 e 2025-2026: il 2024 manca del tutto (gap di
pubblicazione OpenGA), 2020 e 2026 sono parziali. Il mart espone `n_mesi` per
controllare la copertura.

## Mart

- `mart_pendenti_per_sede`: media/min/max annui e `pendenti_dicembre` per sede.
- `mart_pendenti_nazionale`: somma mensile delle sedi e statistiche annuali.

## Cautele

- Stock, non flusso: non equivale a pervenuti − definiti (rientri, consolidamenti e correzioni di stock).
- Le risorse storiche sono statiche; l'aggiornamento mensile riguarda l'anno in corso.
