# -*- coding: utf-8 -*-
"""Дивидентите на фондовете от двойките на ножицата (ПРОЦЕСМ4П2, решение Ц. „Път Б, с дивиденти“).

Пазарният крак на ножицата (``analytics.gap_engine.markets_axis``) смята z-оценката на
съотношение на две цени. Със сурови цени всяка ex-дата вкарва стъпало (EZU/VGK юни 2023:
z −6,4 срещу −0,9), затова кракът строи цена с дивидентите вътре. Хранилището ``etf_prices``
ОСТАВА СУРОВО (мандат #32-B: седмичната промяна и CHECK-Z четат суровото затваряне); тук
се пишат само съставките в два отделни набора:

* ``etf_dividends``         -- (date = ex-дата, symbol, dividend), само изплащанията > 0;
* ``etf_dividend_coverage`` -- (date = covered_through, symbol, covered_from, n_bars,
  n_dividends): докъде е прочетен архивът. Всяко изплащане с ex-дата в
  [covered_from, covered_through] е в ``etf_dividends``; липсващ ред там значи „няма
  дивидент“, а дата извън покритието значи „не е събирано“ (читателят пада шумно).

Източник: price-archive (полето ``dividend`` на дневния запис) през същия път, по който
идва суровото затваряне (``collectors/price/consumer.py`` + ``datacore.archive``, само
четене). ``value_tr`` НЕ се ползва: той е закотвен към деня на записа и не е една серия.
``split_factor`` не се ползва: ``close`` и ``dividend`` в архива вече са сплит-коригирани.

Пише САМО новото или промененото (нула разбъркване на LFS при повторно пускане).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from datetime import date

import pandas as pd

from ..logging_setup import get_logger
from ..storage import parquet_writer
from ..utils.dates import utc_now

log = get_logger(__name__)

DEFAULT_SINCE = date(2021, 1, 1)     # etf_prices започва 2021-05-17; основата е 13 седмици
SOURCE = "price-archive"


@dataclass
class DividendIngestResult:
    symbols_requested: int = 0
    symbols_covered: int = 0
    dividends_written: int = 0
    coverage_written: int = 0
    coverage: dict = field(default_factory=dict)     # {symbol: (covered_from, covered_through)}
    missing: list = field(default_factory=list)      # символи без серия в архива


def pair_symbols() -> list[str]:
    """Фондовете от двойките на пазарния крак (US, EU, CN) по config/gap_weights.yaml."""
    from ..analytics.gap_engine import load_gap_weights
    out: set[str] = set()
    for region in ("US", "EU", "CN"):
        for p in load_gap_weights(region).markets.pairs:
            if p.weight != 0:
                out |= {p.num.upper(), p.den.upper()}
    return sorted(out)


def _num(x) -> float | None:
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        return None
    x = float(x)
    return None if math.isnan(x) else x


def read_archive_dividends(archive, consumer, symbols, root=None,
                           since: date = DEFAULT_SINCE):
    """(events_df, coverage_df, missing) от архива. Само четене.

    Покритието е НЕПРЕКЪСНАТО: тръгва от първия запис >= ``since`` и спира преди първия
    запис без числово поле ``dividend`` (стара схема или повреда), за да не обещава
    повече, отколкото е прочетено.
    """
    root_eff = consumer.resolve_root(root)
    if root_eff is None:
        raise RuntimeError("price-archive root не е намерен (DATACORE_ROOT)")
    sym_series = consumer.symbol_to_series()
    events: list[dict] = []
    cover: list[dict] = []
    missing: list[str] = []
    now = utc_now()
    for s in symbols:
        sym = str(s).upper()
        sid = sym_series.get(sym)
        if not sid:
            missing.append(sym)
            continue
        first = last = None
        n_bars = 0
        evs: list[dict] = []
        for rec in archive.read(sid, root=root_eff):     # сортирано по as_of, последен запис
            try:
                d = pd.Timestamp(rec["as_of"]).date()
            except (KeyError, ValueError, TypeError):
                continue
            if d < since:
                continue
            dv = _num(rec.get("dividend"))
            if dv is None:
                break                                   # покритието спира тук
            if first is None:
                first = d
            last = d
            n_bars += 1
            if dv > 0:
                evs.append({"date": d, "symbol": sym, "dividend": dv,
                            "source": SOURCE, "ingested_at": now})
        if last is None:
            missing.append(sym)
            continue
        events.extend(evs)
        cover.append({"date": last, "symbol": sym, "covered_from": first,
                      "n_bars": n_bars, "n_dividends": len(evs),
                      "source": SOURCE, "ingested_at": now})
    return pd.DataFrame(events), pd.DataFrame(cover), missing


def _only_changed(new: pd.DataFrame, table: str, cmp_cols: list[str]) -> pd.DataFrame:
    """Редовете от ``new``, които липсват в ``table`` или се различават по ``cmp_cols``."""
    if new.empty:
        return new
    old = parquet_writer.read_table(table)
    if old.empty:
        return new
    old = old.copy()
    old["date"] = pd.to_datetime(old["date"]).dt.date
    m = new.merge(old[["date", "symbol", *cmp_cols]], on=["date", "symbol"],
                  how="left", suffixes=("", "_old"), indicator=True)
    keep = m["_merge"] == "left_only"
    for c in cmp_cols:
        a, b = m[c], m[f"{c}_old"]
        if c == "dividend":
            diff = (a - b).abs() > 1e-12
        else:
            diff = a.astype(str) != b.astype(str)
        keep |= (m["_merge"] == "both") & diff
    return new[keep.values].reset_index(drop=True)


def write_dividends(events: pd.DataFrame, coverage: pd.DataFrame) -> tuple[int, int]:
    """Upsert само на новото/промененото. Връща (дивиденти, редове покритие)."""
    ev = _only_changed(events, "etf_dividends", ["dividend"])
    cv = _only_changed(coverage, "etf_dividend_coverage",
                       ["covered_from", "n_bars", "n_dividends"])
    n_ev = parquet_writer.upsert("etf_dividends", ev, key_cols=["symbol"]) if not ev.empty else 0
    n_cv = (parquet_writer.upsert("etf_dividend_coverage", cv, key_cols=["symbol"])
            if not cv.empty else 0)
    return n_ev, n_cv


def ingest_from_archive(archive, consumer, symbols, root=None,
                        since: date = DEFAULT_SINCE) -> DividendIngestResult:
    """Чете дивидентите от архива и ги пише в etf_dividends + etf_dividend_coverage."""
    res = DividendIngestResult(symbols_requested=len(symbols))
    events, coverage, missing = read_archive_dividends(archive, consumer, symbols, root, since)
    res.missing = missing
    res.symbols_covered = 0 if coverage.empty else int(coverage["symbol"].nunique())
    if not coverage.empty:
        res.coverage = {r.symbol: (r.covered_from, r.date) for r in coverage.itertuples()}
    res.dividends_written, res.coverage_written = write_dividends(events, coverage)
    if missing:
        log.warning("dividends: symbols without archive series", extra={"symbols": missing})
    return res


def run_dividend_ingest(symbols=None, root=None,
                        since: date = DEFAULT_SINCE) -> DividendIngestResult:
    """Самостоятелното пускане (CLI ``backfill-dividends``): еднократното зареждане от 2021 и
    ръчно опресняване. Дневният ход го прави сам вътре в ``backfill-base``."""
    from .base_first import _import_archive, _import_consumer
    syms = [str(s).upper() for s in (symbols or pair_symbols())]
    return ingest_from_archive(_import_archive(), _import_consumer(), syms, root, since)
