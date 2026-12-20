# ga-provvedimenti — Note tecniche

## Fonte

OpenGA (31 sedi: CdS, CGA Sicilia, 27 TAR, 2 TRGA) tramite CKAN
(`{sede}-provvedimenti-pubblicati`). Il source concatena le risorse della
serie 2017-2026; il config runna `years: [2026]`.

## Grano clean

`anno × mese × codice_sede × tipo_provvedimento`: tabella **aggregata** di
fonte, non record-level. Ogni riga porta i conteggi di provvedimenti e ricorsi
(definiscono / non definiscono / totale) pubblicati dalla sede nel mese.

## Chiave clean

- Chiave naturale: `[anno, mese, codice_sede, tipo_provvedimento]`, verificata unica su 29.676 righe (0 duplicati).
- `not_null` su `anno` e `totale_provvedimenti`.

## Mart

- `mart_produttivita_sede`: aggregazione per anno e sede (somma dei tipi di provvedimento).
- `mart_trend`: aggregazione nazionale per anno con quota `definiscono_pct`.

## Cautele

- I contatori sono già aggregati dalla fonte: non contare le righe raw e sommare i campi numerici.
- Il vocabolario `tipo_provvedimento` include anche tipi consultivi (pareri) e voci accessorie (es. gratuito patrocinio, dispositivi): filtrare per tipo se serve solo il contenzioso.
- Il CdS include giurisdizionale e consultive: usare `nome_sede`/`codice_sede` per separare.
