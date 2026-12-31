# ga-pareri — Note tecniche

## Architettura

2 package CKAN (CdS + CGA Sicilia), non le 31 sedi. Prefetch scarica tutte le
risorse CSV di ciascun package: `2017-2024` (bulk) + `2025` + `2026`.

## Sedi diverse dal lato giurisdizionale

- `NOME_SEDE` = `CdS CONSULTIVE - ROMA` (codice 031), non `CdS GIURISDIZIONALE - ROMA`
- Il CGA Sicilia compare con le sezioni consultive siciliane
- Non confondere con `ga_sentenze`: stessa struttura CSV, ma unità = parere

## Copertura storica

La risorsa multi-anno `2017-2024` è un unico CSV bulk (~16k righe CdS).
Il clean fonde tutto in un unico `raw_input.csv`; l'anno analitico è
`ANNO_PUBBLICAZIONE` (colonna `anno`).

## Volumi indicativi (CdS)

| Risorsa | Righe ~ |
|---|---|
| 2017-2024 | 16.494 |
| 2025 | 1.341 |
| 2026 (parziale) | 1.592 |

## Mart

- `mart_esiti_per_sede`: grano `anno × codice_sede × esito_provvedimento`.
- `mart_esiti_per_tipo`: grano `anno × tipo_provvedimento × esito_provvedimento`.
- `mart_esiti_per_sede_tipo`: grano `anno × codice_sede × nome_sede × tipo_provvedimento × esito_provvedimento`, per il drill-down sede × tipo × esito.

## Cautele

- `ESITO_PROVVEDIMENTO` per i pareri usa un vocabolario più ampio del contenzioso
  (es. `LICENZIATO`, `RESPINGE ISTANZA DI SOSPENSIVA`)
- `TIPO_PROVVEDIMENTO` distingue parere definitivo vs sospensivo — mart dedicato
- La serie è storica 2017-2026 anche se il config runna `years: [2026]`
  (stesso pattern di ga-sentenze: il source CKAN concatena tutte le risorse)

## Chiave clean

- Chiave naturale: `[anno, codice_sede, numero_provvedimento, numero_ricorso, data_pubblicazione]`, verificata unica su 23.210 righe (0 duplicati). Lo stesso numero parere può coprire più ricorsi: `numero_ricorso` distingue le righe.
- `not_null` su `numero_provvedimento` e `data_pubblicazione`.
