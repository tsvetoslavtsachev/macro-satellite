# Сателит — пълен data export за 2026-W50

_Период: 2026-12-07 → 2026-12-13_  
_Генериран: 2026-12-11 22:58 UTC_  
_Тип: comprehensive raw data dump (за downstream analysis с parallel-thinking, deep research, custom workflows)_  
_Различава се от: `2026-W50.md` (structured briefing) и `narrative_2026-W50.md` (prose narrative)._

_Източник: macro-satellite, 12 dashboards, ~100k Parquet rows._


---

## 1. ETF anomalies — пълен universe (всички с |z| >= 1.0σ)

_Седмично изменение vs trailing 13-week distribution на същия symbol. z-score = брой стандартни отклонения от mean._

**14 ETF в universe-а от 37 с |z| >= 1.0σ:**

| Symbol | Week chg | Z-score | Price A | Price B | Date A | Date B | Trailing mean | Trailing std | N base |
|---|---:|---:|---:|---:|---|---|---:|---:|---:|
| **XLU** | -3.87% | -1.74σ | 44.41 | 42.69 | 2026-12-04 | 2026-12-11 | +0.26% | +2.38% | 13 |
| **XLP** | -2.47% | -1.52σ | 92.62 | 90.33 | 2026-12-04 | 2026-12-11 | +0.72% | +2.10% | 13 |
| **USO** | -7.53% | -1.40σ | 138.58 | 128.14 | 2026-12-04 | 2026-12-11 | -0.04% | +5.35% | 13 |
| **XLE** | -6.16% | -1.31σ | 62.91 | 59.03 | 2026-12-04 | 2026-12-11 | -0.02% | +4.69% | 13 |
| **TIP** | +0.89% | +1.30σ | 104.21 | 105.14 | 2026-12-04 | 2026-12-11 | -0.20% | +0.84% | 13 |
| **IEF** | +1.15% | +1.21σ | 90.88 | 91.93 | 2026-12-04 | 2026-12-11 | -0.11% | +1.04% | 13 |
| **XLB** | -4.01% | -1.19σ | 52.59 | 50.48 | 2026-12-04 | 2026-12-11 | +0.08% | +3.45% | 13 |
| **TLT** | +1.93% | +1.16σ | 80.51 | 82.07 | 2026-12-04 | 2026-12-11 | -0.14% | +1.78% | 13 |
| **XLY** | -2.93% | -1.15σ | 119.95 | 116.43 | 2026-12-04 | 2026-12-11 | +0.37% | +2.87% | 13 |
| **DBC** | -3.49% | -1.13σ | 29.76 | 28.72 | 2026-12-04 | 2026-12-11 | -0.50% | +2.66% | 13 |
| **XLI** | -3.56% | -1.07σ | 170.65 | 164.57 | 2026-12-04 | 2026-12-11 | -0.15% | +3.19% | 13 |
| **XLV** | -2.42% | -1.06σ | 185.38 | 180.89 | 2026-12-04 | 2026-12-11 | +0.65% | +2.90% | 13 |
| **IWM** | -3.81% | -1.05σ | 275.80 | 265.28 | 2026-12-04 | 2026-12-11 | -0.49% | +3.16% | 13 |
| **SHY** | +0.26% | +1.01σ | 81.24 | 81.46 | 2026-12-04 | 2026-12-11 | -0.04% | +0.30% | 13 |


---

## 2. Cross-asset divergence patterns — пълно evaluation

_2 активни canonical patterns от `config/divergence_rules.yaml` (пенсионираните с `enabled: false` не се оценяват — П3а), evaluated за края на седмицата._

### Стагфлационна дивергенция (модел vs наратив) (`stagflation_hint`) — не активен
_S&P 500 нормално нагоре, но реалните потоци казват: енергия+ , отбрана-, инфлационни хеджове-, долар+. Класически 7-15 май 2026 pattern._  
**Window:** 8d ending 2026-12-13 · **Conditions matched:** 2/5

| Symbol | Target | Actual | Match | Price A | Price B | Date A | Date B |
|---|---|---:|:---:|---:|---:|---|---|
| USO | up ≥ 3.0% | -7.53% | ❌ | 138.58 | 128.14 | 2026-12-04 | 2026-12-11 |
| DFEN | down ≥ 3.0% | +2.57% | ❌ | 52.88 | 54.24 | 2026-12-04 | 2026-12-11 |
| GLD | down ≥ 1.0% | -2.33% | ✅ | 346.91 | 338.82 | 2026-12-04 | 2026-12-11 |
| URA | down ≥ 3.0% | -4.91% | ✅ | 30.13 | 28.65 | 2026-12-04 | 2026-12-11 |
| UUP | up ≥ 0.5% | +0.48% | ❌ | 30.01 | 30.16 | 2026-12-04 | 2026-12-11 |

### Risk-on ротация (small caps лидиращи) (`risk_on_rotation`) — не активен
_IWM (small caps) > SPY, XLF + XLY нагоре, dollar надолу, gold надолу. Reflationar narrative._  
**Window:** 7d ending 2026-12-13 · **Conditions matched:** 1/4

| Symbol | Target | Actual | Match | Price A | Price B | Date A | Date B |
|---|---|---:|:---:|---:|---:|---|---|
| IWM | up ≥ 1.5% | -3.81% | ❌ | 275.80 | 265.28 | 2026-12-04 | 2026-12-11 |
| XLF | up ≥ 1.0% | -2.82% | ❌ | 56.45 | 54.86 | 2026-12-04 | 2026-12-11 |
| XLY | up ≥ 1.0% | -2.93% | ❌ | 119.95 | 116.43 | 2026-12-04 | 2026-12-11 |
| GLD | down ≥ 0.5% | -2.33% | ✅ | 346.91 | 338.82 | 2026-12-04 | 2026-12-11 |



---

## 3. Исторически паралели — top 10 най-similar weeks

_Cosine similarity vs 10-ETF macro signature vector (SPY, IWM, TLT, GLD, USO, UUP, HYG, XLE, XLK, XLF). Forward returns 1m/3m/6m за SPY, USO, GLD, TLT, XLE, IWM._

### Паралел #1: 2022-W49 (week ending 2022-12-11)
**Cosine similarity:** 0.9573 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -0.69% | -1.87% | +9.31% |
| **USO** | +4.85% | +6.83% | +0.13% |
| **GLD** | +4.60% | +4.08% | +8.97% |
| **TLT** | -2.20% | -0.70% | -4.15% |
| **XLE** | +6.28% | -0.06% | -1.63% |
| **IWM** | +1.06% | -1.37% | +3.59% |

### Паралел #2: 2023-W25 (week ending 2023-06-25)
**Cosine similarity:** 0.9519 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +5.13% | -0.64% | +9.33% |
| **USO** | +14.00% | +29.17% | +10.04% |
| **GLD** | +2.36% | +0.24% | +6.77% |
| **TLT** | -2.09% | -11.52% | -4.69% |
| **XLE** | +11.31% | +15.45% | +9.85% |
| **IWM** | +7.95% | -2.16% | +11.58% |

### Паралел #3: 2022-W16 (week ending 2022-04-24)
**Cosine similarity:** 0.9484 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -7.55% | -7.26% | -12.15% |
| **USO** | +7.46% | -2.33% | -7.52% |
| **GLD** | -3.42% | -10.88% | -14.50% |
| **TLT** | -0.94% | -1.20% | -22.35% |
| **XLE** | +10.56% | -6.63% | +14.08% |
| **IWM** | -8.88% | -6.84% | -10.37% |

### Паралел #4: 2024-W36 (week ending 2024-09-08)
**Cosine similarity:** 0.9382 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +6.07% | +12.48% | +6.58% |
| **USO** | +9.95% | +1.90% | +4.58% |
| **GLD** | +5.09% | +5.34% | +16.37% |
| **TLT** | -4.59% | -5.19% | -9.49% |
| **XLE** | +5.88% | +5.82% | +1.65% |
| **IWM** | +4.66% | +14.93% | -0.94% |

### Паралел #5: 2025-W14 (week ending 2025-04-06)
**Cosine similarity:** 0.9177 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +10.59% | +23.76% | +32.44% |
| **USO** | -4.89% | +10.70% | +5.58% |
| **GLD** | +12.78% | +9.80% | +27.86% |
| **TLT** | -5.73% | -6.33% | -3.74% |
| **XLE** | +2.23% | +10.50% | +12.89% |
| **IWM** | +8.60% | +23.12% | +35.68% |

### Паралел #6: 2022-W38 (week ending 2022-09-25)
**Cosine similarity:** 0.9044 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +4.61% | +4.07% | +7.56% |
| **USO** | +8.10% | +6.12% | -6.67% |
| **GLD** | +0.65% | +9.31% | +20.02% |
| **TLT** | -10.04% | -3.35% | +1.09% |
| **XLE** | +24.05% | +23.52% | +10.51% |
| **IWM** | +6.49% | +4.23% | +2.68% |

### Паралел #7: 2022-W28 (week ending 2022-07-17)
**Cosine similarity:** 0.8935 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +11.57% | -7.14% | +3.47% |
| **USO** | -3.39% | -4.84% | -5.00% |
| **GLD** | +4.03% | -3.79% | +12.42% |
| **TLT** | -0.18% | -15.13% | -8.09% |
| **XLE** | +11.91% | +17.04% | +31.14% |
| **IWM** | +16.12% | -3.63% | +8.07% |

### Паралел #8: 2021-W33 (week ending 2021-08-22)
**Cosine similarity:** 0.8899 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -2.19% | +5.76% | -2.06% |
| **USO** | +14.16% | +23.83% | +49.07% |
| **GLD** | -0.40% | +3.55% | +6.25% |
| **TLT** | +0.23% | -1.45% | -8.18% |
| **XLE** | +3.18% | +19.13% | +48.29% |
| **IWM** | +0.93% | +7.98% | -7.45% |

### Паралел #9: 2022-W24 (week ending 2022-06-19)
**Cosine similarity:** 0.8898 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +7.22% | +5.38% | +4.76% |
| **USO** | -6.35% | -16.13% | -22.13% |
| **GLD** | -6.85% | -9.01% | -2.62% |
| **TLT** | +1.99% | -4.47% | -4.43% |
| **XLE** | -1.59% | +6.74% | +14.79% |
| **IWM** | +8.18% | +8.36% | +5.56% |

### Паралел #10: 2022-W46 (week ending 2022-11-20)
**Cosine similarity:** 0.8742 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -3.91% | +2.84% | +5.70% |
| **USO** | -4.07% | -2.91% | -7.43% |
| **GLD** | +3.86% | +5.20% | +12.81% |
| **TLT** | +3.81% | +2.75% | +1.47% |
| **XLE** | -7.51% | -7.79% | -13.09% |
| **IWM** | -5.88% | +5.12% | -4.14% |



---

## 4. Backtest на canonical queries

_8 предефинирани hypothesis-а. За всеки: брой episodes в 5y history + forward returns статистика (mean/median/win_rate)._

### `stagflation_signature` — Стагфлационна signature (USO силен, DFEN слаб, GLD слаб)
_Седмици когато USO е +5%+ за 4w, DFEN -3%- за 4w, GLD -1%- за 4w. Reproducира 7-15 май 2026 incident._  
**Episodes:** 16 · **Total matching days:** 96 · **History:** 2021-05-17 → 2026-12-11

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 16 | +2.0% | +2.2% | -3.1% | +7.4% | 69% |
| **SPY** | 3m | 16 | +1.7% | +2.5% | -7.4% | +12.0% | 69% |
| **SPY** | 6m | 16 | +5.3% | +8.6% | -7.4% | +21.8% | 62% |
| **USO** | 1m | 16 | -0.6% | -1.2% | -14.3% | +12.7% | 44% |
| **USO** | 3m | 16 | -2.0% | -5.1% | -20.8% | +30.5% | 44% |
| **USO** | 6m | 16 | +10.1% | +1.7% | -20.8% | +109.4% | 56% |
| **GLD** | 1m | 16 | +2.1% | +0.8% | -7.0% | +9.0% | 69% |
| **GLD** | 3m | 16 | +3.3% | +3.4% | -12.7% | +24.5% | 62% |
| **GLD** | 6m | 16 | +3.0% | +3.4% | -14.5% | +25.3% | 56% |
| **TLT** | 1m | 16 | -1.5% | -1.1% | -6.7% | +3.6% | 31% |
| **TLT** | 3m | 16 | -0.5% | +0.2% | -16.5% | +11.1% | 56% |
| **TLT** | 6m | 16 | -3.6% | -2.6% | -18.0% | +7.5% | 38% |

**Episodes (последни 5 от 16):**
- `2026-03-18 → 2026-04-10` (17d)
- `2026-04-29 → 2026-05-19` (10d)
- `2026-07-17 → 2026-08-03` (5d)
- `2026-09-10 → 2026-10-01` (14d)
- `2026-10-16 → 2026-10-27` (8d)

### `spy_near_high_with_oil_high` — SPY близо до ATH + петролни цени високи
_SPY в рамките на 3% от 52w high, USO в горните 20% от 52w range._  
**Episodes:** 2 · **Total matching days:** 122 · **History:** 2021-05-17 → 2026-12-11

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 2 | +6.3% | +6.3% | +3.5% | +9.1% | 100% |
| **SPY** | 3m | 2 | +6.9% | +6.9% | +3.5% | +10.3% | 100% |
| **SPY** | 6m | 2 | +4.5% | +4.5% | -5.9% | +15.0% | 50% |
| **USO** | 1m | 2 | +5.6% | +5.6% | +4.0% | +7.2% | 100% |
| **USO** | 3m | 2 | +8.7% | +8.7% | -9.9% | +27.4% | 50% |
| **USO** | 6m | 2 | +11.1% | +11.1% | +6.6% | +15.5% | 100% |
| **GLD** | 1m | 2 | +3.5% | +3.5% | -0.2% | +7.2% | 50% |
| **GLD** | 3m | 2 | -5.6% | -5.6% | -13.8% | +2.6% | 50% |
| **GLD** | 6m | 2 | -11.2% | -11.2% | -13.5% | -9.0% | 0% |
| **TLT** | 1m | 2 | -1.4% | -1.4% | -1.8% | -1.0% | 0% |
| **TLT** | 3m | 2 | -4.9% | -4.9% | -6.8% | -2.9% | 0% |
| **TLT** | 6m | 2 | -6.8% | -6.8% | -11.2% | -2.4% | 0% |

**Episodes (последни 5 от 2):**
- `2026-04-08 → 2026-06-15` (47d)
- `2026-07-14 → 2026-11-12` (75d)

### `tlt_yields_high` — Дългосрочни yields високи (TLT депресиран)
_TLT < 90 (proxy за 10Y > ~4.5%)._  
**Episodes:** 8 · **Total matching days:** 504 · **History:** 2021-05-17 → 2026-12-11

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 8 | +0.0% | +0.8% | -4.5% | +3.4% | 75% |
| **SPY** | 3m | 8 | +4.4% | +5.7% | -3.3% | +9.6% | 88% |
| **SPY** | 6m | 8 | +9.4% | +9.5% | -1.6% | +20.3% | 88% |
| **USO** | 1m | 8 | -0.5% | -2.6% | -8.7% | +13.1% | 38% |
| **USO** | 3m | 8 | -2.2% | -0.7% | -14.6% | +7.9% | 38% |
| **USO** | 6m | 8 | +11.6% | -3.0% | -8.2% | +102.9% | 38% |
| **GLD** | 1m | 8 | +3.7% | +3.8% | -0.5% | +10.2% | 75% |
| **GLD** | 3m | 8 | +11.1% | +12.7% | +1.6% | +17.5% | 100% |
| **GLD** | 6m | 8 | +17.2% | +12.9% | +10.5% | +29.7% | 100% |
| **TLT** | 1m | 8 | -0.4% | -0.2% | -6.4% | +5.4% | 50% |
| **TLT** | 3m | 8 | +3.2% | +3.2% | -4.1% | +10.4% | 62% |
| **TLT** | 6m | 8 | -0.2% | -1.2% | -5.3% | +4.9% | 38% |

**Episodes (последни 5 от 8):**
- `2024-07-01 → 2024-07-01` (1d)
- `2024-11-13 → 2024-11-13` (1d)
- `2024-12-18 → 2025-02-24` (44d)
- `2025-03-12 → 2025-10-09` (128d)
- `2025-11-03 → 2026-12-11` (272d)

### `late_cycle_warning` — Late-cycle warning: SPY ATH + GLD rising + HYG weak
_SPY близо до ATH (-3% или по-добре), GLD +5%+ за 13w, HYG -2%- за 13w._  
**Episodes:** 1 · **Total matching days:** 1 · **History:** 2021-05-17 → 2026-12-11

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 1 | -1.5% | -1.5% | -1.5% | -1.5% | 0% |
| **SPY** | 3m | 1 | -8.3% | -8.3% | -8.3% | -8.3% | 0% |
| **SPY** | 6m | 1 | -8.3% | -8.3% | -8.3% | -8.3% | 0% |
| **USO** | 1m | 1 | +14.3% | +14.3% | +14.3% | +14.3% | 100% |
| **USO** | 3m | 1 | -13.6% | -13.6% | -13.6% | -13.6% | 0% |
| **USO** | 6m | 1 | -13.6% | -13.6% | -13.6% | -13.6% | 0% |
| **GLD** | 1m | 1 | -6.8% | -6.8% | -6.8% | -6.8% | 0% |
| **GLD** | 3m | 1 | -13.9% | -13.9% | -13.9% | -13.9% | 0% |
| **GLD** | 6m | 1 | -13.9% | -13.9% | -13.9% | -13.9% | 0% |
| **TLT** | 1m | 1 | +2.5% | +2.5% | +2.5% | +2.5% | 100% |
| **TLT** | 3m | 1 | +3.5% | +3.5% | +3.5% | +3.5% | 100% |
| **TLT** | 6m | 1 | +3.5% | +3.5% | +3.5% | +3.5% | 100% |

**Episodes (последни 5 от 1):**
- `2026-09-25 → 2026-09-25` (1d)

### `oil_supply_shock` — Oil supply shock (USO 4w > +15%)
_Рядко event — USO +15% за 4 седмици._  
**Episodes:** 10 · **Total matching days:** 101 · **History:** 2021-05-17 → 2026-12-11

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 10 | -0.1% | +0.6% | -7.2% | +7.8% | 60% |
| **SPY** | 3m | 10 | +1.6% | +0.2% | -8.3% | +11.6% | 50% |
| **SPY** | 6m | 10 | -0.5% | -0.6% | -20.8% | +14.2% | 50% |
| **USO** | 1m | 10 | +4.1% | +0.5% | -15.0% | +52.9% | 50% |
| **USO** | 3m | 10 | +9.9% | +6.4% | -20.7% | +52.2% | 60% |
| **USO** | 6m | 10 | +8.4% | -1.4% | -27.6% | +56.3% | 40% |
| **GLD** | 1m | 10 | -1.2% | -1.9% | -8.3% | +11.7% | 20% |
| **GLD** | 3m | 10 | -2.8% | -1.4% | -16.7% | +6.4% | 40% |
| **GLD** | 6m | 10 | -2.9% | -5.9% | -15.2% | +25.0% | 30% |
| **TLT** | 1m | 10 | -2.4% | -2.7% | -6.0% | +2.5% | 10% |
| **TLT** | 3m | 10 | -6.2% | -4.9% | -17.6% | +4.2% | 20% |
| **TLT** | 6m | 10 | -9.2% | -8.1% | -22.3% | +1.2% | 20% |

**Episodes (последни 5 от 10):**
- `2023-07-26 → 2023-08-01` (3d)
- `2025-06-13 → 2025-06-20` (5d)
- `2026-03-03 → 2026-05-19` (36d)
- `2026-07-22 → 2026-08-03` (8d)
- `2026-09-01 → 2026-09-28` (15d)

### `gold_flight` — Flight to gold (GLD 4w > +5%)
_Сериозен gold rally — често risk-off или real-rates compression сигнал._  
**Episodes:** 17 · **Total matching days:** 294 · **History:** 2021-05-17 → 2026-12-11

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 17 | +1.9% | +1.6% | -4.8% | +9.0% | 71% |
| **SPY** | 3m | 17 | +2.8% | +4.2% | -12.6% | +16.2% | 71% |
| **SPY** | 6m | 17 | +6.0% | +8.1% | -14.0% | +21.0% | 76% |
| **USO** | 1m | 17 | +2.4% | -2.2% | -13.0% | +22.9% | 41% |
| **USO** | 3m | 17 | +3.4% | -0.8% | -14.5% | +29.9% | 41% |
| **USO** | 6m | 17 | +13.2% | +2.6% | -12.4% | +87.1% | 71% |
| **GLD** | 1m | 17 | +2.4% | +2.1% | -5.6% | +9.0% | 76% |
| **GLD** | 3m | 17 | +5.5% | +7.2% | -16.8% | +23.6% | 65% |
| **GLD** | 6m | 17 | +9.5% | +9.8% | -15.0% | +43.8% | 71% |
| **TLT** | 1m | 17 | +0.3% | -0.0% | -6.3% | +8.2% | 47% |
| **TLT** | 3m | 17 | -1.5% | -1.1% | -15.3% | +11.9% | 35% |
| **TLT** | 6m | 17 | -4.6% | -1.7% | -21.3% | +7.0% | 35% |

**Episodes (последни 5 от 17):**
- `2025-06-12 → 2025-06-16` (3d)
- `2025-09-03 → 2025-10-24` (38d)
- `2025-11-26 → 2026-03-06` (49d)
- `2026-04-20 → 2026-04-24` (4d)
- `2026-08-07 → 2026-09-03` (19d)

### `dollar_squeeze` — Dollar squeeze (UUP 4w > +2%)
_Доларова сила — често крос-asset stress signal._  
**Episodes:** 21 · **Total matching days:** 321 · **History:** 2021-05-17 → 2026-12-11

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 21 | +0.0% | -0.0% | -8.7% | +7.0% | 48% |
| **SPY** | 3m | 21 | +1.2% | +2.7% | -13.7% | +9.1% | 62% |
| **SPY** | 6m | 21 | +2.1% | +1.3% | -16.4% | +16.9% | 62% |
| **USO** | 1m | 21 | -0.7% | -5.6% | -21.8% | +55.8% | 43% |
| **USO** | 3m | 21 | +2.3% | -1.3% | -13.5% | +64.3% | 43% |
| **USO** | 6m | 21 | +6.6% | -5.2% | -16.0% | +75.1% | 48% |
| **GLD** | 1m | 21 | -1.0% | -0.2% | -12.4% | +7.6% | 43% |
| **GLD** | 3m | 21 | +0.8% | +1.3% | -15.0% | +19.0% | 62% |
| **GLD** | 6m | 21 | +5.7% | +2.7% | -15.8% | +55.5% | 62% |
| **TLT** | 1m | 21 | -0.1% | -0.1% | -5.6% | +5.2% | 48% |
| **TLT** | 3m | 21 | -3.1% | -3.4% | -17.3% | +8.7% | 38% |
| **TLT** | 6m | 21 | -6.1% | -5.3% | -21.4% | +4.6% | 29% |

**Episodes (последни 5 от 21):**
- `2025-10-09 → 2025-11-03` (8d)
- `2026-02-25 → 2026-03-30` (13d)
- `2026-06-05 → 2026-07-01` (13d)
- `2026-09-21 → 2026-10-15` (16d)
- `2026-11-13 → 2026-12-11` (17d)

### `energy_outperformance` — Енергията води (XLE/SPY ratio в нагоре trend)
_XLE/SPY ratio в горните 15% от 52w range — енергията outperform-ва._  
**Episodes:** 0 · **Total matching days:** 0 · **History:** 2021-05-17 → 2026-12-11

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|



---

## 5. Persistent макро аномалии (US + EU + CN)

_Серии, появили се в top_anomalies на macro_state в няколко поредни snapshots. Сегашната history е малка (~2 weeks); pers signal става информативен с time._

### US (9 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **US_PMI_COMPOSITE** | S&P Global US Composite PMI | growth | diffusion_indices | 7 | 2.60 | 2.60 | 2026-11-14 00:00:00 | 2026-12-11 00:00:00 | ✓ |
| **PPIFIS** | PPI — Final Demand (производствени цени) | inflation | headline_measures | 7 | 2.54 | 2.54 | 2026-11-14 00:00:00 | 2026-12-11 00:00:00 | - |
| **LABOR_SHARE_NBS** | Labor share — нефермерски бизнес | labor | labor_share | 7 | 2.10 | 2.25 | 2026-11-14 00:00:00 | 2026-12-11 00:00:00 | ✓ |
| **US_PMI_SVCS** | S&P Global US Services PMI | growth | diffusion_indices | 7 | 2.09 | 2.09 | 2026-11-14 00:00:00 | 2026-12-11 00:00:00 | ✓ |
| **US_PMI_MFG** | S&P Global US Manufacturing PMI | growth | diffusion_indices | 7 | 2.07 | 2.07 | 2026-11-14 00:00:00 | 2026-12-11 00:00:00 | ✓ |
| **BOPGSTB** | Търговско салдо, стоки и услуги (млрд. $) | external | external_trade | 3 | 2.48 | 2.95 | 2026-11-28 00:00:00 | 2026-12-11 00:00:00 | - |
| **HY_OAS** | High Yield спред (HY OAS) | liquidity | credit_spreads | 3 | 2.27 | 2.41 | 2026-11-23 00:00:00 | 2026-12-11 00:00:00 | - |
| **MICH_INFL_1Y** | Инфлационни очаквания (Michigan, 1 година) | inflation | expectations | 1 | 2.16 | 2.16 | 2026-11-14 00:00:00 | 2026-11-14 00:00:00 | - |
| **ICSA** | Нови молби за помощи (седмично) | labor | claims | 1 | 2.15 | 2.15 | 2026-12-05 00:00:00 | 2026-12-05 00:00:00 | ✓ |

### EU (10 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **EA_BUND_2Y** | Bund 2Y benchmark yield | credit | sovereign_yields | 7 | 5.17 | 5.21 | 2026-11-07 00:00:00 | 2026-12-05 00:00:00 | - |
| **EA_OAT_BUND_SPREAD** | OAT-Bund spread (FR-DE 10Y, pp) | credit | sovereign_spreads | 7 | 4.79 | 5.17 | 2026-11-07 00:00:00 | 2026-12-05 00:00:00 | ✓ |
| **FR_10Y** | France 10Y government bond yield | credit | sovereign_yields | 7 | 2.66 | 2.70 | 2026-11-07 00:00:00 | 2026-12-05 00:00:00 | ✓ |
| **EA_TRADE_BALANCE** | Търговски баланс (стоки, извън-ЕА, M€, SCA) | external | external_balance | 7 | 2.30 | 2.32 | 2026-11-07 00:00:00 | 2026-12-05 00:00:00 | - |
| **EA_SELLING_PRICE_EXP** | Очаквания за продажни цени (промишленост, 3m напред) | inflation | sentiment | 7 | 2.24 | 2.28 | 2026-11-07 00:00:00 | 2026-12-05 00:00:00 | - |
| **EA_EMPLOYMENT_PERSONS** | Заетост — брой наети (нац. сметки, EA-20, хил. лица) | labor | employment | 7 | 2.13 | 2.14 | 2026-11-07 00:00:00 | 2026-12-05 00:00:00 | ✓ |
| **DE_10Y** | Germany 10Y Bund yield (Maastricht measure) | credit | sovereign_yields | 7 | 2.08 | 2.25 | 2026-11-07 00:00:00 | 2026-12-05 00:00:00 | ✓ |
| **EA_HICP_ENERGY** | HICP енергия, YoY | inflation | headline_measures | 6 | 2.18 | 2.19 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | - |
| **EA_GOV_INTEREST** | Лихвени плащания на държавата (% от БВП) | fiscal | fiscal | 2 | 2.02 | 2.02 | 2026-11-28 00:00:00 | 2026-12-05 00:00:00 | ✓ |
| **EA_IMPORT_PRICE_ENERGY** | Импортни цени — енергия (индекс 2021=100) | external | input_costs | 1 | 2.00 | 2.00 | 2026-12-05 00:00:00 | 2026-12-05 00:00:00 | - |

### CN (5 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **CN_YOUTH_UNEMPLOYMENT** | Младежка безработица (16-24 г., %) | labor | unemployment | 11 | 2.23 | 2.23 | 2026-11-09 00:00:00 | 2026-12-07 00:00:00 | ✓ |
| **CN_LPR_1Y** | 1-годишен Loan Prime Rate (PBoC) | credit | rates | 9 | 2.53 | 2.53 | 2026-11-09 00:00:00 | 2026-12-07 00:00:00 | ✓ |
| **CN_CGB_10Y** | 10Y China Government Bond yield | credit | rates | 5 | 2.19 | 2.19 | 2026-11-09 00:00:00 | 2026-11-22 00:00:00 | - |
| **CN_GDP_DEFLATOR_Q** | БВП дефлатор (тримесечен, YoY %) | inflation | deflator_quarterly | 5 | 2.15 | 2.15 | 2026-11-26 00:00:00 | 2026-12-07 00:00:00 | - |
| **CN_RE_INVEST_YOY** | Инвестиции в имоти — натрупани от началото на годината (YoY %) | property | investment | 5 | 2.07 | 2.07 | 2026-11-26 00:00:00 | 2026-12-07 00:00:00 | ✓ |



---

## 6. US Macro State — пълен snapshot

**Дата:** 2026-12-11 00:00:00 · **Generated:** 2026-12-11 11:23:56.160041+00:00

**Режим:** `transition` (Преходно / смесено)  
**Primary driver:** `none`

### Lens scores
| Lens | Score | Direction | Breadth % | N anomalies | N new extremes |
|---|---:|---|---:|---:|---:|
| **labor** | 44.9 | mixed | 44.4% | 1 | 1 |
| **growth** | 50.1 | mixed | 44.0% | 3 | 3 |
| **inflation** | 40.0 | mixed | 38.9% | 2 | 1 |
| **liquidity** | 36.8 | contracting | 26.3% | 1 | 0 |
| **external** | 20.2 | contracting | 0.0% | 0 | 0 |

### Top anomalies (7 серии)
| Series ID | Name BG | Lens | Peer group | Z | Direction | Value | Last obs | NEW-EXT |
|---|---|---|---|---:|---|---:|---|:---:|
| **BOPGSTB** | Търговско салдо, стоки и услуги (млрд. $) | external | external_trade | -2.95 | down | -120267.00 | 2026-10-01 | - |
| **US_PMI_COMPOSITE** | S&P Global US Composite PMI | growth | diffusion_indices | +2.60 | up | 58.40 | 2026-09-01 | ✓ max |
| **PPIFIS** | PPI — Final Demand (производствени цени) | inflation | headline_measures | +2.54 | up | 6.52 | 2026-10-01 | - |
| **LABOR_SHARE_NBS** | Labor share — нефермерски бизнес | labor, inflation | labor_share | -2.25 | down | 93.28 | 2026-07-01 | ✓ min |
| **US_PMI_SVCS** | S&P Global US Services PMI | growth | diffusion_indices | +2.09 | up | 58.80 | 2026-09-01 | ✓ max |
| **US_PMI_MFG** | S&P Global US Manufacturing PMI | growth | diffusion_indices | +2.07 | up | 55.90 | 2026-09-01 | ✓ max |
| **HY_OAS** | High Yield спред (HY OAS) | liquidity | credit_spreads | +2.02 | up | 3.65 | 2026-12-09 | - |

### Narrative hints от макро лещите
- **BOPGSTB**: Census/BEA, месечно. Дефицитът расте и при силно вътрешно търсене, затова посоката е U около собствената норма.
- **US_PMI_COMPOSITE**: Markit композит — global benchmark, complement към ISM. Flash + final estimates.
- **PPIFIS**: Производствени цени → consumer prices с 1-3 месечен lag. Водещ за CPI при трендови промени.
- **LABOR_SHARE_NBS**: BLS productivity data. Cyclical fluctuations, но структурният trend е низходящ.
- **US_PMI_SVCS**: Markit services — global comparable. ISM Services има различна methodology.
- **US_PMI_MFG**: Markit mfg — comparable cross-country. ISM е US-only.
- **HY_OAS**: Risk premium на junk bonds. Spikes предхождат equity volatility и рецесионен стрес. < 300 bps = risk-on; > 800 bps = distress.

### Cross-lens divergences (6 entries)
- 🔔 **?**
  - `pair_id`: stagflation_test
  - `name_bg`: Labor tightness × Inflation pressure
  - `question_bg`: Дали labor tightness потвърждава inflation pressure (стагфлация)?
  - `state`: transition
  - `interpretation`: Transition — signals not aligned; watch next releases.
  - `slot_a_label`: Labor tightness
  - `slot_b_label`: Inflation pressure
  - `breadth_a`: 0.4
  - `breadth_b`: 0.833
  - `state_raw`: both_up
  - `breadth_a_raw`: 0.9
  - `breadth_b_raw`: 0.833
- 🔔 **?**
  - `pair_id`: growth_labor_lead_lag
  - `name_bg`: Hard activity × Labor claims
  - `question_bg`: Дали hard activity и labor market следват едно тенденция?
  - `state`: transition
  - `interpretation`: Mixed — waiting for clarification.
  - `slot_a_label`: Hard activity
  - `slot_b_label`: Labor market (claims inverted)
  - `breadth_a`: 0.6
  - `breadth_b`: 0.667
  - `state_raw`: transition
  - `breadth_a_raw`: 0.6
  - `breadth_b_raw`: 0.667
- 🔔 **?**
  - `pair_id`: inflation_anchoring
  - `name_bg`: Realized CPI × Expectations
  - `question_bg`: Дали expectations следват realized inflation, или стоят anchored?
  - `state`: both_up
  - `interpretation`: De-anchoring in progress — expectations следват realized up.
  - `slot_a_label`: Realized inflation
  - `slot_b_label`: Inflation expectations
  - `breadth_a`: 0.833
  - `breadth_b`: 1.0
  - `state_raw`: both_up
  - `breadth_a_raw`: 0.833
  - `breadth_b_raw`: 1.0
- 🔔 **?**
  - `pair_id`: credit_policy_transmission
  - `name_bg`: Credit spreads × Policy rates
  - `question_bg`: Дали credit следва policy направление — transmission intact?
  - `state`: transition
  - `interpretation`: Mixed transmission.
  - `slot_a_label`: Credit stress
  - `slot_b_label`: Policy tightening
  - `breadth_a`: 0.5
  - `breadth_b`: 0.667
  - `state_raw`: transition
  - `breadth_a_raw`: 0.5
  - `breadth_b_raw`: 0.667
- 🔔 **?**
  - `pair_id`: sentiment_vs_hard_data
  - `name_bg`: Consumer sentiment × Hard activity
  - `question_bg`: Дали sentiment потвърждава hard data, или има разминаване?
  - `state`: transition
  - `interpretation`: Monitoring — divergence typical в political transitions.
  - `slot_a_label`: Consumer sentiment
  - `slot_b_label`: Hard activity
  - `breadth_a`: 0.667
  - `breadth_b`: 0.6
  - `state_raw`: transition
  - `breadth_a_raw`: 0.667
  - `breadth_b_raw`: 0.6
- 🔔 **?**
  - `pair_id`: model_vs_market
  - `name_bg`: Model-implied × Market-implied inflation
  - `question_bg`: Дали underlying persistence и market pricing-а са съгласни за инфлацията?
  - `state`: a_down_b_up
  - `interpretation`: Модел cools, пазар pricing-ва inflation — market overestimating; dovish contrarian setup.
  - `slot_a_label`: Модел (sticky inflation)
  - `slot_b_label`: Пазар (breakevens + survey)
  - `breadth_a`: 0.333
  - `breadth_b`: 1.0
  - `state_raw`: a_down_b_up
  - `breadth_a_raw`: 0.333
  - `breadth_b_raw`: 1.0

### Executive narrative
> Сигналите са в преход — няма доминираща конфигурация. Следващите 2-3 релиза ще ориентират посоката. Най-отклонена леща: Инфлация и цени — breadth 74% (разширяване), 2 аномалии, 1 нови екстремума. За наблюдение следващия релиз: US_PMI_COMPOSITE, LABOR_SHARE_NBS, US_PMI_SVCS (нови 5-годишни екстремуми).

### Supporting signals
- Най-силна аномалия: BOPGSTB z=-2.95
- 4 нови екстремуми в top-7 (lookback 5г.)
- Активни двойки: Inflation anchoring=both_up; model_vs_market=a_down_b_up



---

## 7. EU Macro State — пълен snapshot

**Дата:** 2026-12-05 00:00:00 · **Generated:** 2026-12-05 11:10:23.449833+00:00

**Режим:** `disinflation_cooling` (Дезинфлация и охлаждане)  
**Primary driver:** `stagflation_test`

### Lens scores
| Lens | Score | Direction | Breadth % | N anomalies | N new extremes |
|---|---:|---|---:|---:|---:|
| **labor** | 36.8 | contracting | 28.6% | 1 | 1 |
| **growth** | 42.3 | mixed | 25.0% | 1 | 0 |
| **inflation** | 42.8 | mixed | 50.0% | 1 | 0 |
| **credit** | 37.9 | mixed | 36.8% | 4 | 2 |
| **external** | 56.7 | mixed | 50.0% | 2 | 0 |

### Top anomalies (9 серии)
| Series ID | Name BG | Lens | Peer group | Z | Direction | Value | Last obs | NEW-EXT |
|---|---|---|---|---:|---|---:|---|:---:|
| **EA_OAT_BUND_SPREAD** | OAT-Bund spread (FR-DE 10Y, pp) | credit | sovereign_spreads | +5.17 | up | 1.47 | 2026-10-01 | ✓ max |
| **EA_BUND_2Y** | Bund 2Y benchmark yield | credit | sovereign_yields | +4.91 | up | 3.34 | 2026-11-01 | - |
| **FR_10Y** | France 10Y government bond yield | credit | sovereign_yields | +2.70 | up | 4.89 | 2026-10-01 | ✓ max |
| **EA_TRADE_BALANCE** | Търговски баланс (стоки, извън-ЕА, M€, SCA) | external | external_balance | -2.32 | down | -8677.60 | 2026-09-01 | - |
| **EA_SELLING_PRICE_EXP** | Очаквания за продажни цени (промишленост, 3m напред) | inflation, growth | sentiment | +2.15 | up | 25.00 | 2026-11-01 | - |
| **EA_EMPLOYMENT_PERSONS** | Заетост — брой наети (нац. сметки, EA-20, хил. лица) | labor | employment | -2.14 | down | 0.37 | 2026-07-01 | ✓ min |
| **DE_10Y** | Germany 10Y Bund yield (Maastricht measure) | credit | sovereign_yields | +2.06 | up | 3.42 | 2026-10-01 | - |
| **EA_GOV_INTEREST** | Лихвени плащания на държавата (% от БВП) | fiscal | fiscal | +2.02 | up | 2.40 | 2026-04-01 | ✓ max |
| **EA_IMPORT_PRICE_ENERGY** | Импортни цени — енергия (индекс 2021=100) | external | input_costs | +2.00 | up | 70.25 | 2026-10-01 | - |

### Narrative hints от макро лещите
- **EA_OAT_BUND_SPREAD**: Core-but-not-DE EA stress proxy. Captures France-specific stress (e.g., 2024 budget crisis).
- **EA_BUND_2Y**: EA-aggregate 2Y yield. Curve slope (10Y-2Y) проксира policy expectations и recession risk.
- **FR_10Y**: France sovereign yield — компонент на OAT-Bund spread. Core-but-not-DE EA stress indicator.
- **EA_TRADE_BALANCE**: Стоковият баланс с третите страни. Срив към дефицит (2022) = енергийната сметка изпреварва износа. Полярност +1.
- **EA_SELLING_PRICE_EXP**: Forward-looking inflation сигнал от business side — мениджърите казват дали ще вдигат цени. Изпреварва HICP с 3-6 месеца.
- **EA_EMPLOYMENT_PERSONS**: Домашна концепция за заетост (брой наети) от тримесечните нац. сметки. Допълва employment RATE (EA_LFS_EMP) с обемен сигнал — същата полярност. De-singleton-ва employment.
- **DE_10Y**: Germany 10Y, Maastricht-criterion measure. Reference за BTP-Bund / OAT-Bund spread изчисления.
- **EA_GOV_INTEREST**: Без сезонно изглаждане (Евростат не дава SCA). Повече лихви е по-зле за бюджета.
- **EA_IMPORT_PRICE_ENERGY**: Шок-сензорът: вносната енергия е първопричината за 2022 срива. Най-волатилният компонент на входните разходи. Полярност −1.

### Cross-lens divergences (7 entries)
- 🔔 **?**
  - `pair_id`: stagflation_test
  - `name_bg`: Стагфлационен тест
  - `question_bg`: Заплатите ли движат услугите нагоре?
  - `state`: both_down
  - `interpretation`: Дезинфлация broad-based: и заплати, и базова отстъпват. ЕЦБ има пространство за политика.
  - `slot_a_label`: Натиск от заплати
  - `slot_b_label`: Базова/услуги инфлация
  - `breadth_a`: 0.0
  - `breadth_b`: 0.0
  - `state_raw`: a_up_b_down
  - `breadth_a_raw`: 1.0
  - `breadth_b_raw`: 0.0
- 🔔 **?**
  - `pair_id`: ecb_transmission
  - `name_bg`: Трансмисия на ЕЦБ политиката
  - `question_bg`: ЕЦБ hike-овете стигат ли до банковото кредитиране?
  - `state`: transition
  - `interpretation`: Смесена картина — типично около policy turning points.
  - `slot_a_label`: Политика (реална лихва + баланс)
  - `slot_b_label`: Банково кредитиране (свиване)
  - `breadth_a`: 1.0
  - `breadth_b`: 0.5
  - `state_raw`: transition
  - `breadth_a_raw`: 1.0
  - `breadth_b_raw`: 0.5
- 🔔 **?**
  - `pair_id`: fragmentation_risk
  - `name_bg`: Фрагментационен риск
  - `question_bg`: ЕЦБ hike-овете разширяват ли периферните spreads?
  - `state`: both_up
  - `interpretation`: Fragmentation risk: hike-овете разширяват periphery spreads. Ако упорства — TPI activation candidate. 2011-2012 patron.
  - `slot_a_label`: Политика (реална лихва + баланс)
  - `slot_b_label`: Sovereign spreads (BTP/OAT-Bund)
  - `breadth_a`: 1.0
  - `breadth_b`: 1.0
  - `state_raw`: both_up
  - `breadth_a_raw`: 1.0
  - `breadth_b_raw`: 1.0
- 🔔 **?**
  - `pair_id`: inflation_anchoring
  - `name_bg`: Закотвеност на инфлационните очаквания
  - `question_bg`: Headline отскача — очакванията остават ли закотвени?
  - `state`: both_down
  - `interpretation`: Дезинфлация + expectations отстъпват — disinflation traction (BUT ниски expectations = deflation risk, ако < 1.5%).
  - `slot_a_label`: Реализирана headline инфлация
  - `slot_b_label`: SPF дългосрочни очаквания
  - `breadth_a`: 0.333
  - `breadth_b`: 0.0
  - `state_raw`: both_down
  - `breadth_a_raw`: 0.333
  - `breadth_b_raw`: 0.0
- 🔔 **?**
  - `pair_id`: pipeline_inflation
  - `name_bg`: Pipeline инфлация
  - `question_bg`: PPI води ли core inflation?
  - `state`: insufficient_data
  - `interpretation`: Insufficient data в една от двете групи.
  - `slot_a_label`: PPI междинни стоки
  - `slot_b_label`: Core инфлация (HICP)
  - `breadth_a`: None
  - `breadth_b`: 0.0
  - `state_raw`: insufficient_data
  - `breadth_a_raw`: None
  - `breadth_b_raw`: 0.0
- 🔔 **?**
  - `pair_id`: sentiment_vs_hard_data
  - `name_bg`: Очаквания срещу твърди данни
  - `question_bg`: Sentiment отразява ли реалната икономика?
  - `state`: transition
  - `interpretation`: Sentiment turn обикновено leads hard data 3-6mo.
  - `slot_a_label`: Sentiment (ESI, confidence)
  - `slot_b_label`: Hard activity (IP, retail, GDP)
  - `breadth_a`: 0.444
  - `breadth_b`: 0.5
  - `state_raw`: transition
  - `breadth_a_raw`: 0.444
  - `breadth_b_raw`: 1.0
- 🔔 **?**
  - `pair_id`: growth_labor_lead_lag
  - `name_bg`: Растеж срещу труд (lead-lag)
  - `question_bg`: Активността и пазарът на труда движат ли се заедно?
  - `state`: transition
  - `interpretation`: Смесена картина — изчакай alignment на двата блока.
  - `slot_a_label`: Твърда активност (IP, retail, GDP)
  - `slot_b_label`: Пазар на труда (сила)
  - `breadth_a`: 0.5
  - `breadth_b`: 0.0
  - `state_raw`: a_up_b_down
  - `breadth_a_raw`: 1.0
  - `breadth_b_raw`: 0.25

### Executive narrative
> Синхронно охлаждане — labor и инфлация отстъпват заедно. Рискът се мести към overshooting, ако claims ускорят. Най-отклонена леща: Инфлация и цени — breadth 11% (свиване), 1 аномалии, 0 нови екстремума. За наблюдение следващия релиз: EA_OAT_BUND_SPREAD, FR_10Y (нови 5-годишни екстремуми).

### Supporting signals
- Най-силна аномалия: EA_OAT_BUND_SPREAD z=+5.17 · NEW-5Y-MAX
- 4 нови екстремуми в top-9 (lookback 5г.)
- Активни двойки: Stagflation test=both_down; fragmentation_risk=both_up; Inflation anchoring=both_down



---

## 8. CN Macro State — пълен snapshot

**Дата:** 2026-12-07 00:00:00 · **Generated:** NaT

**Режим:** `deteriorating` (ВЛОШАВАЩ СЕ)  
**Primary driver:** `None`

### Lens scores
| Lens | Score | Direction | Breadth % | N anomalies | N new extremes |
|---|---:|---|---:|---:|---:|
| **growth** | 32.2 | contracting | -% | - | - |
| **inflation** | 46.6 | mixed | -% | - | - |
| **labor** | 51.6 | mixed | -% | - | - |
| **credit** | 40.9 | mixed | -% | - | - |
| **property** | 19.5 | contracting | -% | - | - |

### Top anomalies (4 серии)
| Series ID | Name BG | Lens | Peer group | Z | Direction | Value | Last obs | NEW-EXT |
|---|---|---|---|---:|---|---:|---|:---:|
| **CN_LPR_1Y** | 1-годишен Loan Prime Rate (PBoC) | credit | rates | -2.53 | down | 3.00 | 2026-11-20 | ✓ min |
| **CN_YOUTH_UNEMPLOYMENT** | Младежка безработица (16-24 г., %) | labor | unemployment | +2.23 | up | 15.79 | 2025-12-31 | ✓ max |
| **CN_GDP_DEFLATOR_Q** | БВП дефлатор (тримесечен, YoY %) | inflation | deflator_quarterly | +2.15 | up | 1.50 | 2026-09-30 | - |
| **CN_RE_INVEST_YOY** | Инвестиции в имоти — натрупани от началото на годината (YoY %) | property | investment | -2.07 | down | -21.60 | 2026-10-01 | ✓ min |

### Narrative hints от макро лещите
- **CN_LPR_1Y**: Замества benchmark lending rate от 2019. Главен policy signal.
- **CN_YOUTH_UNEMPLOYMENT**: Рекорд 21.3% юни 2023. НБС спря публикуването за 6 месеца. Структурен проблем — образователна система произвежда повече дипломирани, отколкото пазарът може да абсорбира.
- **CN_GDP_DEFLATOR_Q**: Имплицитен дефлатор = номинален YoY − реален YoY (от НБС тримесечни данни). Отрицателен 12 поредни тримесечия (2Q2023–1Q2026) → debt-deflation. Ключов falsifier сигнал за recessionary режима.
- **CN_RE_INVEST_YOY**: НБС (чрез chinadata.live). ВНИМАНИЕ: това е темп от началото на годината (YTD), не месечен; през годината се изглажда и се нулира всеки януари/февруари. Дълбок и устойчив спад.

### Cross-lens divergences (3 entries)
- 🔔 **?**
  - `pair_id`: credit_real_economy
  - `name_bg`: Кредитна експанзия × Реален сектор
  - `question_bg`: Превръща ли се кредитът в реална инвестиция, или ликвидността засяда (debt-deflation)?
  - `state`: transition
  - `interpretation`: Преход — кредит и реален сектор не са ясно aligned; чакай следващ TSF/FAI print.
  - `slot_a_label`: Кредитна експанзия
  - `slot_b_label`: Имоти и инвестиции
  - `breadth_a`: 0.4
  - `breadth_b`: 0.5
- 🔔 **?**
  - `pair_id`: monetary_inflation_trap
  - `name_bg`: Монетарно разхлабване × Инфлация
  - `question_bg`: Води ли разхлабването на PBoC до инфлация, или политиката бута в дефлация (policy trap)?
  - `state`: a_up_b_down
  - `interpretation`: Policy trap — PBoC разхлабва, но инфлацията пада/е в дефлация. Трансмисията е счупена (Japan-style): по-ниските лихви не вдигат цените при deleveraging.
  - `slot_a_label`: Монетарно разхлабване
  - `slot_b_label`: Инфлация
  - `breadth_a`: 0.75
  - `breadth_b`: 0.0
- 🔔 **?**
  - `pair_id`: external_domestic_balance
  - `name_bg`: Външно търсене × Вътрешна активност
  - `question_bg`: Балансиран ли е растежът, или Китай зависи от износа при слабо вътрешно търсене?
  - `state`: insufficient_data
  - `interpretation`: Insufficient data в една от двете групи.
  - `slot_a_label`: Външно търсене
  - `slot_b_label`: Вътрешна активност
  - `breadth_a`: None
  - `breadth_b`: 0.0

### Executive narrative
> Претеглен композитен macro score 38.9/100 → режим „ВЛОШАВАЩ СЕ“ (6/6 лещи). 6 лещи, 4 flagged аномалии, 3 cross-lens двойки.



---

## 9. VRM — пълен текущ snapshot

### VRM (жив мозък — data-core overlay)
| Field | Value |
|---|---|
| `date` | 2026-12-04 |
| `as_of` | 2026-12-04 |
| `regime` | REFLATION |
| `alignment_score` | 3.0 |
| `gms_score` | 0.0 |
| `gms_max` | 8 |
| `gms_tier` | LOW |
| `ks_status` | active |

_4W GAP панелът (spy_4w..iwm_4w), `signal` и KS variant/portfolio етикетите нямат жив източник — ръчната серия (vrm_week) е пенсионирана 07.2026._



---

## 10. Rotation events — US + EU, пълни списъци

### US (period: 2026-12-04 → 2026-12-10)

**stable_winner (1m):** +9 entered, -4 exited
  - **Entered:** APA, CASY, D, DAL, HLT, LLY, MAR, TRGP, VTRS _(включително 2 за първи път в историята: D, TRGP)_
  - **Exited:** EBAY, NUE, PSX, STX

**stable_winner (3m):** +6 entered, -5 exited
  - **Entered:** APA, DD, EVRG, GL, KO, TRGP _(включително 1 за първи път в историята: TRGP)_
  - **Exited:** EXPD, IRM, NUE, STX, WDC

**quality_dip (1m):** +5 entered, -12 exited
  - **Entered:** EBAY, NUE, ODFL, PSX, STX _(включително 1 за първи път в историята: ODFL)_
  - **Exited:** APA, CASY, D, DAL, HLT, HWM, JNJ, LLY, MAR, NEE, TRGP, VTRS

**quality_dip (3m):** +6 entered, -9 exited
  - **Entered:** EXPD, IRM, NUE, ODFL, STX, WDC _(включително 2 за първи път в историята: EXPD, ODFL)_
  - **Exited:** APA, DD, EVRG, GL, HWM, JNJ, KO, NEE, TRGP

**faded_bounce (1m):** +10 entered, -15 exited
  - **Entered:** AZO, BX, DPZ, KKR, KMB, LDOS, PEG, ROL, TDG, VRSK _(включително 1 за първи път в историята: ROL)_
  - **Exited:** AMT, AXON, BSX, DASH, FDS, GEHC, ISRG, MKC, NRG, PODD, RMD, STZ, TTD, UHS, ZTS

**faded_bounce (3m):** +0 entered, -5 exited
  - **Exited:** ARES, CMG, EQT, EXE, STZ

### EU (period: 2026-12-04 → 2026-12-07)

**stable_winner (1m):** +7 entered, -8 exited
  - **Entered:** AIXA.DE, BMPS.MI, GL9.IR, METSO.HE, NDX1.DE, RBI.VI, REP.MC _(включително 1 за първи път в историята: BMPS.MI)_
  - **Exited:** ASML.AS, BEZ.L, COFB.BR, GLEN.L, NESTE.HE, PKO.WA, PUM.DE, SWED-A.ST

**stable_winner (3m):** +7 entered, -1 exited
  - **Entered:** A5G.IR, ABN.AS, BMPS.MI, ELE.MC, TIT.MI, VWS.CO, ZEG.L _(включително 1 за първи път в историята: BMPS.MI)_
  - **Exited:** ING.WA

**quality_dip (1m):** +8 entered, -8 exited
  - **Entered:** ASML.AS, BEZ.L, COFB.BR, GLEN.L, NESTE.HE, PKO.WA, PUM.DE, SWED-A.ST _(включително 1 за първи път в историята: PKO.WA)_
  - **Exited:** AIXA.DE, BAMI.MI, BMPS.MI, GL9.IR, METSO.HE, NDX1.DE, RBI.VI, REP.MC

**quality_dip (3m):** +1 entered, -8 exited
  - **Entered:** ING.WA
  - **Exited:** A5G.IR, ABN.AS, BAMI.MI, BMPS.MI, ELE.MC, TIT.MI, VWS.CO, ZEG.L

**faded_bounce (1m):** +7 entered, -4 exited
  - **Entered:** BEI.DE, BWY.L, HEI.DE, ICG.L, MNDI.L, SAP.DE, WISE.L
  - **Exited:** DGE.L, GFC.PA, MRO.L, SQN.SW

**faded_bounce (3m):** +2 entered, -5 exited
  - **Entered:** PRX.AS, SAMPO.HE
  - **Exited:** DGE.L, EL.PA, EQT.ST, GFC.PA, MRO.L



---

## 11. COT positioning — текуща картина (cot_monitor)

### COT Monitor (38 markets) (snapshot: 2026-12-01 00:00:00)
_Percentile = пълна история, N седмици (`hist_weeks`) — несравним между пазари._
| Market | Asset class | Net position | Net % | Percentile (пълна история) | Ист. седмици | Weekly change |
|---|---|---:|---:|---:|---:|---:|
| **soymeal** | Commodities | 150741 | 98.8 | 98.8 | 1069 | 39073 |
| **rbob** | Commodities | 73407 | 83.3 | 83.3 | 1069 | -13556 |
| **bitcoin** | Crypto | -868 | 81.2 | 81.2 | 452 | 1723 |
| **sugar** | Commodities | 157366 | 78.2 | 78.2 | 1069 | -66529 |
| **cotton** | Commodities | 57831 | 76.3 | 76.3 | 1069 | 4683 |
| **soybeans** | Commodities | 127402 | 74.6 | 74.6 | 1069 | -5397 |
| **russell** | US Equities | -31168 | 64.1 | 64.1 | 605 | 23912 |
| **sp500** | US Equities | -248360 | 63.9 | 63.9 | 1069 | 123958 |
| **copper** | Commodities | 18215 | 63.9 | 63.9 | 1069 | -16229 |
| **gbpfx** | FX | 20693 | 59.3 | 59.3 | 1069 | -5970 |
| **vix** | Volatility | -35622 | 55.0 | 55.0 | 1028 | -4143 |
| **jpy** | FX | -25512 | 52.5 | 52.5 | 1069 | -10695 |
| **dxy** | FX | -1546 | 50.0 | 50.0 | 1069 | -4857 |
| **aud** | FX | 9621 | 47.5 | 47.5 | 1069 | -40485 |
| **us30y** | Rates | -102561 | 45.0 | 45.0 | 1069 | 63696 |
| **cattle** | Commodities | 45983 | 40.0 | 40.0 | 1069 | -5709 |
| **coffee** | Commodities | 2660 | 39.7 | 39.7 | 1069 | -6945 |
| **nasdaq** | US Equities | -18061 | 37.3 | 37.3 | 1069 | -28134 |
| **heatingoil** | Commodities | 7449 | 37.0 | 37.0 | 1069 | 329 |
| **brent** | Commodities | 2601 | 35.7 | 35.7 | 252 | -1035 |
| **gold** | Commodities | 92562 | 35.6 | 35.6 | 1069 | -11735 |
| **soyoil** | Commodities | -4168 | 31.2 | 31.2 | 1069 | -44545 |
| **eurfx** | FX | -62701 | 25.5 | 25.5 | 1069 | 15858 |
| **us2y** | Rates | -1174419 | 19.9 | 19.9 | 1069 | 276473 |
| **chf** | FX | -12055 | 19.0 | 19.0 | 1069 | 4790 |
| **corn** | Commodities | -108370 | 18.1 | 18.1 | 1069 | -85470 |
| **wheat** | Commodities | -85003 | 13.1 | 13.1 | 1069 | 3723 |
| **us5y** | Rates | -2208538 | 11.0 | 11.0 | 1069 | 106978 |
| **cocoa** | Commodities | -17641 | 9.3 | 9.3 | 1069 | -3427 |
| **usultra10y** | Rates | -351939 | 9.1 | 9.1 | 559 | -93838 |
| **silver** | Commodities | -2670 | 9.1 | 9.1 | 1069 | -5335 |
| **platinum** | Commodities | -5606 | 8.9 | 8.9 | 1069 | -4530 |
| **cad** | FX | -64356 | 8.8 | 8.8 | 1069 | 21946 |
| **wti** | Commodities | 60800 | 8.1 | 8.1 | 1069 | -24503 |
| **natgas** | Commodities | -250575 | 0.9 | 0.9 | 1069 | -26080 |
| **us10y** | Rates | -2468464 | 0.5 | 0.5 | 1069 | -206154 |
| **hogs** | Commodities | -48863 | 0.5 | 0.5 | 1069 | 1629 |
| **palladium** | Commodities | -17488 | 0.1 | 0.1 | 1069 | -2125 |



---

## 12. Momentum leaders (SP500 + STOXX600)

### SP500 momentum top 20
| Rank | Symbol | Sector | Mom score | 1m | 3m | 6m | 12m | Sharpe | Drawdown |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **MRNA** | Healthcare | 97.4 | -0.5% | 73.4% | 402.9% | 788.2% | 1.64 | -34.2% |
| 2 | **SN** | Consumer Cyclical | 95.5 | 8.5% | 53.1% | 94.1% | 110.3% | 1.85 | -25.7% |
| 3 | **PANW** | Technology | 91.7 | 40.0% | 38.2% | 63.5% | 67.4% | 1.48 | -35.1% |
| 4 | **OKTA** | Technology | 90.1 | 14.5% | 22.6% | 73.8% | 103.2% | 1.12 | -33.1% |
| 5 | **CRL** | Healthcare | 89.1 | -2.7% | 20.9% | 78.9% | 85.9% | 1.14 | -33.9% |
| 6 | **HAS** | Consumer Cyclical | 86.3 | -1.1% | 31.6% | 44.9% | 56.0% | 1.20 | -27.3% |
| 7 | **BIIB** | Healthcare | 86.2 | 19.0% | 38.8% | 50.8% | 44.0% | 1.29 | -14.3% |
| 8 | **CRWD** | Technology | 86.1 | 9.0% | 19.0% | 42.3% | 74.3% | 0.98 | -37.2% |
| 9 | **AMGN** | Healthcare | 85.0 | 2.9% | 26.9% | 36.1% | 51.3% | 1.37 | -16.6% |
| 10 | **REGN** | Healthcare | 84.9 | 14.0% | 33.6% | 71.0% | 32.8% | 1.11 | -25.9% |
| 11 | **RVTY** | Healthcare | 84.3 | -6.2% | 20.0% | 47.0% | 61.3% | 0.92 | -30.1% |
| 12 | **VTRS** | Healthcare | 84.3 | -4.1% | 21.1% | 23.5% | 90.7% | 1.80 | -19.0% |
| 13 | **LH** | Healthcare | 83.4 | 3.0% | 22.6% | 44.3% | 44.8% | 1.47 | -13.4% |
| 14 | **GILD** | Healthcare | 82.4 | -0.5% | 19.0% | 36.8% | 46.7% | 1.22 | -21.6% |
| 15 | **CBOE** | Financial Services | 82.2 | 4.5% | 35.7% | 29.2% | 45.2% | 1.00 | -36.7% |
| 16 | **SWK** | Industrials | 81.6 | -9.2% | 18.5% | 28.4% | 67.0% | 0.98 | -26.1% |
| 17 | **P** | Technology | 81.5 | 11.4% | 15.7% | 63.9% | 45.4% | 0.61 | -41.4% |
| 18 | **BDX** | Healthcare | 81.2 | -3.2% | 15.7% | 40.5% | 46.0% | 1.14 | -23.1% |
| 19 | **TGT** | Consumer Defensive | 81.1 | 3.1% | 7.7% | 27.6% | 78.8% | 1.81 | -12.9% |
| 20 | **MSI** | Technology | 80.8 | 3.8% | 17.7% | 34.1% | 43.7% | 1.40 | -20.8% |

### STOXX600 momentum top 20
| Rank | Symbol | Sector | Mom score | 1m | 3m | 6m | 12m | Sharpe | Drawdown |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **ALE.WA** | Consumer Cyclical | 95.1 | 16.2% | 52.3% | 102.4% | 92.5% | 2.55 | -26.4% |
| 2 | **GMAB.CO** | Healthcare | 93.8 | 14.8% | 92.8% | 158.2% | 78.3% | 1.54 | -32.3% |
| 3 | **BME.L** | Consumer Cyclical | 92.4 | 26.6% | 58.2% | 80.0% | 70.2% | 1.66 | -19.8% |
| 4 | **LPP.WA** | Consumer Cyclical | 90.9 | 23.9% | 57.9% | 53.5% | 66.2% | 1.79 | -24.2% |
| 5 | **BFT.WA** | Industrials | 90.8 | 12.2% | 32.8% | 55.9% | 77.0% | 2.29 | -17.4% |
| 6 | **TECN.SW** | Healthcare | 90.3 | -5.0% | 25.8% | 64.0% | 97.3% | 1.50 | -28.4% |
| 7 | **ORNBV.HE** | Healthcare | 89.8 | 5.5% | 35.1% | 55.2% | 69.2% | 1.78 | -12.2% |
| 8 | **DSFIR.AS** | Basic Materials | 87.9 | 0.1% | 22.1% | 58.5% | 72.9% | 1.68 | -24.8% |
| 9 | **BPT.L** | Financial Services | 86.3 | 6.2% | 39.2% | 74.7% | 43.8% | 0.95 | -27.0% |
| 10 | **SOON.SW** | Healthcare | 86.0 | 2.8% | 29.9% | 55.4% | 48.5% | 1.51 | -24.4% |
| 11 | **ERF.PA** | Healthcare | 85.8 | 2.1% | 27.7% | 41.3% | 58.8% | 1.66 | -20.4% |
| 12 | **DEMANT.CO** | Healthcare | 85.4 | -5.6% | 21.6% | 41.5% | 72.0% | 1.32 | -24.8% |
| 13 | **LOTB.BR** | Consumer Defensive | 85.3 | 5.7% | 21.8% | 26.3% | 85.8% | 2.72 | -11.1% |
| 14 | **BAYN.DE** | Healthcare | 84.2 | -1.7% | 11.8% | 54.3% | 69.3% | 1.24 | -30.6% |
| 15 | **SIGN.SW** | Basic Materials | 83.8 | 5.6% | 20.0% | 37.5% | 65.0% | 1.37 | -18.1% |
| 16 | **FRO.OL** | Energy | 83.1 | 6.4% | 11.2% | 35.3% | 91.3% | 1.57 | -26.2% |
| 17 | **SOP.PA** | Technology | 82.9 | 4.1% | 27.3% | 41.9% | 47.9% | 0.95 | -29.3% |
| 18 | **MOH.AT** | Energy | 82.8 | 3.5% | -2.4% | 60.7% | 119.5% | 2.27 | -23.6% |
| 19 | **KRZ.IR** | Consumer Defensive | 82.4 | 8.2% | 29.5% | 44.2% | 35.5% | 1.49 | -20.4% |
| 20 | **OCTV-SDB.ST** | Technology | 81.8 | 14.8% | 31.5% | 27.9% | -% | 1.58 | -20.5% |



---

## 13. Stock Selection — top 15 + bottom 5 (composite score)

### Top 15 (composite score)
| Rank | Ticker | Sector | Composite | Trend | Quality | Value | Risk | 52w ret | P/E | ROE |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | **SNDK** | Information Technology | 2.161 | 2.071 | 1.671 | 1.795 | -0.137 | - | 5.2 | +141.2% |
| 2 | **EIX** | Utilities | 1.672 | 0.314 | 0.887 | 2.921 | -0.831 | - | 6.6 | +18.8% |
| 3 | **CF** | Materials | 1.609 | 1.460 | 1.276 | 1.375 | 0.531 | - | 8.2 | +30.9% |
| 4 | **MO** | Consumer Staples | 1.520 | 1.287 | 1.833 | 0.700 | -0.061 | - | 15.9 | - |
| 5 | **MU** | Information Technology | 1.444 | 1.935 | 1.165 | 0.684 | -0.474 | - | 9.5 | +88.3% |
| 6 | **HST** | Real Estate | 1.346 | 2.071 | 0.346 | 1.210 | -0.270 | - | 18.7 | +14.2% |
| 7 | **NEM** | Materials | 1.253 | 0.327 | 1.792 | 0.900 | 0.470 | - | 12.6 | +27.3% |
| 8 | **APA** | Energy | 1.207 | 1.173 | 1.169 | 0.740 | 0.206 | - | 7.1 | +33.3% |
| 9 | **MAS** | Industrials | 1.169 | 1.343 | 0.584 | 1.134 | -0.274 | - | 18.0 | - |
| 10 | **MPC** | Energy | 1.143 | 1.575 | 0.335 | 1.140 | -1.037 | - | 7.1 | +60.5% |
| 11 | **DVA** | Health Care | 1.133 | 1.010 | 0.186 | 1.756 | -1.364 | - | 12.1 | +96.8% |
| 12 | **VLO** | Energy | 1.131 | 1.514 | 0.332 | 1.167 | -0.496 | - | 7.8 | +46.9% |
| 13 | **SPG** | Real Estate | 1.130 | 1.131 | 1.368 | 0.371 | -1.397 | - | 16.3 | +125.2% |
| 14 | **CPAY** | Financials | 1.046 | 1.953 | 0.991 | -0.127 | -0.615 | - | 24.6 | +32.2% |
| 15 | **TRV** | Financials | 1.026 | 1.642 | 0.324 | 0.807 | 0.760 | - | 10.3 | +27.5% |

### Bottom 5 (worst composite score)
| Rank | Ticker | Sector | Composite | Trend | Quality | Value | Risk |
|---:|---|---|---:|---:|---:|---:|---:|
| 503 | **AXON** | Industrials | -2.469 | -2.245 | -1.386 | -2.687 | -1.358 |
| 502 | **BA** | Industrials | -1.914 | -1.197 | -2.447 | -1.060 | -1.070 |
| 501 | **TSLA** | Consumer Discretionary | -1.884 | -0.782 | -1.313 | -2.561 | -0.487 |
| 500 | **ARES** | Financials | -1.648 | -1.405 | -1.377 | -1.382 | -1.205 |
| 499 | **COIN** | Financials | -1.490 | -2.808 | -1.193 | 0.000 | -1.645 |



---

## Mета — навигация и употреба

**Този файл е comprehensive raw data dump за downstream AI агенти (parallel-thinking, deep research, custom workflows).** Не е narrative, не е bullet sheet. Структуриран за machine + human парсване.

### Свързани сателитни артефакти

- **Structured briefing:** `briefings/2026-W50.md` — TLDR + 8 sections, ~10KB
- **Narrative briefing:** `briefings/narrative_2026-W50.md` — БГ prose за weekly-story-teller, ~5KB
- **Backtest reports:** `briefings/backtests/backtest_*.md` — пълни forward returns per canonical query
- **Interactive dashboard:** https://tsvetoslavtsachev.github.io/macro-satellite/
- **Raw archives:** `storage/raw/YYYY-MM-DD/` — оригиналните JSON-и от dashboards

### Регенериране

```
cd C:\Projects\macro\macro-satellite
python -m macro_satellite export-week                      # current week
python -m macro_satellite export-week --week 2026-12-07  # anchor date
```

Регенерира се автоматично при weekly-briefing.yml workflow всеки петък 09:00 София.
