"""gap_us — едно число през времето: разстоянието икономика-крак ↔ пазари-крак за US.

Тухла 1 на синтез-слоя (Phase 6). НИВО 1: само числа + история. Нула флагове,
нула интерпретация, нула тези. divergence patterns НЕ са оста (контекст по-късно).

Два ориентирани, нормализирани крака (и двата: + = risk-friendly):
- Икономика-крак (вариант B): претеглен ориентиран композит от `us_macro_state`
  lens scores → Σ wᵢ·orientᵢ·(scoreᵢ−midpoint)/scale ∈ ~[-1,+1].
- Пазари-крак (вариант A): risk-on/off от ETF ratio z-scores (cyclical/defensive,
  credit quality, breadth/size, energy) → tanh(Σ wⱼ·orientⱼ·zⱼ) ∈ (-1,+1).

gap = markets_axis − economy_axis. Положителен gap = пазарите са по-risk-on,
отколкото състоянието на икономиката оправдава; отрицателен = по-защитни.

Тегла/ориентации идват от config/gap_weights.yaml (нула hardcode). Всеки крак носи
дата + „възраст" (age_days спрямо week_end) → сравнението е aware за закъснение (C4).
"""
from __future__ import annotations

import math
import statistics
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Literal

import numpy as np
import pandas as pd
import yaml
from pydantic import BaseModel

from ..config import macro_lenses
from ..paths import CONFIG_DIR
from .weekly_window import (
    WeekWindow,
    trailing_weeks,
)

# ── Конвенцията на цените в пазарния крак (ЕДИНСТВЕНОТО място в кода) ────────────
# ПРОЦЕСМ4П2, решение Ц. 01.12.2026 „Път Б, с дивиденти“: z-оценките на съотношенията се
# смятат по цена С ДИВИДЕНТИТЕ ВЪТРЕ, построена тук от суровото затваряне (etf_prices.price)
# плюс etf_dividends (total_return_prices). Хранилището etf_prices остава СУРОВО (мандат
# #32-B) и всички други читатели на цените (седмична промяна, CHECK-Z, parallels, backtest,
# delta, dashboard) продължават да четат суровото. Липсващо покритие на дивидентите -> шумна
# DividendCoverageError, никога тихо връщане към суровата цена. Записано и в
# config/gap_weights.yaml (markets.price_basis), заковано в tests/test_gap_price_basis.py.
MARKETS_PRICE_BASIS = "total_return"


class DividendCoverageError(RuntimeError):
    """Дивидентите на фонд от двойка не са известни за датите, които пазарният крак ползва."""

# ── Config модели ─────────────────────────────────────────────────────────────


class _LensWeight(BaseModel):
    weight: float
    orient: int


class _EconomyWeights(BaseModel):
    midpoint: float = 50.0
    scale: float = 50.0
    lenses: dict[str, _LensWeight]


class _PairWeight(BaseModel):
    name: str
    num: str
    den: str
    weight: float
    orient: int


class _MarketsWeights(BaseModel):
    trailing_weeks: int = 13
    squash: str = "tanh"
    # Фиксирана конвенция, НЕ флаг: единствената позволена стойност е MARKETS_PRICE_BASIS.
    price_basis: Literal["total_return"] = "total_return"
    pairs: list[_PairWeight]


class _GapFormula(BaseModel):
    formula: str = "markets_axis - economy_axis"


class GapWeights(BaseModel):
    economy: _EconomyWeights
    markets: _MarketsWeights
    gap: _GapFormula
    region: str = "US"   # коя икономика; избира {region}_macro_state + lens-таксономия


def load_gap_weights(region: str = "US", path: Path | None = None) -> GapWeights:
    """Тегла за даден регион от region-keyed gap_weights.yaml.

    Default US (Тухла 1, байт-идентичен). EU/CN се избират с region="EU"/"CN"
    (Тухла 3). Регионът пътува вътре в GapWeights → consumer-ите четат `w.region`,
    не нов параметър навсякъде.
    """
    p = path or (CONFIG_DIR / "gap_weights.yaml")
    with open(p, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    regions = data.get("regions") or {}
    block = regions.get(region.upper())
    if block is None:
        raise KeyError(
            f"Регион '{region}' липсва в gap_weights.yaml (налични: {sorted(regions)})"
        )
    return GapWeights.model_validate({**block, "region": region.upper()})


# ── Изходни dataclasses (Ниво 1 — числа + дати + възраст) ─────────────────────


@dataclass
class LegReading:
    """Един крак за дадена седмица: нормализирана ос + произход + възраст (C4)."""
    axis: float                       # ∈ ~[-1,+1], + = risk-friendly
    components: dict = field(default_factory=dict)   # per-компонент числа (прозрачност)
    as_of_date: date | None = None    # дата на данните, които стоят зад оста
    age_days: int | None = None       # week_end − as_of_date (закъснение на крака)


@dataclass
class GapPoint:
    """gap_us за една седмица. Нула флагове/интерпретация."""
    week: str                         # ISO label, напр. '2026-W20'
    week_end: date
    economy: LegReading | None
    markets: LegReading | None
    gap: float | None                 # markets.axis − economy.axis (None ако крак липсва)


# ── Helpers ───────────────────────────────────────────────────────────────────


def _to_date(value) -> date | None:
    if value is None:
        return None
    if isinstance(value, date) and not isinstance(value, pd.Timestamp):
        return value
    if hasattr(value, "date") and callable(value.date):
        return value.date()
    return value


def total_return_prices(raw: pd.Series, dividends: pd.Series | None) -> pd.Series:
    """Цена с дивидентите вътре от сурово затваряне плюс дивиденти. Чиста функция.

    raw:       сурови затваряния (сплит-коригирани), индекс = дати.
    dividends: сума на дял по ex-дата, индекс = дати.
    Правилото (като yfinance Adj Close): всяка цена ПРЕДИ ex-датата e се умножава по
    1 − D_e / (суровото затваряне в последния ден преди e). Цената на и след
    последната ex-дата остава сурова. Дивидент без цена преди него се пропуска (той би
    мащабирал само несъществуващи цени). Мащаб на цял символ не мени z-оценката на
    съотношение, затова по-късен дивидент не мени стари z.
    """
    out = raw.astype(float).copy()
    if dividends is None or len(dividends) == 0 or len(raw) == 0:
        return out
    idx = pd.DatetimeIndex(pd.to_datetime(raw.index))
    order = np.argsort(idx.values, kind="stable")
    t = idx.values[order]
    vals = raw.astype(float).values[order]
    valid_t = t[~np.isnan(vals)]
    valid_v = vals[~np.isnan(vals)]
    mult = np.ones(len(t))
    for ex, d in dividends.sort_index().items():
        if d is None or pd.isna(d) or float(d) == 0.0:
            continue
        ex64 = np.datetime64(pd.Timestamp(ex), "ns")
        j = np.searchsorted(valid_t, ex64, side="left") - 1     # последният ден преди ex
        if j < 0:
            continue
        k = 1.0 - float(d) / float(valid_v[j])
        mult[t < ex64] *= k
    res = np.empty(len(t))
    res[order] = vals * mult
    out[:] = res
    return out


def _symbol_series(duck, symbol: str, cutoff: date) -> tuple[np.ndarray, np.ndarray]:
    """(дати, цени с дивиденти) за символ, всички редове ≤ cutoff. Дивидентите ≤ cutoff
    (по-късен дивидент мащабира целия прозорец еднакво и не мени z)."""
    px = duck.execute(
        "SELECT date, price FROM etf_prices WHERE symbol = ? AND date <= ? ORDER BY date",
        [symbol, cutoff]).df()
    if px.empty:
        return np.array([], dtype="datetime64[ns]"), np.array([], dtype=float)
    raw = pd.Series(px["price"].astype(float).values,
                    index=pd.DatetimeIndex(pd.to_datetime(px["date"])))
    dv = duck.execute(
        "SELECT date, dividend FROM etf_dividends WHERE symbol = ? AND date <= ? ORDER BY date",
        [symbol, cutoff]).df()
    divs = (pd.Series(dv["dividend"].astype(float).values,
                      index=pd.DatetimeIndex(pd.to_datetime(dv["date"])))
            if not dv.empty else None)
    tr = total_return_prices(raw, divs)
    return raw.index.values, tr.values


def _asof(series: tuple[np.ndarray, np.ndarray], cutoff: date) -> tuple[date, float] | None:
    """Последното (date, price) ≤ cutoff; None при липса или NaN (като last_close_on_or_before)."""
    t, v = series
    i = int(np.searchsorted(t, np.datetime64(cutoff, "ns"), side="right")) - 1
    if i < 0 or np.isnan(v[i]):
        return None
    return pd.Timestamp(t[i]).date(), float(v[i])


def _check_dividend_coverage(duck, symbol: str, need_from: date, need_through: date,
                             week: WeekWindow) -> None:
    """Шумно: покритието на дивидентите трябва да обхваща [need_from, need_through]."""
    cov = duck.execute(
        "SELECT date, covered_from FROM etf_dividend_coverage WHERE symbol = ? "
        "ORDER BY date DESC LIMIT 1", [symbol]).df()
    if cov.empty:
        raise DividendCoverageError(
            f"пазарният крак ({week.label}): дивидентите на {symbol} не са събирани "
            f"(няма ред в etf_dividend_coverage); цената с дивиденти не може да се построи, "
            f"а суровата не се ползва тихо. Пусни `backfill-dividends` или `backfill-base`.")
    through = _to_date(cov.iloc[0]["date"])
    cfrom = _to_date(cov.iloc[0]["covered_from"])
    if through < need_through or cfrom > need_from:
        raise DividendCoverageError(
            f"пазарният крак ({week.label}): дивидентите на {symbol} са известни от {cfrom} "
            f"до {through}, а цените, които седмицата ползва, са от {need_from} до "
            f"{need_through}; суровата цена не се ползва тихо. Опресни дивидентите "
            f"(`backfill-dividends` или `backfill-base`).")


def _pair_ratio_z(duck, num: str, den: str, week: WeekWindow,
                  trailing_n: int) -> tuple[float, date] | None:
    """z-score на текущото ratio level спрямо trailing_n седмични ratio levels.

    Цените са с дивидентите вътре (MARKETS_PRICE_BASIS). Връща (z, ratio_date) или None
    при недостатъчен baseline (<4 точки). DividendCoverageError, ако дивидентите на някой
    от двата фонда не покриват ползваните дати.
    """
    ser = {s: _symbol_series(duck, s, week.week_end) for s in (num, den)}
    used: dict[str, list[date]] = {num: [], den: []}

    def ratio(cutoff: date) -> tuple[date, float] | None:
        a = _asof(ser[num], cutoff)
        b = _asof(ser[den], cutoff)
        if a is None or b is None or b[1] == 0:
            return None
        used[num].append(a[0])
        used[den].append(b[0])
        return min(a[0], b[0]), a[1] / b[1]      # ratio-то е свежо колкото по-стария крак

    cur = ratio(week.week_end)
    if cur is None:
        return None
    cur_date, cur_ratio = cur
    baseline: list[float] = []
    for w in trailing_weeks(week, trailing_n):
        r = ratio(w.week_end)
        if r is not None:
            baseline.append(r[1])
    if len(baseline) < 4:             # твърде малко за надеждно std
        return None
    mean = statistics.fmean(baseline)
    std = statistics.pstdev(baseline)
    if std == 0 or math.isnan(std):
        return None
    for s in (num, den):
        _check_dividend_coverage(duck, s, min(used[s]), max(used[s]), week)
    return (cur_ratio - mean) / std, cur_date


# ── Двата крака ───────────────────────────────────────────────────────────────


def _economy_lens_names(econ: _EconomyWeights, region: str) -> list[str]:
    """Lens-и от config-а, които реално съществуват за региона (защита срещу drift)."""
    known = set(macro_lenses(region))
    return [ln for ln in econ.lenses.keys() if ln in known]


def _economy_composite(scores: dict, econ: _EconomyWeights,
                       lens_names: list[str]) -> tuple[float, dict] | None:
    """Ориентираният претеглен композит: Σ wᵢ·orientᵢ·(scoreᵢ−mid)/scale ∈ ~[-1,+1].

    `scores` = {lens: score}. Един източник на истина за двата пътя
    (табличния `economy_axis` и backfill `economy_axis_from_scores`).
    """
    num = 0.0
    den = 0.0
    comps: dict = {}
    for lens in lens_names:
        lw = econ.lenses[lens]
        if lw.weight == 0:
            continue
        raw = scores.get(lens)
        if raw is None or (isinstance(raw, float) and pd.isna(raw)):
            continue
        score = float(raw)
        contrib = lw.orient * (score - econ.midpoint) / econ.scale
        comps[lens] = {
            "score": round(score, 2),
            "orient": lw.orient,
            "weight": lw.weight,
            "contribution": round(contrib, 4),
        }
        num += lw.weight * contrib
        den += lw.weight
    if den == 0:
        return None
    return num / den, comps


def economy_axis(duck, week: WeekWindow,
                 weights: GapWeights | None = None) -> LegReading | None:
    """Икономика-крак: последен us_macro_state snapshot ≤ week_end → ориентиран композит.

    Σ wᵢ·orientᵢ·(scoreᵢ−midpoint)/scale, претеглено средно ∈ ~[-1,+1].
    """
    w = weights or load_gap_weights()
    econ = w.economy
    lens_names = _economy_lens_names(econ, w.region)
    if not lens_names:
        return None

    table = f"{w.region.lower()}_macro_state"   # us/eu/cn_macro_state (validated region)
    # SELECT *: леща без колона в нито един дял (напр. external преди първото
    # събиране след ПРОЦЕСМ4) дава None → композитът я пропуска, вместо SQL грешка.
    sql = (f"SELECT * FROM {table} "
           f"WHERE date <= ? ORDER BY date DESC LIMIT 1")
    df = duck.execute(sql, [week.week_end]).df()
    if df.empty:
        return None
    row = df.iloc[0]
    snap_date = _to_date(row["date"])

    scores = {ln: row.get(f"{ln}_score") for ln in lens_names}
    res = _economy_composite(scores, econ, lens_names)
    if res is None:
        return None
    axis, comps = res
    age = (week.week_end - snap_date).days if snap_date else None
    return LegReading(axis=axis, components=comps,
                      as_of_date=snap_date, age_days=age)


def economy_axis_from_scores(scores: dict, weights: GapWeights | None = None,
                             *, as_of_date: date | None = None,
                             week_end: date | None = None) -> LegReading | None:
    """Икономика-крак от ВЕЧЕ ИЗВЛЕЧЕНИ lens scores (не от таблицата).

    Backfill пътят: реконструираните lens scores (build_macro_state над trimmed
    fred snapshot) минават през СЪЩАТА композит-логика като табличния `economy_axis`.
    `as_of_date`/`week_end` → age_days (C4). Нула докосване на колектора.
    """
    w = weights or load_gap_weights()
    econ = w.economy
    lens_names = _economy_lens_names(econ, w.region)
    if not lens_names:
        return None
    res = _economy_composite(scores, econ, lens_names)
    if res is None:
        return None
    axis, comps = res
    age = ((week_end - as_of_date).days
           if (week_end is not None and as_of_date is not None) else None)
    return LegReading(axis=axis, components=comps,
                      as_of_date=as_of_date, age_days=age)


def markets_axis(duck, week: WeekWindow,
                 weights: GapWeights | None = None) -> LegReading | None:
    """Пазари-крак: ETF ratio z-scores → претеглена ориентирана средна → tanh.

    tanh(Σ wⱼ·orientⱼ·zⱼ / Σ wⱼ) ∈ (-1,+1). Тегла само върху изчислимите двойки.
    Цените са с дивидентите вътре (MARKETS_PRICE_BASIS); вдига DividendCoverageError,
    ако дивидентите на фонд от двойка не стигат до датата на цените.
    """
    w = weights or load_gap_weights()
    mk = w.markets
    num = 0.0
    den = 0.0
    comps: dict = {}
    as_of_dates: list[date] = []
    for pair in mk.pairs:
        if pair.weight == 0:
            continue
        z = _pair_ratio_z(duck, pair.num, pair.den, week, mk.trailing_weeks)
        if z is None:
            continue
        zval, ratio_date = z
        contrib = pair.orient * zval
        comps[pair.name] = {
            "num": pair.num,
            "den": pair.den,
            "orient": pair.orient,
            "weight": pair.weight,
            "z": round(zval, 4),
            "ratio_date": ratio_date,
            "contribution": round(contrib, 4),
        }
        num += pair.weight * contrib
        den += pair.weight
        as_of_dates.append(ratio_date)
    if den == 0:
        return None

    mean_z = num / den
    axis = math.tanh(mean_z) if mk.squash == "tanh" else mean_z
    as_of = max(as_of_dates) if as_of_dates else None
    age = (week.week_end - as_of).days if as_of else None
    return LegReading(axis=axis, components=comps,
                      as_of_date=as_of, age_days=age)


# ── gap ───────────────────────────────────────────────────────────────────────


def gap_for_week(duck, week: WeekWindow,
                 weights: GapWeights | None = None) -> GapPoint:
    """gap_us за една седмица. gap = markets.axis − economy.axis (None ако крак липсва)."""
    w = weights or load_gap_weights()
    econ = economy_axis(duck, week, w)
    mkt = markets_axis(duck, week, w)
    gap = (mkt.axis - econ.axis) if (econ is not None and mkt is not None) else None
    return GapPoint(week=week.label, week_end=week.week_end,
                    economy=econ, markets=mkt, gap=gap)


def gap_series(duck, weeks: list[WeekWindow],
               weights: GapWeights | None = None) -> list[GapPoint]:
    """gap_us longitudinal за списък седмици."""
    w = weights or load_gap_weights()
    return [gap_for_week(duck, wk, w) for wk in weeks]
