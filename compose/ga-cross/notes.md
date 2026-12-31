# ga-cross — Note tecniche

## Support e grano

Compose mart-only che incrocia `ga_ricorsi_pervenuti_class`, `ga_ricorsi_definiti`
e `ga_sentenze_brevi` (support `file` per la codelist sedi).

Grano clean: `anno × codice_sede × classificazione_ricorso`.

## Chiave clean

- Chiave naturale: `[anno, codice_sede, classificazione_ricorso]`, verificata unica su 94.329 righe (0 duplicati).
- `not_null` su `anno` e `codice_sede`.

## FULL JOIN e definitori

- `definiti` e `sentenze` sono joinati a FULL con i pervenuti: le righe con classificazione non appaiata restano nel clean con `pervenuti = 0` e `tasso_definizione = NULL`.
- `definiti` somma solo gli esiti definitori della codelist `ga_ricorsi_definiti`; gli interlocutori restano in `esiti_interlocutori`.
- `tasso_definizione` può superare il 100%: pervenuti è flusso per anno di deposito, definiti per anno di chiusura.
- `tipo_sede` separa giurisdizionale e consultivo (sedi 31 e 33 = CdS/CGA CONSULTIVE).
- La tassonomia `classificazione_ricorso` cambia dal 2022: il match per materia si riduce in quell'anno.

## Mart

- `mart_panoramica`: grano `anno` (totali nazionali).
- `mart_sede_flusso`: grano `anno × codice_sede`.
- `mart_esiti`: grano `anno × classificazione_ricorso`.
- `mart_esiti_sede`: grano `anno × codice_sede × classificazione_ricorso` (per la Scheda Sede).
- `mart_sede_stock`: grano `anno × codice_sede`, flusso × pendente medio dichiarato.
- `mart_panoramica_tipo_sede`: grano `anno × tipo_sede`.

## Cautele

- Per il livello nazionale usare `ga_definizioni.totale_definiti`; `ga_cross.definiti` serve per la distribuzione per materia.
- `pendenti_n_mesi` va letto prima di confronti inter-anno: 2017-2019 e 2024 assenti, 2020 e 2026 parziali.
