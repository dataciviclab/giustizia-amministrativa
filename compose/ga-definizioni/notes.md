# ga-definizioni — Note tecniche

## Support e grano

Compose mart-only che usa `ga_ricorsi_tipo_decisione` come base e
`ga_ricorsi_definiti` + `ga_sentenze_brevi` come support.

Grano clean: `anno × codice_sede × nome_sede` (sede × anno), **non** materia:
`ga_ricorsi_tipo_decisione` non ha `classificazione_ricorso`.

## Chiave clean

- Chiave naturale: `[anno, codice_sede, nome_sede]`, verificata unica su 330 righe (0 duplicati).
- `not_null` su `anno` e `codice_sede`.

## Regole di calcolo

- `rd_definiti` somma solo gli esiti definitori della codelist `ga_ricorsi_definiti` (stessa regola di `ga_cross`); il volume escluso resta in `rd_esiti_interlocutori`.
- `sentenza_pct`, `decreto_pct`, `altri_pct` sono quote sul `totale_definiti` dello stesso compose.
- `quota_brevi_pct` confronta sentenze brevi e totali da `ga_sentenze_brevi` per sede/anno.

## Mart

- `mart_mezzi_anno`: grano `anno`, trend nazionale del mix di definizione.
- `mart_sintesi_sede`: grano `anno × codice_sede`, mix e contesto esiti.
- `mart_outlier_sedi`: grano `anno × codice_sede`, sedi con `totale_definiti >= 500` e delta% rispetto alla media nazionale.

## Cautele

- Non unire a `ga_cross` per materia: questo compose non ha classificazione.
- I contatori di `ga_ricorsi_tipo_decisione` sono già aggregati dalla fonte: sommare i campi, non contare righe.
