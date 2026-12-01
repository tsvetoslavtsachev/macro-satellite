"""China macro_state интеграция (Фаза 5) — parser + схема + region taxonomy.

Offline; малък fixture. US/EU parser-ите нямат тестове (наследено) — тук покриваме
новия CN път + region→lens конфигурацията, която всички consumer-и ползват.
"""
from __future__ import annotations

from datetime import date

import pyarrow as pa

from macro_satellite.collectors.macro_state import parse_cn, parse_eu
from macro_satellite.config import MACRO_LENSES, MACRO_REGIONS, macro_lenses
from macro_satellite.storage.parquet_writer import _conform
from macro_satellite.storage.schema import get_schema, schema_columns


def test_macro_regions_includes_cn():
    assert "CN" in MACRO_REGIONS
    assert macro_lenses("CN") == ("growth", "inflation", "labor", "credit", "property")
    # US: core 4 + external (ПРОЦЕСМ4, реш. Ц. 01.12.2026 „да влезе в пълна сила“).
    assert MACRO_LENSES["US"] == ("labor", "growth", "inflation", "liquidity", "external")
    # EU: 5 лещи — core 4 (labor/growth/inflation) + credit + external. external
    # влезе в X-пакет (Сесия-7 одит): преди се изпускаше (5→4) → икон-осът biased нагоре.
    assert MACRO_LENSES["EU"] == ("labor", "growth", "inflation", "credit", "external")


# ── EU credit-lens taxonomy (bug fix) ────────────────────────────────────────

def test_parse_eu_credit_taxonomy(fixtures_dir):
    raw = (fixtures_dir / "eu_macro_state_mini.json").read_bytes()
    df = parse_eu(raw)
    assert len(df) == 1
    r = df.iloc[0]
    assert r["region"] == "EA"
    assert r["date"] == date(2026, 5, 30)
    # credit лещата се чете (НЕ се изпуска)
    assert r["credit_score"] == 62.0
    assert r["credit_direction"] == "expanding"
    assert r["credit_breadth_pct"] == 62.0
    # споделените лещи остават
    assert r["labor_score"] == 55.0 and r["inflation_score"] == 30.0
    # liquidity таксономията е премахната
    assert not any("liquidity" in c for c in df.columns)
    assert r["top_anomalies_count"] == 1
    assert r["cross_lens_divergences_count"] == 1


def test_eu_schema_credit_not_liquidity():
    cols = schema_columns("eu_macro_state")
    for lens in ("labor", "growth", "inflation", "credit"):
        assert f"{lens}_score" in cols
    assert not any("liquidity" in c for c in cols)


def test_parse_eu_conforms_to_eu_schema(fixtures_dir):
    raw = (fixtures_dir / "eu_macro_state_mini.json").read_bytes()
    df = parse_eu(raw)
    schema = get_schema("eu_macro_state")
    conformed = _conform(df, schema)
    assert set(df.columns) <= set(schema_columns("eu_macro_state"))
    tbl = pa.Table.from_pandas(conformed, schema=schema, preserve_index=False)
    assert tbl.num_rows == 1
    assert tbl.num_columns == len(schema)


def test_parse_us_still_liquidity():
    """US параметризацията остава непроменена (liquidity, не credit)."""
    from macro_satellite.collectors.macro_state import parse_us
    assert "liquidity_score" in schema_columns("us_macro_state")
    assert "liquidity" in MACRO_LENSES["US"]
    assert "credit" not in MACRO_LENSES["US"]


def test_parse_cn_basic(fixtures_dir):
    raw = (fixtures_dir / "cn_macro_state_mini.json").read_bytes()
    df = parse_cn(raw)
    assert len(df) == 1
    r = df.iloc[0]
    assert r["region"] == "CN"
    assert r["date"] == date(2026, 6, 1)
    assert r["composite_score"] == 30.4
    assert r["regime_key"] == "recessionary"
    # per-lens score/direction/regime
    assert r["credit_score"] == 71.5
    assert r["credit_direction"] == "expanding"
    assert r["property_score"] == 26.6
    assert r["growth_regime"] == "РЕЦЕСИЯ"
    # JSON expansions + counts
    assert r["top_anomalies_count"] == 2
    assert r["cross_lens_divergences_count"] == 1


def test_parse_cn_snapshot_override(fixtures_dir):
    raw = (fixtures_dir / "cn_macro_state_mini.json").read_bytes()
    df = parse_cn(raw, snapshot_date=date(2026, 1, 1))
    assert (df["date"] == date(2026, 1, 1)).all()


def test_parse_cn_conforms_to_schema(fixtures_dir):
    """Parser output трябва да пасва точно на CN_MACRO_STATE_SCHEMA (pyarrow cast)."""
    raw = (fixtures_dir / "cn_macro_state_mini.json").read_bytes()
    df = parse_cn(raw)
    schema = get_schema("cn_macro_state")
    conformed = _conform(df, schema)
    # никаква parser колона не остава извън схемата
    assert set(df.columns) <= set(schema_columns("cn_macro_state"))
    tbl = pa.Table.from_pandas(conformed, schema=schema, preserve_index=False)
    assert tbl.num_rows == 1
    assert tbl.num_columns == len(schema)


def test_cn_schema_has_composite_and_5_lenses():
    cols = schema_columns("cn_macro_state")
    assert "composite_score" in cols
    for lens in ("growth", "inflation", "labor", "credit", "property"):
        assert f"{lens}_score" in cols
        assert f"{lens}_regime" in cols


def test_expand_region_cn_empty_is_safe(isolated_storage):
    """Без CN данни — expand_region('CN') връща 0 rows, без crash (empty view)."""
    from macro_satellite.analytics.macro_anomalies_expander import expand_region
    from macro_satellite.storage.duckdb_conn import get_duck

    res = expand_region("CN", duck=get_duck())
    assert res.region == "CN"
    assert res.anomaly_rows == 0
    assert res.divergence_rows == 0


# ── Новата генерация: jp/bg (мандат ORGANISM-v1 Ф5) ─────────────────────────

def test_newgen_config_declared_separately():
    """jp/bg са НАРОЧНО извън MACRO_REGIONS — старите консуматори не ги четат
    (Ф5 = collect + health; наративът е отделен мандат)."""
    from macro_satellite.config import (
        NEWGEN_MACRO_LENSES, NEWGEN_MACRO_REGIONS, newgen_macro_lenses)
    assert NEWGEN_MACRO_REGIONS == ("JP", "BG")
    assert "JP" not in MACRO_REGIONS and "BG" not in MACRO_REGIONS
    assert newgen_macro_lenses("JP") == (
        "inflation", "growth", "labor", "credit", "external", "property")
    assert newgen_macro_lenses("BG") == (
        "inflation", "labor", "growth", "credit", "external", "property",
        "fiscal")
    assert NEWGEN_MACRO_LENSES.keys() == {"JP", "BG"}


def test_parse_jp_basic(fixtures_dir):
    from macro_satellite.collectors.macro_state import parse_jp
    raw = (fixtures_dir / "jp_macro_state_mini.json").read_bytes()
    df = parse_jp(raw)
    assert len(df) == 1
    r = df.iloc[0]
    assert r["region"] == "JP"
    assert r["engine"] == "robust-z-10y-mad"
    assert r["composite_score"] == 58.7
    assert r["regime_key"] == "mixed"
    assert r["composition"] == "33s6l-9ba47357"
    assert r["n_lenses"] == 6
    assert r["inflation_score"] == 68.4
    assert r["credit_health_z"] == -5.635
    # йена-слоят пътува като json цитат
    import json as _json
    yen = _json.loads(r["yen_layer_json"])
    assert set(yen) >= {"rates", "fx", "funding", "carry", "positioning",
                        "flows"}
    assert _json.loads(r["yen_layer_lines_json"])


def test_parse_bg_basic(fixtures_dir):
    from macro_satellite.collectors.macro_state import parse_bg
    raw = (fixtures_dir / "bg_macro_state_mini.json").read_bytes()
    df = parse_bg(raw)
    assert len(df) == 1
    r = df.iloc[0]
    assert r["region"] == "BG"
    assert r["composite_score"] == 40.6
    assert r["regime_key"] == "deteriorating"
    assert r["n_lenses"] == 7
    assert r["fiscal_score"] == 20.5
    # bg няма йена-колони
    assert not any("yen" in c for c in df.columns)


def test_parse_jp_conforms_to_jp_schema(fixtures_dir):
    from macro_satellite.collectors.macro_state import parse_jp
    raw = (fixtures_dir / "jp_macro_state_mini.json").read_bytes()
    df = parse_jp(raw)
    schema = get_schema("jp_macro_state")
    conformed = _conform(df, schema)
    assert set(df.columns) <= set(schema_columns("jp_macro_state"))
    tbl = pa.Table.from_pandas(conformed, schema=schema, preserve_index=False)
    assert tbl.num_rows == 1
    assert tbl.num_columns == len(schema)


def test_parse_bg_conforms_to_bg_schema(fixtures_dir):
    from macro_satellite.collectors.macro_state import parse_bg
    raw = (fixtures_dir / "bg_macro_state_mini.json").read_bytes()
    df = parse_bg(raw)
    schema = get_schema("bg_macro_state")
    conformed = _conform(df, schema)
    assert set(df.columns) <= set(schema_columns("bg_macro_state"))
    tbl = pa.Table.from_pandas(conformed, schema=schema, preserve_index=False)
    assert tbl.num_rows == 1
    assert tbl.num_columns == len(schema)


def test_newgen_schemas_registered():
    for table in ("jp_macro_state", "bg_macro_state"):
        cols = schema_columns(table)
        assert "composite_score" in cols and "composition" in cols, table
    assert "yen_layer_json" in schema_columns("jp_macro_state")
    assert "yen_layer_json" not in schema_columns("bg_macro_state")
