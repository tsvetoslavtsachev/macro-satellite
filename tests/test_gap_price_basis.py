# -*- coding: utf-8 -*-
"""ПРОЦЕСМ4П2: пазарният крак на ножицата смята по цена С ДИВИДЕНТИТЕ ВЪТРЕ (Път Б).

Заковава:
  (а) строежа на цената върху истинския пример EZU, 07.06.2023 (дивидент 0,862 при предно
      затваряне 44,950001);
  (б) двойка, в която единият фонд плаща 2%, а нищо друго не мърда: z не мърда (със сурови
      цени пада рязко);
  (в) по-късен дивидент не мени стари z;
  (г) липсващо покритие на дивидентите вдига грешка с фонда и датите (не тихо сурово);
  (д) etf_prices остава суров: дивидентите отиват в отделен набор;
  плюс конвенцията в кода и в config/gap_weights.yaml.
Без мрежа: всичко е в паметта или в изолираното хранилище.
"""
from __future__ import annotations

import importlib
import math
from datetime import date, timedelta

import duckdb
import pandas as pd
import pytest
import yaml

from macro_satellite.analytics import gap_engine as ge
from macro_satellite.analytics.weekly_window import iso_week_for
from macro_satellite.config import EtfUniverseConfig
from macro_satellite.paths import CONFIG_DIR
from macro_satellite.storage import parquet_writer

# ── помощници ────────────────────────────────────────────────────────────────


def _weights(num="AAA", den="BBB"):
    return ge.GapWeights.model_validate({
        "economy": {"lenses": {}},
        "markets": {"trailing_weeks": 13, "squash": "tanh",
                    "pairs": [{"name": "p", "num": num, "den": den,
                               "weight": 1.0, "orient": 1}]},
        "gap": {},
    })


def _bdays(start: date, end: date) -> list[date]:
    out, d = [], start
    while d <= end:
        if d.weekday() < 5:
            out.append(d)
        d += timedelta(days=1)
    return out


def _duck(prices: dict, divs: dict, cov: dict):
    """In-memory DuckDB с трите таблици. prices {sym: {date: px}}, divs {sym: {date: D}},
    cov {sym: (covered_from, covered_through)}."""
    con = duckdb.connect(":memory:")
    p = pd.DataFrame([{"date": d, "symbol": s, "price": float(v)}
                      for s, m in prices.items() for d, v in m.items()])
    con.register("_p", p)
    con.execute("CREATE TABLE etf_prices AS SELECT CAST(date AS DATE) AS date, symbol, "
                "CAST(price AS DOUBLE) AS price FROM _p")
    con.execute("CREATE TABLE etf_dividends (date DATE, symbol VARCHAR, dividend DOUBLE)")
    for s, m in divs.items():
        for d, v in m.items():
            con.execute("INSERT INTO etf_dividends VALUES (?, ?, ?)", [d, s, float(v)])
    con.execute("CREATE TABLE etf_dividend_coverage "
                "(date DATE, symbol VARCHAR, covered_from DATE)")
    for s, (a, b) in cov.items():
        con.execute("INSERT INTO etf_dividend_coverage VALUES (?, ?, ?)", [b, s, a])
    return con


START, END = date(2024, 1, 1), date(2024, 5, 31)
WEEK = iso_week_for(END)                       # седмицата до неделя 02.06.2024
EX = date(2024, 5, 29)                         # ex-дата в последната седмица


def _control_prices(end=END):
    days = _bdays(START, end)
    a = {d: 100.0 * (1 + 0.002 * math.sin(i * 0.9)) for i, d in enumerate(days)}
    b = {d: 50.0 for d in days}
    return a, b


def _z(con, w=WEEK):
    leg = ge.markets_axis(con, w, _weights())
    return leg.components["p"]["z"] if leg is not None else None


# ── (а) истинският пример EZU, 07.06.2023 ─────────────────────────────────────


def test_a_ezu_2023_06_07_real_example():
    raw = pd.Series({date(2023, 6, 5): 44.82, date(2023, 6, 6): 44.950001,
                     date(2023, 6, 7): 43.94, date(2023, 6, 8): 44.49})
    tr = ge.total_return_prices(raw, pd.Series({date(2023, 6, 7): 0.862}))
    k = 1 - 0.862 / 44.950001
    assert tr[date(2023, 6, 6)] == pytest.approx(44.950001 - 0.862, abs=1e-9)   # 44,088001
    assert tr[date(2023, 6, 5)] == pytest.approx(44.82 * k, rel=1e-12)
    assert tr[date(2023, 6, 7)] == 43.94 and tr[date(2023, 6, 8)] == 44.49     # след ex: сурово
    # стъпалото на фактора „с дивиденти / сурово“ в копието 03.06.2026: 1,01462 -> 1,03446
    assert 1 / k == pytest.approx(1.03446 / 1.01462, rel=2e-5)
    # EZU/VGK (VGK сурово 61,44 и 61,17): суровото съотношение пада с 1,8%, с дивиденти почти не мърда
    raw_chg = (43.94 / 61.17) / (44.950001 / 61.44) - 1
    tr_chg = (tr[date(2023, 6, 7)] / 61.17) / (tr[date(2023, 6, 6)] / 61.44) - 1
    assert raw_chg < -0.015
    assert abs(tr_chg) < 0.002


# ── (б) фонд плаща 2%, нищо друго не мърда ───────────────────────────────────


def test_b_two_percent_dividend_leaves_z_unchanged():
    a, b = _control_prices()
    z_control = _z(_duck({"AAA": a, "BBB": b}, {},
                         {"AAA": (START, END), "BBB": (START, END)}))
    prev = max(d for d in a if d < EX)
    D = 0.02 * a[prev]
    k = 1 - D / a[prev]
    a_raw = {d: (v * k if d >= EX else v) for d, v in a.items()}   # суровата цена пада с D
    con = _duck({"AAA": a_raw, "BBB": b}, {"AAA": {EX: D}},
                {"AAA": (START, END), "BBB": (START, END)})
    z = _z(con)
    assert abs(z_control) < 2.0
    assert z == pytest.approx(z_control, abs=1e-9)      # със сурови цени: около −14
    assert abs(z) < 2.0


# ── (в) по-късен дивидент не мени стари z ────────────────────────────────────


def test_c_later_dividend_does_not_change_old_z():
    end = date(2024, 7, 31)
    a, b = _control_prices(end)
    early, late = date(2024, 3, 13), date(2024, 7, 10)
    w_old = iso_week_for(date(2024, 5, 24))
    cov = {"AAA": (START, end), "BBB": (START, end)}
    z1 = _z(_duck({"AAA": a, "BBB": b}, {"AAA": {early: 1.0}}, cov), w_old)
    z2 = _z(_duck({"AAA": a, "BBB": b}, {"AAA": {early: 1.0, late: 1.5},
                                         "BBB": {late: 0.7}}, cov), w_old)
    assert z1 == pytest.approx(z2, abs=1e-12)
    # контрола: ранният дивидент (в основата) наистина мести z, т.е. дивидентите се четат
    z0 = _z(_duck({"AAA": a, "BBB": b}, {}, cov), w_old)
    assert abs(z1 - z0) > 0.1


# ── (г) липсващо покритие -> шумна грешка ────────────────────────────────────


def test_d_missing_coverage_raises_with_symbol_and_dates():
    a, b = _control_prices()
    short = date(2024, 5, 24)
    con = _duck({"AAA": a, "BBB": b}, {}, {"AAA": (START, short), "BBB": (START, END)})
    with pytest.raises(ge.DividendCoverageError, match=r"AAA.*2024-05-24.*2024-05-31"):
        ge.markets_axis(con, WEEK, _weights())
    con2 = _duck({"AAA": a, "BBB": b}, {}, {"AAA": (START, END)})     # BBB никога не е събиран
    with pytest.raises(ge.DividendCoverageError, match="BBB.*не са събирани"):
        ge.markets_axis(con2, WEEK, _weights())


# ── (д) etf_prices остава суров; дивидентите са отделен набор ────────────────


class _Consumer:
    SRC_BASE = "base"
    SRC_UNMAPPED = "unmapped"

    def __init__(self, recs):
        self.recs = recs                      # {sym: [archive records]}

    def read_base_ohlcv(self, tickers, *, root=None, period="2y", start=None, end=None,
                        as_of_vintage=None):
        close, smap = {}, {}
        for t in tickers:
            if t in self.recs:
                s = pd.Series({r["as_of"]: r["value_tr"] for r in self.recs[t]})
                s.index = pd.to_datetime(s.index)
                close[t] = s
                smap[t] = self.SRC_BASE
        return {"Close": pd.DataFrame(close), "Volume": pd.DataFrame()}, smap

    def resolve_root(self, root=None):
        return root or "FAKE_ROOT"

    def symbol_to_series(self):
        return {s: f"px_{s.lower()}_daily" for s in self.recs}


class _Archive:
    def __init__(self, recs):
        self.by_sid = {f"px_{s.lower()}_daily": r for s, r in recs.items()}

    def read(self, sid, root=None, as_of_vintage=None):
        return list(self.by_sid.get(sid, []))


_RECS = {"LQD": [
    {"as_of": "2026-06-29", "close": 109.50, "value_tr": 109.116, "dividend": 0.0},
    {"as_of": "2026-06-30", "close": 109.40, "value_tr": 109.016, "dividend": 0.0},
    {"as_of": "2026-07-01", "close": 109.00, "value_tr": 109.000, "dividend": 0.38},
    {"as_of": "2026-07-02", "close": 109.10, "value_tr": 109.100, "dividend": 0.0},
]}


def test_e_etf_prices_stays_raw_dividends_separate(isolated_storage, monkeypatch):
    from macro_satellite.backfill import base_first as bf
    from macro_satellite.backfill import dividends as dvm
    importlib.reload(bf)
    importlib.reload(dvm)
    monkeypatch.setattr(bf, "_import_consumer", lambda: _Consumer(_RECS))
    monkeypatch.setattr(bf, "_import_archive", lambda: _Archive(_RECS))

    cfg = EtfUniverseConfig(period="1mo", interval="1d", symbols=["LQD"])
    res = bf.run_price_ingest_base_first(period="1mo", cfg=cfg)
    assert res.base_symbols == 1 and res.dividends_written == 1

    px = parquet_writer.read_table("etf_prices").sort_values("date")
    assert list(px["price"]) == [109.50, 109.40, 109.00, 109.10]       # СУРОВО, не value_tr
    assert set(px.columns) == {f.name for f in bf.parquet_writer.get_schema("etf_prices")}

    dv = parquet_writer.read_table("etf_dividends")
    assert len(dv) == 1 and dv.iloc[0]["symbol"] == "LQD"
    assert dv.iloc[0]["date"] == date(2026, 7, 1) and dv.iloc[0]["dividend"] == 0.38
    cov = parquet_writer.read_table("etf_dividend_coverage")
    assert cov.iloc[0]["date"] == date(2026, 7, 2)
    assert cov.iloc[0]["covered_from"] == date(2026, 6, 29)
    assert cov.iloc[0]["n_bars"] == 4 and cov.iloc[0]["n_dividends"] == 1

    # повторно пускане: нищо ново (без разбъркване), etf_prices пак непипнат
    before = parquet_writer.read_table("etf_prices").sort_values("date").reset_index(drop=True)
    again = dvm.ingest_from_archive(_Archive(_RECS), _Consumer(_RECS), ["LQD"])
    assert again.dividends_written == 0 and again.coverage_written == 0
    after = parquet_writer.read_table("etf_prices").sort_values("date").reset_index(drop=True)
    pd.testing.assert_frame_equal(before, after)


def test_coverage_stops_at_first_record_without_dividend_field(isolated_storage):
    from macro_satellite.backfill import dividends as dvm
    importlib.reload(dvm)
    recs = {"LQD": [dict(r) for r in _RECS["LQD"]]}
    del recs["LQD"][2]["dividend"]           # стара схема в средата -> покритието спира преди нея
    res = dvm.ingest_from_archive(_Archive(recs), _Consumer(recs), ["LQD"],
                                  since=date(2026, 1, 1))
    assert res.coverage["LQD"] == (date(2026, 6, 29), date(2026, 6, 30))
    assert res.dividends_written == 0


# ── конвенцията: едно място в кода + config ──────────────────────────────────


def test_price_basis_convention_recorded_in_code_and_config():
    assert ge.MARKETS_PRICE_BASIS == "total_return"
    raw = yaml.safe_load((CONFIG_DIR / "gap_weights.yaml").read_text(encoding="utf-8"))
    for region in ("US", "EU", "CN"):
        assert raw["regions"][region]["markets"]["price_basis"] == ge.MARKETS_PRICE_BASIS
        assert ge.load_gap_weights(region).markets.price_basis == ge.MARKETS_PRICE_BASIS
    with pytest.raises(Exception):           # не е флаг: друга стойност не се приема
        ge.GapWeights.model_validate({
            "economy": {"lenses": {}}, "gap": {},
            "markets": {"price_basis": "raw", "pairs": []}})
