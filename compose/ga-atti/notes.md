# ga-atti — Note tecniche

## Support e grano

Compose mart-only che unisce i quattro dataset atti con schema identico:
`ga_sentenze`, `ga_ordinanze`, `ga_decreti`, `ga_pareri`. `tipo_atto` distingue
la famiglia di provvedimento.

Grano clean: un provvedimento pubblicato per riga, con
`anno × codice_sede × numero_provvedimento × numero_ricorso × data_pubblicazione`.

## Chiave clean

- Chiave naturale: `[tipo_atto, anno, codice_sede, numero_provvedimento, numero_ricorso, data_pubblicazione]`, verificata unica su 1.099.522 righe (0 duplicati).
- `numero_ricorso` e `data_pubblicazione` sono necessari: un numero provvedimento può coprire più ricorsi (riunioni) e in pochi casi di fonte compare con date/tipi diversi.
- `not_null` su `anno`, `codice_sede`, `tipo_atto`.

## Durata

`durata_giorni` = `data_pubblicazione − data_deposito_ricorso`, calcolata solo
per gli atti che definiscono il ricorso (`flg_definisce = 'D'`) e solo con date
coerenti (`data_pubblicazione >= data_deposito_ricorso`); le righe con date
invertite restano NULL. Non è la durata netta (non sconta sospensioni, rinvii,
mutamenti di rito).

## Mart

- `mart_durata_sede`: grano `anno × codice_sede × tipo_atto`, durata mediana/p90/media.
- `mart_durata_anno`: grano `anno × tipo_atto`, trend nazionale.
- `mart_esiti_per_tipo_atto`: grano `anno × tipo_atto × esito_provvedimento`.

## Due nozioni di "definitorio"

- atto: `flg_definisce = 'D'` (usato qui e in `ga-appalti-contenzioso`);
- ricorso × esito: `esito_definitorio` dalla codelist (usato in `ga-cross`/`ga-definizioni`).

Contano cose diverse (un ricorso può essere chiuso da più atti; la fonte esiti
conta per classificazione × esito) e non vanno confrontate 1:1.

## Cautele

- 2026 è parziale: contiene solo gli atti pubblicati fino al run e favorisce i ricorsi decisi in fretta.
- Date di deposito placeholder (01-01) e durate molto lunghe esistono nella fonte: non spostano le mediane, ma vanno lette con cautela.
