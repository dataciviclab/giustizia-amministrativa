# ga-appalti-contenzioso — Note tecniche

## Support e grano

Compose mart-only che unisce `openga_ricorsi_appalto` (contesto di gara) con
`ga_sentenze`, `ga_decreti` e `ga_ordinanze` (atti pubblicati sul ricorso),
join su `(codice_sede, numero_ricorso)`.

Grano clean: `anno × codice_sede × numero_ricorso` (un ricorso in materia di
appalti). Lo stesso ricorso può comparire su più righe nel support
`openga_ricorsi_appalto` (più gare/CIG): il clean aggrega al ricorso.

## Chiave clean

- Chiave naturale: `[anno, codice_sede, numero_ricorso]`, verificata unica su 29.029 righe (0 duplicati).
- `not_null` su `anno`, `codice_sede`, `numero_ricorso`.

## Regole di calcolo

- `n_cig`/`n_gare` = valori distinti impugnati dal ricorso.
- `importo_gara` = `MAX(importo_complessivo_gara)`, non somma: il valore è ripetuto su ogni lotto.
- `ha_decisione`, `esito_decisione`, `data_decisione`, `durata_giorni` usano solo gli atti con `flg_definisce = 'D'`; gli atti interlocutori non contano come decisione.
- `settore`/`provincia`/stazione appaltante: `MULTIPLO` se il ricorso impugna gare con attributi diversi, `NON DISPONIBILE` se assenti.

## Mart

- `mart_esiti_settore`: grano `anno × settore`, con copertura decisioni, tassi e durata mediana.
- `mart_esiti_provincia`: grano `provincia`, lettura territoriale.

## Cautele

- La copertura di `settore` e `provincia` cresce nel tempo: i tassi dei primi anni sono su un sottoinsieme di ricorsi e non sono una serie comparabile.
- Gli importi di fonte hanno outlier non validati: usare mediane, non medie.
- 2017 e 2026 non sono anni pieni (primo anno della fonte / anno in corso).
