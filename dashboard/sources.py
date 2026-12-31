"""Fonti dati per la dashboard Giustizia Amministrativa.

MART-first: tutte le pagine normali leggono dai MART pubblicati; la pagina SQL
resta l'unico accesso clean.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st
from lab_connectors.duckdb.queries import (
    load_mart_table as _load_mart_table,
)

ROOT = Path(__file__).parent.parent
PREFIX = "giustizia-amministrativa/"
YEARS = list(range(2017, 2027))
YEAR_DEFAULT = 2026


@st.cache_data(ttl=3600, show_spinner=False)
def load_mart(slug: str, table: str, year: int = YEAR_DEFAULT):
    """Legge un MART GA.

    I dataset GA sono snapshot: l'unica partizione pubblicata è 2026 e gli anni
    analitici vivono nella colonna ``anno``. Le pagine filtrano poi per l'anno
    scelto; il parametro ``year`` resta per compatibilità con i chiamanti.
    """
    return _load_mart_table(
        slug, table, YEAR_DEFAULT, prefix=PREFIX, local_root=None
    )


# -- Esiti / Scheda sede -----------------------------------------------------


@st.cache_data(ttl=3600, show_spinner=False)
def load_esiti_definiti(year: int = YEAR_DEFAULT) -> pd.DataFrame:
    df = load_mart("ga_ricorsi_definiti", "mart_definiti_per_sede", year)
    if df.empty:
        return pd.DataFrame(columns=["esito_provvedimento", "totale"])
    out = (
        df[df["anno"] == year]
        .groupby("esito_provvedimento", as_index=False)["totale"]
        .sum()
    )
    return out.sort_values(
        ["totale", "esito_provvedimento"], ascending=[False, True]
    ).reset_index(drop=True)


@st.cache_data(ttl=3600, show_spinner=False)
def load_esiti_materie_sede(
    sede: str, year: int = YEAR_DEFAULT
) -> pd.DataFrame:
    df = load_mart("ga_cross", "mart_esiti_sede", year)
    if df.empty:
        return pd.DataFrame(
            columns=["classificazione_ricorso", "accoglimenti", "rigetti", "pervenuti"]
        )
    d = df[(df["anno"] == year) & (df["nome_sede"] == sede)]
    out = d.groupby("classificazione_ricorso", as_index=False).agg(
        accoglimenti=("accoglimenti", "sum"),
        rigetti=("rigetti", "sum"),
        pervenuti=("pervenuti", "sum"),
    )
    out = out[out["pervenuti"] >= 10]
    return out.sort_values(
        ["pervenuti", "classificazione_ricorso"], ascending=[False, True]
    ).reset_index(drop=True)


# -- Appalti -----------------------------------------------------------------


@st.cache_data(ttl=3600, show_spinner=False)
def load_appalti_kpi(year: int = YEAR_DEFAULT) -> pd.DataFrame:
    df = load_mart("openga_ricorsi_appalto", "mart_ricorsi_sintesi", year)
    if df.empty:
        return pd.DataFrame(columns=["n_ricorsi", "n_gare", "importo_totale"])
    return df[df["anno"] == year][
        ["n_ricorsi", "n_gare", "importo_totale"]
    ].reset_index(drop=True)


@st.cache_data(ttl=3600, show_spinner=False)
def load_appalti_per_sede(year: int = YEAR_DEFAULT) -> pd.DataFrame:
    df = load_mart("openga_ricorsi_appalto", "mart_ricorsi_sede", year)
    if df.empty:
        return pd.DataFrame(columns=["nome_sede", "n_ricorsi"])
    out = (
        df[df["anno"] == year]
        .sort_values(["n_ricorsi", "nome_sede"], ascending=[False, True])
        .head(15)
    )
    return out[["nome_sede", "n_ricorsi"]].reset_index(drop=True)


@st.cache_data(ttl=3600, show_spinner=False)
def load_appalti_per_classificazione(year: int = YEAR_DEFAULT) -> pd.DataFrame:
    df = load_mart(
        "openga_ricorsi_appalto", "mart_ricorsi_classificazione", year
    )
    if df.empty:
        return pd.DataFrame(columns=["classificazione_ricorso", "n_ricorsi"])
    out = (
        df[df["anno"] == year]
        .sort_values(
            ["n_ricorsi", "classificazione_ricorso"], ascending=[False, True]
        )
        .head(15)
    )
    return out[["classificazione_ricorso", "n_ricorsi"]].reset_index(drop=True)


@st.cache_data(ttl=3600, show_spinner=False)
def load_appalti_top_gare(year: int = YEAR_DEFAULT) -> pd.DataFrame:
    df = load_mart("openga_ricorsi_appalto", "mart_top_gare_cig", year)
    if df.empty:
        return pd.DataFrame(
            columns=[
                "codice_cig",
                "oggetto_gara",
                "importo_complessivo_gara",
                "nome_sede",
                "denominazione_amministrazione_appaltante",
                "provincia",
                "settore",
            ]
        )
    out = df[df["anno"] == year].sort_values("rank")
    return out[
        [
            "codice_cig",
            "oggetto_gara",
            "importo_complessivo_gara",
            "nome_sede",
            "denominazione_amministrazione_appaltante",
            "provincia",
            "settore",
        ]
    ].reset_index(drop=True)


@st.cache_data(ttl=3600, show_spinner=False)
def load_appalti_per_settore(year: int = YEAR_DEFAULT) -> pd.DataFrame:
    df = load_mart("openga_ricorsi_appalto", "mart_ricorsi_settore", year)
    if df.empty:
        return pd.DataFrame(columns=["settore", "n_ricorsi"])
    out = (
        df[df["anno"] == year]
        .sort_values(["n_ricorsi", "settore"], ascending=[False, True])
    )
    return out[["settore", "n_ricorsi"]].reset_index(drop=True)


# -- Mezzi di definizione ----------------------------------------------------


@st.cache_data(ttl=3600, show_spinner=False)
def load_definizioni_mezzi_anno(year: int = YEAR_DEFAULT):
    return load_mart("ga_definizioni", "mart_mezzi_anno", year)


@st.cache_data(ttl=3600, show_spinner=False)
def load_definizioni_sintesi_sede(year: int = YEAR_DEFAULT):
    return load_mart("ga_definizioni", "mart_sintesi_sede", year)


@st.cache_data(ttl=3600, show_spinner=False)
def load_definizioni_outlier(year: int = YEAR_DEFAULT):
    return load_mart("ga_definizioni", "mart_outlier_sedi", year)


@st.cache_data(ttl=3600, show_spinner=False)
def load_tipo_decisione_sede(year: int = YEAR_DEFAULT) -> pd.DataFrame:
    df = load_mart("ga_ricorsi_tipo_decisione", "mart_mezzi_sede", year)
    if df.empty:
        return pd.DataFrame(
            columns=["nome_sede", "sentenza", "decreti", "altri", "totale"]
        )
    out = df[df["anno"] == year].groupby("nome_sede", as_index=False).agg(
        sentenza=("definiti_sentenza_breve", "sum"),
        decreti=("definiti_decreto_decisori", "sum"),
        altri=("definiti_altri", "sum"),
        totale=("totale_definiti", "sum"),
    )
    return (
        out.sort_values(["totale", "nome_sede"], ascending=[False, True])
        .head(15)
        .reset_index(drop=True)
    )


@st.cache_data(ttl=3600, show_spinner=False)
def load_sentenze_brevi_materia(year: int = YEAR_DEFAULT) -> pd.DataFrame:
    df = load_mart("ga_sentenze_brevi", "mart_brevi_per_tipo", year)
    if df.empty:
        return pd.DataFrame(
            columns=["classificazione_ricorso", "brevi", "piene", "totale"]
        )
    d = df[df["anno"] == year].copy()
    breve = d["tipo_sentenza"].str.contains("BREVE", case=False, na=False)
    d["brevi"] = d["totale"].where(breve, 0.0)
    d["piene"] = d["totale"].where(d["tipo_sentenza"].eq("SENTENZA"), 0.0)
    out = d.groupby("classificazione_ricorso", as_index=False).agg(
        brevi=("brevi", "sum"),
        piene=("piene", "sum"),
        totale=("totale", "sum"),
    )
    return (
        out.sort_values(
            ["totale", "classificazione_ricorso"], ascending=[False, True]
        )
        .head(15)
        .reset_index(drop=True)
    )


@st.cache_data(ttl=3600, show_spinner=False)
def load_pareri_esiti(year: int = YEAR_DEFAULT) -> pd.DataFrame:
    df = load_mart("ga_pareri", "mart_esiti_per_sede_tipo", year)
    if df.empty:
        return pd.DataFrame(
            columns=["nome_sede", "tipo_provvedimento", "esito_provvedimento", "n"]
        )
    d = df[df["anno"] == year].rename(columns={"totale": "n"})
    return (
        d.sort_values(
            ["n", "nome_sede", "tipo_provvedimento", "esito_provvedimento"],
            ascending=[False, True, True, True],
        )
        .head(20)[
            ["nome_sede", "tipo_provvedimento", "esito_provvedimento", "n"]
        ]
        .reset_index(drop=True)
    )
