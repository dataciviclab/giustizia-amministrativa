"""Contract: source CKAN native OpenGA con `dataset_ids` (niente `type: script`).

Protegge la migrazione da `prefetch.py` a un source `ckan` per dataset:

1. ogni dataset ha un solo source, `ckan`, con gli id attesi (31 sedi, 2 per pareri);
2. gli id sono omogenei per tipo (stesso suffisso) e senza duplicati;
3. nessun residuo di `prefetch` o dell'env `TOOLKIT_ALLOW_SCRIPT_SOURCE`.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
DATASETS_DIR = ROOT / "datasets"

SUFFIX = {
    "ga-decreti": "decreti",
    "ga-ordinanze": "ordinanze",
    "ga-pareri": "pareri",
    "ga-provvedimenti": "provvedimenti-pubblicati",
    "ga-ricorsi-appalto": "ricorsi-pervenuti-in-materia-d-appalto",
    "ga-ricorsi-definiti": "ricorsi-definiti-per-classificazione-ed-esito",
    "ga-ricorsi-pendenti": "ricorsi-pendenti-per-periodo",
    "ga-ricorsi-pervenuti-class": "ricorsi-pervenuti-per-classificazione",
    "ga-ricorsi-tipo-decisione": "ricorsi-definiti-per-tipo-di-decisione",
    "ga-sentenze-brevi": "ricorsi-definiti-con-sentenze-e-sentenze-brevi-per-classificazione",
    "ga-sentenze": "sentenze",
}
PARERI_IDS = ["cds-pareri", "cga-sicilia-pareri"]
DEFAULT_SEDI = 31


def _dataset_dirs() -> list[Path]:
    return sorted(path.parent for path in DATASETS_DIR.glob("*/dataset.yml"))


@pytest.mark.contract
def test_ogni_dataset_e_coperto() -> None:
    """Un dataset nuovo senza mapping nel test è un buco di contratto."""
    found = {path.name for path in _dataset_dirs()}
    assert found == set(SUFFIX)


@pytest.mark.contract
@pytest.mark.parametrize("dataset_dir", _dataset_dirs(), ids=lambda path: path.name)
def test_source_ckan_con_dataset_ids(dataset_dir: Path) -> None:
    config = yaml.safe_load((dataset_dir / "dataset.yml").read_text(encoding="utf-8"))
    sources = config["raw"]["sources"]

    assert len(sources) == 1, "un source `ckan` con dataset_ids, non N source"
    source = sources[0]
    assert source["type"] == "ckan"
    assert source["primary"] is True

    args = source["args"]
    assert args["prefer_datastore"] is False
    assert "download_all" not in args  # implicito in dataset_ids

    ids = args["dataset_ids"]
    expected = PARERI_IDS if dataset_dir.name == "ga-pareri" else None
    if expected is not None:
        assert ids == expected
    else:
        assert len(ids) == DEFAULT_SEDI
    assert len(set(ids)) == len(ids)

    suffix = SUFFIX[dataset_dir.name]
    assert all(ds_id.endswith(f"-{suffix}") for ds_id in ids), suffix


@pytest.mark.contract
def test_nessun_residuo_script_o_prefetch() -> None:
    assert not (ROOT / "prefetch.py").exists()
    for name in ("Makefile", ".github/workflows/pipeline.yml"):
        text = (ROOT / name).read_text(encoding="utf-8")
        assert "TOOLKIT_ALLOW_SCRIPT_SOURCE" not in text, name
        assert "prefetch" not in text, name
