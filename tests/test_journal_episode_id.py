"""Номерът на gap-епизода е устойчив на престрояване (ПРОЦЕСМ4П2, присъдите).

Старият номер беше пореден (`ep030_2026-W16`) и се местеше, щом по-ранен епизод се появи
или изчезне при престрояване; човешките присъди осиротяваха. Новият е само седмицата на
отваряне (`ep_2026-W16`), а старите номера се привеждат при четене, без да се пипа файлът.
Без мрежа.
"""
from __future__ import annotations

import json
from datetime import date, timedelta

import pandas as pd
import pytest

from macro_satellite.analytics.journal import (
    human_store,
    orchestrator,
    resolution,
    store,
    worksheet,
)
from macro_satellite.analytics.journal.episodes import canonical_episode_id, detect_episodes
from macro_satellite.analytics.journal.vrm_snapshot import VrmSnapshot
from macro_satellite.analytics.weekly_window import iso_week_for

START = date(2026, 1, 5)          # понеделник на 2026-W02; индекс 14 → 2026-W16


def _weeks(n: int, start: date = START):
    return [iso_week_for(start + timedelta(days=7 * i)) for i in range(n)]


def _ids(eps):
    return [e.episode_id for e in eps]


# ── (а) номерът не се мени, когато преди него се появи още един епизод ─────────

def test_id_stable_when_earlier_episode_appears():
    wks = _weeks(20)
    base = [0.0] * 20
    base[14:17] = [0.5, 0.6, 0.5]                 # епизодът на 2026-W16, затваря на W19
    before, _ = detect_episodes(wks, base, sigma=0.2)
    assert len(before) == 1 and before[0].open_week == "2026-W16"

    grown = list(base)
    grown[3:5] = [0.5, 0.5]                       # престрояването показа по-ранен епизод
    after, _ = detect_episodes(wks, grown, sigma=0.2)
    assert len(after) == 2
    late = [e for e in after if e.open_week == "2026-W16"][0]
    assert late.episode_id == before[0].episode_id == "ep_2026-W16"


# ── (б) старият формат се привежда, новият остава ────────────────────────────

@pytest.mark.parametrize("raw,expected", [
    ("ep030_2026-W16", "ep_2026-W16"),
    ("ep019_2026-W16", "ep_2026-W16"),
    ("ep1_2021-W44", "ep_2021-W44"),
    ("ep_2026-W16", "ep_2026-W16"),               # новият формат е неподвижна точка
    ("epT", "epT"),                               # чужди етикети не се пипат
    ("", ""),
    (None, None),
])
def test_canonical_episode_id(raw, expected):
    assert canonical_episode_id(raw) == expected
    assert canonical_episode_id(canonical_episode_id(raw)) == expected   # идемпотентна


# ── (в) присъда със стар номер намира епизода с отваряне 2026-W16 ─────────────

@pytest.fixture
def iso_journal(tmp_path, monkeypatch):
    jd = tmp_path / "journal"
    jd.mkdir()
    for mod in (human_store, resolution, store, orchestrator):
        monkeypatch.setattr(mod, "JOURNAL_DIR", jd, raising=False)
    return jd


def _stub_vrm(*_a, **_k):
    return VrmSnapshot(available=True, regime="REFLATION", signal=None, ks_active=False,
                       alignment=7.0, last_updated=date(2026, 5, 24), age_days=10,
                       stale=False, source="vrm")


def _legacy_judgment_line(eid: str = "ep030_2026-W16", horizon: int = 8) -> str:
    return json.dumps({
        "judgment_id": f"hj_{eid}_2026-06-03_{horizon}w", "gap_episode_id": eid,
        "region": "US", "author": "Цветослав", "judgment_date": "2026-06-03",
        "as_of_gap": 0.56, "as_of_economy_axis": 0.05, "as_of_markets_axis": 0.61,
        "config_key": "gap_pos", "claim_direction": "close", "claim_axis": "market_leads",
        "horizon_y_human": horizon, "falsification_criterion": "gap > +0.5",
        "confidence": "high", "rationale": None, "vrm_available": False,
        "vrm_regime": None, "vrm_signal": None, "vrm_ks_active": None,
        "vrm_alignment": None, "vrm_last_updated": None, "vrm_age_days": None,
        "vrm_stale": None,
    }, ensure_ascii=False)


def test_legacy_judgment_links_to_episode_opened_w16(iso_journal):
    # Машинните епизоди от детекцията (нов номер), записани като живия журнал.
    wks = _weeks(20)
    gaps = [0.0] * 20
    gaps[3:5] = [0.5, 0.5]
    gaps[14:17] = [0.5, 0.6, 0.5]
    eps, _ = detect_episodes(wks, gaps, sigma=0.2)
    me = pd.DataFrame([{"gap_episode_id": e.episode_id, "config_key": e.config_key,
                        "open_week": e.open_week} for e in eps])
    me.to_parquet(iso_journal / "machine_episodes.parquet", index=False)

    # Присъдата е записана преди години със стария брояч; файлът не се пренаписва.
    path = iso_journal / human_store.JUDGMENTS_FILE
    path.write_text(_legacy_judgment_line() + "\n", encoding="utf-8")
    raw_before = path.read_bytes()

    me_read = store.read_machine_episodes("US")
    config_by_ep = dict(zip(me_read["gap_episode_id"], me_read["config_key"], strict=False))
    (j,) = human_store.read_judgments()
    assert j.gap_episode_id == "ep_2026-W16"
    assert j.judgment_id == "hj_ep030_2026-W16_2026-06-03_8w"       # ключът остава записан
    assert config_by_ep.get(j.gap_episode_id) == "gap_pos"          # връзката на orchestrator
    open_by_ep = dict(zip(me_read["gap_episode_id"], me_read["open_week"], strict=False))
    assert open_by_ep[j.gap_episode_id] == "2026-W16"
    assert path.read_bytes() == raw_before                         # само добавяне


def test_old_machine_episodes_file_reads_with_new_ids(iso_journal):
    pd.DataFrame([{"gap_episode_id": "ep019_2026-W16", "config_key": "gap_pos"}]).to_parquet(
        iso_journal / "machine_episodes.parquet", index=False)
    assert list(store.read_machine_episodes("US")["gap_episode_id"]) == ["ep_2026-W16"]


def test_ingest_accepts_legacy_id_typed_in_worksheet(iso_journal, monkeypatch):
    recs = []
    for i, gap in enumerate([0.8, 0.7, 0.55, 0.4, 0.3, 0.2, 0.15, 0.12, 0.1]):
        wk = iso_week_for(START + timedelta(days=7 * i))
        recs.append({"week": wk.label, "week_end": wk.week_end,
                     "economy_axis": 0.0, "markets_axis": gap, "gap": gap})
    gs = pd.DataFrame(recs)
    store.write_gap_series(gs.copy(), "US")
    monkeypatch.setattr(orchestrator, "read_machine_episodes",
                        lambda region: pd.DataFrame([{"gap_episode_id": "ep_2026-W16",
                                                      "config_key": "gap_pos"}]))
    monkeypatch.setattr(orchestrator, "read_vrm_snapshot", _stub_vrm)
    (iso_journal / worksheet.WORKSHEET_FILE).write_text(
        f"**Регион:** US\n**Дата на присъдата (T):** {gs.iloc[0]['week_end'].isoformat()}\n"
        "**Автор:** Цветослав\n"
        "```\n"
        "ПРИСЪДА_ЗА_ЕПИЗОД:        ep030_2026-W16\n"
        "ПОСОКА:                   close\n"
        "ЗАТВАРЯЩА_ОС:             market_leads\n"
        "ХОРИЗОНТ_СЕДМИЦИ:         8\n"
        "КРИТЕРИЙ_ЗА_ОПРОВЕРЖЕНИЕ: gap още > +0.5 на 8w\n"
        "```\n", encoding="utf-8")
    summary = orchestrator.ingest("US")
    assert summary.appended == 1
    (j,) = human_store.read_judgments()
    assert j.gap_episode_id == "ep_2026-W16"


def test_same_judgment_under_new_id_is_not_duplicated(iso_journal):
    path = iso_journal / human_store.JUDGMENTS_FILE
    path.write_text(_legacy_judgment_line() + "\n", encoding="utf-8")
    (old,) = human_store.read_judgments()
    again = human_store.HumanJudgment(**{**old.__dict__,
                                         "judgment_id": "hj_ep_2026-W16_2026-06-03_8w",
                                         "gap_episode_id": "ep_2026-W16"})
    assert human_store.append_judgment(again) is False
    assert len(human_store.read_judgments()) == 1


# ── (г) два епизода с различно отваряне не получават един номер ──────────────

def test_distinct_open_weeks_distinct_ids():
    wks = _weeks(30)
    gaps = [0.0] * 30
    gaps[2:4] = [0.5, 0.5]
    gaps[6:8] = [-0.5, -0.5]
    gaps[10:12] = [0.5, -0.5]                     # твърд обрат: втори епизод на затварянето
    gaps[20:22] = [0.6, 0.6]
    eps, _ = detect_episodes(wks, gaps, sigma=0.2)
    assert len(eps) >= 4
    ids = _ids(eps)
    assert len(set(ids)) == len(ids)
    assert len({e.open_week for e in eps}) == len(eps)
    assert all(e.episode_id == f"ep_{e.open_week}" for e in eps)
