"""Smoke test — pagine, helper e contratto registry della dashboard."""

from __future__ import annotations

import ast
import json
import py_compile
from pathlib import Path

import pytest

pytestmark = pytest.mark.smoke

DASH = Path(__file__).resolve().parent.parent
ROOT = DASH.parent
PAGES_DIR = DASH / "pages"
REGISTRY = ROOT / "registry" / "registry.json"

MODULES = [
    DASH / "app.py",
    DASH / "sources.py",
]

# Helper che le pagine devono poter usare (contract wiring MART-first)
REQUIRED_HELPERS = {
    "load_esiti_definiti",
    "load_esiti_materie_sede",
    "load_appalti_kpi",
    "load_appalti_per_sede",
    "load_appalti_per_classificazione",
    "load_appalti_top_gare",
    "load_appalti_per_settore",
    "load_tipo_decisione_sede",
    "load_sentenze_brevi_materia",
    "load_pareri_esiti",
    "load_definizioni_mezzi_anno",
    "load_definizioni_sintesi_sede",
    "load_definizioni_outlier",
}

# Slug/mart che la dashboard assume pubblicati (GCS + registry)
REQUIRED_REGISTRY = {
    "ga_cross": {"mart_panoramica", "mart_sede_flusso", "mart_esiti"},
    "ga_definizioni": {"mart_mezzi_anno", "mart_sintesi_sede", "mart_outlier_sedi"},
}


@pytest.mark.parametrize("module", MODULES, ids=lambda p: p.stem)
def test_module_compiles(module: Path) -> None:
    py_compile.compile(str(module), doraise=True)


@pytest.mark.parametrize(
    "page",
    sorted(PAGES_DIR.glob("*.py")),
    ids=lambda p: p.stem,
)
def test_page_compiles(page: Path) -> None:
    """Ogni pagina deve compilarsi senza errori di sintassi."""
    py_compile.compile(str(page), doraise=True)


def test_sources_exposes_ga_helpers() -> None:
    tree = ast.parse((DASH / "sources.py").read_text(encoding="utf-8"))
    names = {
        node.name
        for node in ast.walk(tree)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    missing = REQUIRED_HELPERS - names
    assert not missing, f"sources.py manca helper: {sorted(missing)}"


def test_navigation_includes_mezzi_page() -> None:
    text = (DASH / "app.py").read_text(encoding="utf-8")
    assert "06_Mezzi_Definizione.py" in text
    assert "Mezzi di Definizione" in text


def test_mezzi_page_uses_mart_helpers() -> None:
    """Gli helper MART non devono restare codice morto: la pagina li chiama."""
    text = (PAGES_DIR / "06_Mezzi_Definizione.py").read_text(encoding="utf-8")
    for helper in (
        "load_pareri_esiti",
        "load_sentenze_brevi_materia",
        "load_tipo_decisione_sede",
    ):
        assert helper in text, f"06_Mezzi_Definizione non usa {helper}"


@pytest.mark.policy
def test_dashboard_non_legge_clean() -> None:
    """La dashboard legge solo MART: la pagina SQL resta l'unico accesso clean."""
    forbidden = ("query_clean", "load_clean", "render_sql_query", "FROM clean_input")
    files = [DASH / "sources.py", *sorted(PAGES_DIR.glob("*.py"))]
    for path in files:
        if path.name == "05_SQL.py":
            continue
        text = path.read_text(encoding="utf-8")
        for marker in forbidden:
            assert marker not in text, f"{path.name}: usa {marker}"


@pytest.mark.contract
def test_registry_exposes_dashboard_marts() -> None:
    """Slug e mart assunti dalla dashboard devono esistere nel registry."""
    assert REGISTRY.exists(), f"registry mancante: {REGISTRY}"
    reg = json.loads(REGISTRY.read_text(encoding="utf-8"))
    datasets = {d.get("slug") for d in reg.get("datasets", [])}
    marts_by_ds: dict[str, set[str]] = {}
    for m in reg.get("marts", []):
        marts_by_ds.setdefault(m.get("dataset"), set()).add(m.get("table"))

    for slug, tables in REQUIRED_REGISTRY.items():
        assert slug in datasets, f"registry manca dataset {slug}"
        have = marts_by_ds.get(slug, set())
        missing = tables - have
        assert not missing, f"registry manca mart per {slug}: {sorted(missing)}"
