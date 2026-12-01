"""US external леща (ПРОЦЕСМ4, реш. Ц. 01.12.2026 „да влезе в пълна сила“).

Таблото на САЩ оценява `external` от 26.11.2026; сателитът я изхвърляше (литерал от
четири лещи в парсера). Тук: таксономия, парсер, схема, тегло, композит с пет лещи,
поведение при липсваща леща (всички дни преди 26.11.2026) и мостът за преизчисление.
Offline, без файлове.
"""
from __future__ import annotations

import json
from datetime import date
from types import SimpleNamespace

import duckdb
import pandas as pd
import pyarrow as pa
import pytest

from macro_satellite.analytics.gap_engine import (
    economy_axis,
    economy_axis_from_scores,
    load_gap_weights,
)
from macro_satellite.analytics.weekly_window import iso_week_for
from macro_satellite.collectors.macro_state import parse_us
from macro_satellite.config import MACRO_LENSES
from macro_satellite.storage.parquet_writer import _conform
from macro_satellite.storage.schema import get_schema, schema_columns

# Оценките от macro_state.json на таблото към 2026-11-28 (същите като в сателита).
SCORES_2026_11_28 = {"labor": 44.2, "growth": 49.7, "inflation": 38.5,
                     "liquidity": 33.4, "external": 16.9}


def _us_json() -> bytes:
    lenses = {ln: {"score": sc, "direction": "contracting", "breadth_pct": 33.3,
                   "anomalies_count": 1, "new_extreme_count": 0}
              for ln, sc in SCORES_2026_11_28.items()}
    d = {"region": "US", "as_of_date": "2026-11-28",
         "generated_at": "2026-11-28T06:00:00Z",
         "executive_summary": {"regime_key": "x"}, "lenses": lenses,
         "top_anomalies": [], "cross_lens_divergences": []}
    return json.dumps(d).encode("utf-8")


def test_us_lenses_include_external():
    assert MACRO_LENSES["US"] == ("labor", "growth", "inflation", "liquidity", "external")


def test_parse_us_reads_external_and_conforms():
    df = parse_us(_us_json())
    r = df.iloc[0]
    assert r["external_score"] == 16.9
    assert r["external_direction"] == "contracting"
    assert r["liquidity_score"] == 33.4
    assert "external_score" in schema_columns("us_macro_state")
    schema = get_schema("us_macro_state")
    tbl = pa.Table.from_pandas(_conform(df, schema), schema=schema, preserve_index=False)
    assert tbl.num_rows == 1 and tbl.num_columns == len(schema)


def test_gap_weights_us_external_full_weight():
    w = load_gap_weights("US")
    ext = w.economy.lenses["external"]
    assert ext.weight == 1.0 and ext.orient == 1


def test_economy_axis_five_lenses_and_missing_external():
    w = load_gap_weights("US")
    five = economy_axis_from_scores(dict(SCORES_2026_11_28), w)
    assert set(five.components) == set(SCORES_2026_11_28)
    assert five.axis == pytest.approx(-0.2692, abs=1e-4)   # ръчната сметка от разузнаването
    # Ден без external (всички редове преди 26.11.2026): пропуска се, средно от четири.
    four = economy_axis_from_scores({**SCORES_2026_11_28, "external": None}, w)
    assert "external" not in four.components
    assert four.axis == pytest.approx(-0.1710, abs=1e-4)
    nan = economy_axis_from_scores({**SCORES_2026_11_28, "external": float("nan")}, w)
    assert nan.axis == pytest.approx(four.axis)


def test_economy_axis_table_without_external_column():
    """Стари дялове без колона external_score: табличният път не пада, смята от четири."""
    duck = duckdb.connect(":memory:")
    old = {k: v for k, v in SCORES_2026_11_28.items() if k != "external"}
    df = pd.DataFrame([{"date": date(2026, 11, 20), **{f"{k}_score": v for k, v in old.items()}}])
    duck.register("_df", df)
    duck.execute("CREATE VIEW us_macro_state AS SELECT * FROM _df")
    leg = economy_axis(duck, iso_week_for(date(2026, 11, 22)), load_gap_weights("US"))
    assert leg is not None
    assert leg.axis == pytest.approx(-0.1710, abs=1e-4)
    assert "external" not in leg.components


def test_bridge_reads_scored_lenses():
    from macro_satellite.analytics.journal.economy_reconstruct import _scored_lenses
    four = ["labor", "growth", "inflation", "liquidity"]
    assert _scored_lenses(SimpleNamespace(LENSES=four, SCORED_LENSES=four + ["external"]))[-1] == "external"
    assert _scored_lenses(SimpleNamespace(LENSES=four)) == four   # по-старо табло без SCORED_LENSES
