# Сателит — пълен data export за 2026-W53

_Период: 2026-12-28 → 2027-01-03_  
_Генериран: 2027-01-01 14:38 UTC_  
_Тип: comprehensive raw data dump (за downstream analysis с parallel-thinking, deep research, custom workflows)_  
_Различава се от: `2026-W53.md` (structured briefing) и `narrative_2026-W53.md` (prose narrative)._

_Източник: macro-satellite, 12 dashboards, ~100k Parquet rows._


---

## 1. ETF anomalies — пълен universe (всички с |z| >= 1.0σ)

_Седмично изменение vs trailing 13-week distribution на същия symbol. z-score = брой стандартни отклонения от mean._

**9 ETF в universe-а от 37 с |z| >= 1.0σ:**

| Symbol | Week chg | Z-score | Price A | Price B | Date A | Date B | Trailing mean | Trailing std | N base |
|---|---:|---:|---:|---:|---|---|---:|---:|---:|
| **VNQ** | -3.29% | -2.05σ | 98.04 | 94.81 | 2026-12-24 | 2026-12-31 | +0.59% | +1.90% | 13 |
| **XLRE** | -3.25% | -1.99σ | 45.17 | 43.70 | 2026-12-24 | 2026-12-31 | +0.66% | +1.97% | 13 |
| **HYG** | -1.03% | -1.75σ | 76.37 | 75.58 | 2026-12-24 | 2026-12-31 | -0.15% | +0.51% | 13 |
| **LQD** | -1.43% | -1.74σ | 103.04 | 101.57 | 2026-12-24 | 2026-12-31 | -0.01% | +0.82% | 13 |
| **XLU** | -2.45% | -1.54σ | 43.69 | 42.62 | 2026-12-24 | 2026-12-31 | +0.80% | +2.11% | 13 |
| **TLT** | -2.36% | -1.34σ | 79.67 | 77.79 | 2026-12-24 | 2026-12-31 | +0.05% | +1.80% | 13 |
| **UUP** | +1.48% | +1.26σ | 29.68 | 30.12 | 2026-12-24 | 2026-12-31 | +0.28% | +0.95% | 13 |
| **IEF** | -1.22% | -1.25σ | 90.73 | 89.62 | 2026-12-24 | 2026-12-31 | +0.07% | +1.04% | 13 |
| **DFEN** | -9.82% | -1.06σ | 58.25 | 52.53 | 2026-12-24 | 2026-12-31 | +1.46% | +10.68% | 13 |


---

## 2. Cross-asset divergence patterns — пълно evaluation

_2 активни canonical patterns от `config/divergence_rules.yaml` (пенсионираните с `enabled: false` не се оценяват — П3а), evaluated за края на седмицата._

### Стагфлационна дивергенция (модел vs наратив) (`stagflation_hint`) — не активен
_S&P 500 нормално нагоре, но реалните потоци казват: енергия+ , отбрана-, инфлационни хеджове-, долар+. Класически 7-15 май 2026 pattern._  
**Window:** 8d ending 2027-01-03 · **Conditions matched:** 4/5

| Symbol | Target | Actual | Match | Price A | Price B | Date A | Date B |
|---|---|---:|:---:|---:|---:|---|---|
| USO | up ≥ 3.0% | +0.17% | ❌ | 136.02 | 136.25 | 2026-12-24 | 2026-12-31 |
| DFEN | down ≥ 3.0% | -9.82% | ✅ | 58.25 | 52.53 | 2026-12-24 | 2026-12-31 |
| GLD | down ≥ 1.0% | -1.67% | ✅ | 332.44 | 326.88 | 2026-12-24 | 2026-12-31 |
| URA | down ≥ 3.0% | -3.09% | ✅ | 30.71 | 29.76 | 2026-12-24 | 2026-12-31 |
| UUP | up ≥ 0.5% | +1.48% | ✅ | 29.68 | 30.12 | 2026-12-24 | 2026-12-31 |

### Risk-on ротация (small caps лидиращи) (`risk_on_rotation`) — не активен
_IWM (small caps) > SPY, XLF + XLY нагоре, dollar надолу, gold надолу. Reflationar narrative._  
**Window:** 7d ending 2027-01-03 · **Conditions matched:** 1/4

| Symbol | Target | Actual | Match | Price A | Price B | Date A | Date B |
|---|---|---:|:---:|---:|---:|---|---|
| IWM | up ≥ 1.5% | -3.03% | ❌ | 268.07 | 259.94 | 2026-12-24 | 2026-12-31 |
| XLF | up ≥ 1.0% | -2.14% | ❌ | 56.10 | 54.90 | 2026-12-24 | 2026-12-31 |
| XLY | up ≥ 1.0% | -1.83% | ❌ | 119.01 | 116.83 | 2026-12-24 | 2026-12-31 |
| GLD | down ≥ 0.5% | -1.67% | ✅ | 332.44 | 326.88 | 2026-12-24 | 2026-12-31 |



---

## 3. Исторически паралели — top 10 най-similar weeks

_Cosine similarity vs 10-ETF macro signature vector (SPY, IWM, TLT, GLD, USO, UUP, HYG, XLE, XLK, XLF). Forward returns 1m/3m/6m за SPY, USO, GLD, TLT, XLE, IWM._

### Паралел #1: 2023-W08 (week ending 2023-02-26)
**Cosine similarity:** 0.9728 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -0.20% | +5.96% | +11.00% |
| **USO** | -3.80% | -3.43% | +7.97% |
| **GLD** | +8.96% | +7.47% | +5.51% |
| **TLT** | +3.53% | +0.12% | -5.69% |
| **XLE** | -4.58% | -6.96% | +3.46% |
| **IWM** | -7.50% | -6.06% | -1.87% |

### Паралел #2: 2022-W33 (week ending 2022-08-21)
**Cosine similarity:** 0.8864 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -9.01% | -6.19% | -3.52% |
| **USO** | -6.54% | -6.79% | -9.51% |
| **GLD** | -4.70% | +0.04% | +5.25% |
| **TLT** | -6.01% | -11.85% | -9.43% |
| **XLE** | -2.97% | +15.32% | +6.33% |
| **IWM** | -8.52% | -5.62% | -0.78% |

### Паралел #3: 2023-W36 (week ending 2023-09-10)
**Cosine similarity:** 0.8617 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -2.46% | +3.30% | +14.86% |
| **USO** | -2.03% | -15.03% | -6.31% |
| **GLD** | -3.12% | +4.25% | +13.22% |
| **TLT** | -8.17% | +0.18% | +1.44% |
| **XLE** | -3.64% | -10.67% | -4.22% |
| **IWM** | -4.32% | +1.57% | +12.46% |

### Паралел #4: 2022-W23 (week ending 2022-06-12)
**Cosine similarity:** 0.8385 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -2.30% | +4.31% | +0.89% |
| **USO** | -19.22% | -21.11% | -30.27% |
| **GLD** | -7.85% | -8.43% | -4.29% |
| **TLT** | +1.19% | -4.80% | -6.54% |
| **XLE** | -22.33% | -9.14% | -6.80% |
| **IWM** | -3.99% | +4.93% | +0.02% |

### Паралел #5: 2022-W37 (week ending 2022-09-18)
**Cosine similarity:** 0.8291 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -3.74% | -0.59% | +1.15% |
| **USO** | -1.72% | -7.15% | -16.08% |
| **GLD** | -1.34% | +7.03% | +17.92% |
| **TLT** | -8.17% | +0.04% | -0.21% |
| **XLE** | +4.53% | +7.55% | -1.87% |
| **IWM** | -2.69% | -2.58% | -4.34% |

### Паралел #6: 2023-W31 (week ending 2023-08-06)
**Cosine similarity:** 0.8279 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +0.54% | -2.71% | +10.64% |
| **USO** | +5.38% | +1.44% | -8.51% |
| **GLD** | -0.86% | +2.55% | +4.67% |
| **TLT** | -3.12% | -9.22% | -0.48% |
| **XLE** | +4.95% | -0.28% | -3.91% |
| **IWM** | -3.78% | -10.14% | +0.12% |

### Паралел #7: 2022-W14 (week ending 2022-04-10)
**Cosine similarity:** 0.8205 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -10.83% | -13.16% | -18.94% |
| **USO** | +0.57% | +5.98% | +1.34% |
| **GLD** | -5.54% | -10.56% | -13.00% |
| **TLT** | -7.52% | -10.09% | -19.29% |
| **XLE** | -3.50% | -10.79% | +2.85% |
| **IWM** | -11.58% | -11.26% | -14.79% |

### Паралел #8: 2023-W33 (week ending 2023-08-20)
**Cosine similarity:** 0.8146 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +1.42% | +3.27% | +14.44% |
| **USO** | +11.97% | -2.80% | +0.85% |
| **GLD** | +2.22% | +4.76% | +6.28% |
| **TLT** | -1.03% | -3.98% | -1.08% |
| **XLE** | +2.75% | -4.64% | -3.65% |
| **IWM** | -1.61% | -3.44% | +9.21% |

### Паралел #9: 2022-W17 (week ending 2022-05-01)
**Cosine similarity:** 0.8068 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +0.23% | -0.00% | -5.58% |
| **USO** | +10.77% | +1.15% | -5.62% |
| **GLD** | -3.26% | -7.24% | -13.42% |
| **TLT** | -2.42% | -1.69% | -18.96% |
| **XLE** | +16.03% | +4.35% | +18.76% |
| **IWM** | +0.19% | +1.24% | -0.97% |

### Паралел #10: 2022-W39 (week ending 2022-10-02)
**Cosine similarity:** 0.7960 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +7.65% | +7.07% | +14.62% |
| **USO** | +12.01% | +7.40% | +1.78% |
| **GLD** | -0.78% | +9.68% | +18.46% |
| **TLT** | -5.54% | -2.82% | +3.83% |
| **XLE** | +26.17% | +21.45% | +15.01% |
| **IWM** | +11.31% | +5.72% | +8.17% |



---

## 4. Backtest на canonical queries

_8 предефинирани hypothesis-а. За всеки: брой episodes в 5y history + forward returns статистика (mean/median/win_rate)._

### `stagflation_signature` — Стагфлационна signature (USO силен, DFEN слаб, GLD слаб)
_Седмици когато USO е +5%+ за 4w, DFEN -3%- за 4w, GLD -1%- за 4w. Reproducира 7-15 май 2026 incident._  
**Episodes:** 16 · **Total matching days:** 96 · **History:** 2021-05-17 → 2026-12-31

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 16 | +2.0% | +2.2% | -3.1% | +7.4% | 69% |
| **SPY** | 3m | 16 | +1.8% | +2.5% | -7.3% | +12.0% | 69% |
| **SPY** | 6m | 16 | +5.7% | +8.6% | -6.8% | +21.8% | 62% |
| **USO** | 1m | 16 | -0.6% | -1.2% | -14.3% | +12.7% | 44% |
| **USO** | 3m | 16 | -1.7% | -5.1% | -18.9% | +30.5% | 44% |
| **USO** | 6m | 16 | +11.2% | +2.1% | -15.8% | +109.4% | 56% |
| **GLD** | 1m | 16 | +2.1% | +0.8% | -7.0% | +9.0% | 69% |
| **GLD** | 3m | 16 | +3.1% | +3.4% | -14.4% | +24.5% | 62% |
| **GLD** | 6m | 16 | +2.4% | +3.4% | -17.5% | +25.3% | 56% |
| **TLT** | 1m | 16 | -1.5% | -1.1% | -6.7% | +3.6% | 31% |
| **TLT** | 3m | 16 | -0.9% | -0.2% | -16.5% | +11.1% | 50% |
| **TLT** | 6m | 16 | -4.6% | -4.6% | -18.0% | +7.5% | 25% |

**Episodes (последни 5 от 16):**
- `2026-03-18 → 2026-04-10` (17d)
- `2026-04-29 → 2026-05-19` (10d)
- `2026-07-17 → 2026-08-03` (5d)
- `2026-09-10 → 2026-10-01` (14d)
- `2026-10-16 → 2026-10-27` (8d)

### `spy_near_high_with_oil_high` — SPY близо до ATH + петролни цени високи
_SPY в рамките на 3% от 52w high, USO в горните 20% от 52w range._  
**Episodes:** 2 · **Total matching days:** 122 · **History:** 2021-05-17 → 2026-12-31

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 2 | +6.3% | +6.3% | +3.5% | +9.1% | 100% |
| **SPY** | 3m | 2 | +6.9% | +6.9% | +3.5% | +10.3% | 100% |
| **SPY** | 6m | 2 | +5.6% | +5.6% | -3.8% | +15.0% | 50% |
| **USO** | 1m | 2 | +5.6% | +5.6% | +4.0% | +7.2% | 100% |
| **USO** | 3m | 2 | +8.7% | +8.7% | -9.9% | +27.4% | 50% |
| **USO** | 6m | 2 | +14.4% | +14.4% | +13.4% | +15.5% | 100% |
| **GLD** | 1m | 2 | +3.5% | +3.5% | -0.2% | +7.2% | 50% |
| **GLD** | 3m | 2 | -5.6% | -5.6% | -13.8% | +2.6% | 50% |
| **GLD** | 6m | 2 | -12.8% | -12.8% | -13.5% | -12.2% | 0% |
| **TLT** | 1m | 2 | -1.4% | -1.4% | -1.8% | -1.0% | 0% |
| **TLT** | 3m | 2 | -4.9% | -4.9% | -6.8% | -2.9% | 0% |
| **TLT** | 6m | 2 | -9.4% | -9.4% | -11.2% | -7.5% | 0% |

**Episodes (последни 5 от 2):**
- `2026-04-08 → 2026-06-15` (47d)
- `2026-07-14 → 2026-11-12` (75d)

### `tlt_yields_high` — Дългосрочни yields високи (TLT депресиран)
_TLT < 90 (proxy за 10Y > ~4.5%)._  
**Episodes:** 8 · **Total matching days:** 517 · **History:** 2021-05-17 → 2026-12-31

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
- `2025-11-03 → 2026-12-31` (285d)

### `late_cycle_warning` — Late-cycle warning: SPY ATH + GLD rising + HYG weak
_SPY близо до ATH (-3% или по-добре), GLD +5%+ за 13w, HYG -2%- за 13w._  
**Episodes:** 1 · **Total matching days:** 1 · **History:** 2021-05-17 → 2026-12-31

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 1 | -1.5% | -1.5% | -1.5% | -1.5% | 0% |
| **SPY** | 3m | 1 | -4.0% | -4.0% | -4.0% | -4.0% | 0% |
| **SPY** | 6m | 1 | -6.2% | -6.2% | -6.2% | -6.2% | 0% |
| **USO** | 1m | 1 | +14.3% | +14.3% | +14.3% | +14.3% | 100% |
| **USO** | 3m | 1 | -8.3% | -8.3% | -8.3% | -8.3% | 0% |
| **USO** | 6m | 1 | -8.1% | -8.1% | -8.1% | -8.1% | 0% |
| **GLD** | 1m | 1 | -6.8% | -6.8% | -6.8% | -6.8% | 0% |
| **GLD** | 3m | 1 | -15.5% | -15.5% | -15.5% | -15.5% | 0% |
| **GLD** | 6m | 1 | -16.9% | -16.9% | -16.9% | -16.9% | 0% |
| **TLT** | 1m | 1 | +2.5% | +2.5% | +2.5% | +2.5% | 100% |
| **TLT** | 3m | 1 | +0.4% | +0.4% | +0.4% | +0.4% | 100% |
| **TLT** | 6m | 1 | -1.9% | -1.9% | -1.9% | -1.9% | 0% |

**Episodes (последни 5 от 1):**
- `2026-09-25 → 2026-09-25` (1d)

### `oil_supply_shock` — Oil supply shock (USO 4w > +15%)
_Рядко event — USO +15% за 4 седмици._  
**Episodes:** 10 · **Total matching days:** 101 · **History:** 2021-05-17 → 2026-12-31

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 10 | -0.1% | +0.6% | -7.2% | +7.8% | 60% |
| **SPY** | 3m | 10 | +1.6% | +0.2% | -8.3% | +11.6% | 50% |
| **SPY** | 6m | 10 | -0.0% | +0.5% | -20.8% | +14.2% | 50% |
| **USO** | 1m | 10 | +4.1% | +0.5% | -15.0% | +52.9% | 50% |
| **USO** | 3m | 10 | +9.9% | +6.4% | -20.7% | +52.2% | 60% |
| **USO** | 6m | 10 | +9.6% | +1.7% | -27.6% | +56.3% | 50% |
| **GLD** | 1m | 10 | -1.2% | -1.9% | -8.3% | +11.7% | 20% |
| **GLD** | 3m | 10 | -2.8% | -1.4% | -16.7% | +6.4% | 40% |
| **GLD** | 6m | 10 | -3.5% | -5.9% | -17.6% | +25.0% | 30% |
| **TLT** | 1m | 10 | -2.4% | -2.7% | -6.0% | +2.5% | 10% |
| **TLT** | 3m | 10 | -6.2% | -4.9% | -17.6% | +4.2% | 20% |
| **TLT** | 6m | 10 | -10.2% | -8.1% | -22.3% | +1.2% | 10% |

**Episodes (последни 5 от 10):**
- `2023-07-26 → 2023-08-01` (3d)
- `2025-06-13 → 2025-06-20` (5d)
- `2026-03-03 → 2026-05-19` (36d)
- `2026-07-22 → 2026-08-03` (8d)
- `2026-09-01 → 2026-09-28` (15d)

### `gold_flight` — Flight to gold (GLD 4w > +5%)
_Сериозен gold rally — често risk-off или real-rates compression сигнал._  
**Episodes:** 17 · **Total matching days:** 294 · **History:** 2021-05-17 → 2026-12-31

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 17 | +1.9% | +1.6% | -4.8% | +9.0% | 71% |
| **SPY** | 3m | 17 | +2.8% | +4.2% | -12.6% | +16.2% | 71% |
| **SPY** | 6m | 17 | +6.1% | +8.1% | -14.0% | +21.0% | 76% |
| **USO** | 1m | 17 | +2.4% | -2.2% | -13.0% | +22.9% | 41% |
| **USO** | 3m | 17 | +3.4% | -0.8% | -14.5% | +29.9% | 41% |
| **USO** | 6m | 17 | +13.6% | +2.6% | -12.4% | +87.1% | 71% |
| **GLD** | 1m | 17 | +2.4% | +2.1% | -5.6% | +9.0% | 76% |
| **GLD** | 3m | 17 | +5.5% | +7.2% | -16.8% | +23.6% | 65% |
| **GLD** | 6m | 17 | +9.4% | +9.8% | -18.0% | +43.8% | 71% |
| **TLT** | 1m | 17 | +0.3% | -0.0% | -6.3% | +8.2% | 47% |
| **TLT** | 3m | 17 | -1.5% | -1.1% | -15.3% | +11.9% | 35% |
| **TLT** | 6m | 17 | -4.9% | -5.9% | -21.3% | +7.0% | 35% |

**Episodes (последни 5 от 17):**
- `2025-06-12 → 2025-06-16` (3d)
- `2025-09-03 → 2025-10-24` (38d)
- `2025-11-26 → 2026-03-06` (49d)
- `2026-04-20 → 2026-04-24` (4d)
- `2026-08-07 → 2026-09-03` (19d)

### `dollar_squeeze` — Dollar squeeze (UUP 4w > +2%)
_Доларова сила — често крос-asset stress signal._  
**Episodes:** 21 · **Total matching days:** 326 · **History:** 2021-05-17 → 2026-12-31

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 21 | +0.0% | -0.0% | -8.7% | +7.0% | 48% |
| **SPY** | 3m | 21 | +1.5% | +2.7% | -13.7% | +9.1% | 62% |
| **SPY** | 6m | 21 | +2.3% | +1.3% | -16.4% | +16.9% | 62% |
| **USO** | 1m | 21 | -0.7% | -5.6% | -21.8% | +55.8% | 43% |
| **USO** | 3m | 21 | +2.9% | -1.3% | -12.7% | +64.3% | 43% |
| **USO** | 6m | 21 | +7.2% | -5.2% | -16.0% | +75.1% | 48% |
| **GLD** | 1m | 21 | -1.0% | -0.2% | -12.4% | +7.6% | 43% |
| **GLD** | 3m | 21 | +0.5% | +1.3% | -16.8% | +19.0% | 62% |
| **GLD** | 6m | 21 | +5.4% | +2.7% | -17.9% | +55.5% | 62% |
| **TLT** | 1m | 21 | -0.1% | -0.1% | -5.6% | +5.2% | 48% |
| **TLT** | 3m | 21 | -3.5% | -3.4% | -17.3% | +8.7% | 29% |
| **TLT** | 6m | 21 | -6.6% | -5.3% | -21.4% | +4.6% | 19% |

**Episodes (последни 5 от 21):**
- `2025-10-09 → 2025-11-03` (8d)
- `2026-02-25 → 2026-03-30` (13d)
- `2026-06-05 → 2026-07-01` (13d)
- `2026-09-21 → 2026-10-15` (16d)
- `2026-11-13 → 2026-12-18` (22d)

### `energy_outperformance` — Енергията води (XLE/SPY ratio в нагоре trend)
_XLE/SPY ratio в горните 15% от 52w range — енергията outperform-ва._  
**Episodes:** 0 · **Total matching days:** 0 · **History:** 2021-05-17 → 2026-12-31

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|



---

## 5. Persistent макро аномалии (US + EU + CN)

_Серии, появили се в top_anomalies на macro_state в няколко поредни snapshots. Сегашната history е малка (~2 weeks); pers signal става информативен с time._

### US (10 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **BOPGSTB** | Търговско салдо, стоки и услуги (млрд. $) | external | external_trade | 6 | 2.72 | 2.95 | 2026-11-28 00:00:00 | 2026-12-26 00:00:00 | - |
| **PPIFIS** | PPI — Final Demand (производствени цени) | inflation | headline_measures | 6 | 2.36 | 2.54 | 2026-11-28 00:00:00 | 2026-12-26 00:00:00 | - |
| **LABOR_SHARE_NBS** | Labor share — нефермерски бизнес | labor | labor_share | 6 | 2.19 | 2.25 | 2026-11-28 00:00:00 | 2026-12-26 00:00:00 | ✓ |
| **US_PMI_COMPOSITE** | S&P Global US Composite PMI | growth | diffusion_indices | 4 | 2.60 | 2.60 | 2026-11-28 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **HY_OAS** | High Yield спред (HY OAS) | liquidity | credit_spreads | 4 | 2.26 | 2.41 | 2026-11-28 00:00:00 | 2026-12-19 00:00:00 | - |
| **US_PMI_SVCS** | S&P Global US Services PMI | growth | diffusion_indices | 4 | 2.09 | 2.09 | 2026-11-28 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **US_PMI_MFG** | S&P Global US Manufacturing PMI | growth | diffusion_indices | 4 | 2.07 | 2.07 | 2026-11-28 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **ICSA** | Нови молби за помощи (седмично) | labor | claims | 3 | 2.15 | 2.15 | 2026-12-05 00:00:00 | 2026-12-26 00:00:00 | ✓ |
| **COMPUTSA** | Завършени жилища (SAAR) | growth | housing_supply | 2 | 2.47 | 2.47 | 2026-12-19 00:00:00 | 2026-12-26 00:00:00 | - |
| **IC4WSA** | Нови молби — 4-седмично MA | labor | claims | 1 | 2.08 | 2.08 | 2026-12-26 00:00:00 | 2026-12-26 00:00:00 | ✓ |

### EU (10 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **EA_OAT_BUND_SPREAD** | OAT-Bund spread (FR-DE 10Y, pp) | credit | sovereign_spreads | 5 | 5.20 | 5.22 | 2026-11-28 00:00:00 | 2026-12-26 00:00:00 | ✓ |
| **EA_BUND_2Y** | Bund 2Y benchmark yield | credit | sovereign_yields | 5 | 4.97 | 5.21 | 2026-11-28 00:00:00 | 2026-12-26 00:00:00 | - |
| **EA_TRADE_BALANCE** | Търговски баланс (стоки, извън-ЕА, M€, SCA) | external | external_balance | 5 | 2.71 | 3.28 | 2026-11-28 00:00:00 | 2026-12-26 00:00:00 | - |
| **FR_10Y** | France 10Y government bond yield | credit | sovereign_yields | 5 | 2.63 | 2.70 | 2026-11-28 00:00:00 | 2026-12-26 00:00:00 | ✓ |
| **EA_SELLING_PRICE_EXP** | Очаквания за продажни цени (промишленост, 3m напред) | inflation | sentiment | 5 | 2.15 | 2.15 | 2026-11-28 00:00:00 | 2026-12-26 00:00:00 | - |
| **EA_EMPLOYMENT_PERSONS** | Заетост — брой наети (нац. сметки, EA-20, хил. лица) | labor | employment | 5 | 2.10 | 2.14 | 2026-11-28 00:00:00 | 2026-12-26 00:00:00 | ✓ |
| **EA_GOV_INTEREST** | Лихвени плащания на държавата (% от БВП) | fiscal | fiscal | 5 | 2.02 | 2.02 | 2026-11-28 00:00:00 | 2026-12-26 00:00:00 | ✓ |
| **EA_IMPORT_PRICE_ENERGY** | Импортни цени — енергия (индекс 2021=100) | external | input_costs | 4 | 2.00 | 2.00 | 2026-12-05 00:00:00 | 2026-12-26 00:00:00 | - |
| **DE_10Y** | Germany 10Y Bund yield (Maastricht measure) | credit | sovereign_yields | 2 | 2.06 | 2.06 | 2026-11-28 00:00:00 | 2026-12-05 00:00:00 | - |
| **EA_HICP_ENERGY** | HICP енергия, YoY | inflation | headline_measures | 1 | 2.19 | 2.19 | 2026-11-28 00:00:00 | 2026-11-28 00:00:00 | - |

### CN (5 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **CN_LPR_1Y** | 1-годишен Loan Prime Rate (PBoC) | credit | rates | 9 | 2.53 | 2.53 | 2026-12-01 00:00:00 | 2026-12-28 00:00:00 | ✓ |
| **CN_YOUTH_UNEMPLOYMENT** | Младежка безработица (16-24 г., %) | labor | unemployment | 9 | 2.23 | 2.23 | 2026-12-01 00:00:00 | 2026-12-28 00:00:00 | ✓ |
| **CN_GDP_DEFLATOR_Q** | БВП дефлатор (тримесечен, YoY %) | inflation | deflator_quarterly | 9 | 2.15 | 2.15 | 2026-12-01 00:00:00 | 2026-12-28 00:00:00 | - |
| **CN_RE_INVEST_YOY** | Инвестиции в имоти — натрупани от началото на годината (YoY %) | property | investment | 9 | 2.07 | 2.08 | 2026-12-01 00:00:00 | 2026-12-28 00:00:00 | ✓ |
| **CN_CGB_10Y** | 10Y China Government Bond yield | credit | rates | 3 | 2.01 | 2.02 | 2026-12-12 00:00:00 | 2026-12-19 00:00:00 | ✓ |



---

## 6. US Macro State — пълен snapshot

**Дата:** 2026-12-26 00:00:00 · **Generated:** 2026-12-26 08:39:15.824711+00:00

**Режим:** `transition` (Преходно / смесено)  
**Primary driver:** `none`

### Lens scores
| Lens | Score | Direction | Breadth % | N anomalies | N new extremes |
|---|---:|---|---:|---:|---:|
| **labor** | 46.0 | mixed | 44.4% | 3 | 3 |
| **growth** | 43.3 | mixed | 31.8% | 1 | 0 |
| **inflation** | 41.2 | mixed | 33.3% | 2 | 1 |
| **liquidity** | 36.4 | contracting | 26.3% | 0 | 0 |
| **external** | 18.0 | contracting | 0.0% | 0 | 0 |

### Top anomalies (6 серии)
| Series ID | Name BG | Lens | Peer group | Z | Direction | Value | Last obs | NEW-EXT |
|---|---|---|---|---:|---|---:|---|:---:|
| **BOPGSTB** | Търговско салдо, стоки и услуги (млрд. $) | external | external_trade | -2.95 | down | -120267.00 | 2026-10-01 | - |
| **COMPUTSA** | Завършени жилища (SAAR) | growth, housing | housing_supply | -2.47 | down | -23.15 | 2026-11-01 | - |
| **LABOR_SHARE_NBS** | Labor share — нефермерски бизнес | labor, inflation | labor_share | -2.25 | down | 93.28 | 2026-07-01 | ✓ min |
| **ICSA** | Нови молби за помощи (седмично) | labor | claims | -2.15 | down | 181000.00 | 2026-12-19 | ✓ min |
| **IC4WSA** | Нови молби — 4-седмично MA | labor | claims | -2.08 | down | 184500.00 | 2026-12-19 | ✓ min |
| **PPIFIS** | PPI — Final Demand (производствени цени) | inflation | headline_measures | +2.01 | up | 5.74 | 2026-11-01 | - |

### Narrative hints от макро лещите
- **BOPGSTB**: Census/BEA, месечно. Дефицитът расте и при силно вътрешно търсене, затова посоката е U около собствената норма.
- **COMPUTSA**: Завършва construction pipeline (12-18m след starts). Превишение спрямо sales = inventory build.
- **LABOR_SHARE_NBS**: BLS productivity data. Cyclical fluctuations, но структурният trend е низходящ.
- **ICSA**: Високочестотен early-warning сигнал. Шумни weekly data — предпочитай IC4WSA за тренд.
- **IC4WSA**: По-устойчив от weekly claims. Използва се за turning point detection в labor market.
- **PPIFIS**: Производствени цени → consumer prices с 1-3 месечен lag. Водещ за CPI при трендови промени.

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
  - `breadth_b`: 0.667
  - `state_raw`: both_up
  - `breadth_a_raw`: 0.9
  - `breadth_b_raw`: 0.667
- 🔔 **?**
  - `pair_id`: growth_labor_lead_lag
  - `name_bg`: Hard activity × Labor claims
  - `question_bg`: Дали hard activity и labor market следват едно тенденция?
  - `state`: transition
  - `interpretation`: Mixed — waiting for clarification.
  - `slot_a_label`: Hard activity
  - `slot_b_label`: Labor market (claims inverted)
  - `breadth_a`: 0.6
  - `breadth_b`: 1.0
  - `state_raw`: transition
  - `breadth_a_raw`: 0.4
  - `breadth_b_raw`: 1.0
- 🔔 **?**
  - `pair_id`: inflation_anchoring
  - `name_bg`: Realized CPI × Expectations
  - `question_bg`: Дали expectations следват realized inflation, или стоят anchored?
  - `state`: a_up_b_down
  - `interpretation`: Anchored — realized hot, expectations stable. Credibility holds.
  - `slot_a_label`: Realized inflation
  - `slot_b_label`: Inflation expectations
  - `breadth_a`: 0.667
  - `breadth_b`: 0.333
  - `state_raw`: a_up_b_down
  - `breadth_a_raw`: 0.667
  - `breadth_b_raw`: 0.333
- 🔔 **?**
  - `pair_id`: credit_policy_transmission
  - `name_bg`: Credit spreads × Policy rates
  - `question_bg`: Дали credit следва policy направление — transmission intact?
  - `state`: a_down_b_up
  - `interpretation`: Benign credit despite tightening — liquidity cushion intact.
  - `slot_a_label`: Credit stress
  - `slot_b_label`: Policy tightening
  - `breadth_a`: 0.0
  - `breadth_b`: 0.833
  - `state_raw`: a_down_b_up
  - `breadth_a_raw`: 0.0
  - `breadth_b_raw`: 0.833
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
  - `breadth_b_raw`: 0.4
- 🔔 **?**
  - `pair_id`: model_vs_market
  - `name_bg`: Model-implied × Market-implied inflation
  - `question_bg`: Дали underlying persistence и market pricing-а са съгласни за инфлацията?
  - `state`: both_down
  - `interpretation`: Съгласие — disinflation confirmation. Converging view.
  - `slot_a_label`: Модел (sticky inflation)
  - `slot_b_label`: Пазар (breakevens + survey)
  - `breadth_a`: 0.333
  - `breadth_b`: 0.333
  - `state_raw`: both_down
  - `breadth_a_raw`: 0.333
  - `breadth_b_raw`: 0.333

### Executive narrative
> Сигналите са в преход — няма доминираща конфигурация. Следващите 2-3 релиза ще ориентират посоката. Най-отклонена леща: Инфлация и цени — breadth 60% (смесено), 2 аномалии, 1 нови екстремума. За наблюдение следващия релиз: LABOR_SHARE_NBS, ICSA, IC4WSA (нови 5-годишни екстремуми).

### Supporting signals
- Най-силна аномалия: BOPGSTB z=-2.95
- 3 нови екстремуми в top-6 (lookback 5г.)
- Активни двойки: Inflation anchoring=a_up_b_down; Credit × Policy=a_down_b_up; model_vs_market=both_down



---

## 7. EU Macro State — пълен snapshot

**Дата:** 2026-12-26 00:00:00 · **Generated:** 2026-12-26 09:03:22.620467+00:00

**Режим:** `disinflation_cooling` (Дезинфлация и охлаждане)  
**Primary driver:** `stagflation_test`

### Lens scores
| Lens | Score | Direction | Breadth % | N anomalies | N new extremes |
|---|---:|---|---:|---:|---:|
| **labor** | 36.2 | contracting | 28.6% | 1 | 1 |
| **growth** | 42.8 | mixed | 16.7% | 1 | 0 |
| **inflation** | 42.7 | mixed | 50.0% | 1 | 0 |
| **credit** | 40.0 | mixed | 36.8% | 3 | 1 |
| **external** | 51.3 | mixed | 33.3% | 2 | 0 |

### Top anomalies (8 серии)
| Series ID | Name BG | Lens | Peer group | Z | Direction | Value | Last obs | NEW-EXT |
|---|---|---|---|---:|---|---:|---|:---:|
| **EA_OAT_BUND_SPREAD** | OAT-Bund spread (FR-DE 10Y, pp) | credit | sovereign_spreads | +5.22 | up | 1.52 | 2026-11-01 | ✓ max |
| **EA_BUND_2Y** | Bund 2Y benchmark yield | credit | sovereign_yields | +4.91 | up | 3.34 | 2026-11-01 | - |
| **EA_TRADE_BALANCE** | Търговски баланс (стоки, извън-ЕА, M€, SCA) | external | external_balance | -3.28 | down | -20613.40 | 2026-10-01 | - |
| **FR_10Y** | France 10Y government bond yield | credit | sovereign_yields | +2.59 | up | 4.81 | 2026-11-01 | - |
| **EA_SELLING_PRICE_EXP** | Очаквания за продажни цени (промишленост, 3m напред) | inflation, growth | sentiment | +2.15 | up | 25.00 | 2026-11-01 | - |
| **EA_EMPLOYMENT_PERSONS** | Заетост — брой наети (нац. сметки, EA-20, хил. лица) | labor | employment | -2.06 | down | 0.40 | 2026-07-01 | ✓ min |
| **EA_GOV_INTEREST** | Лихвени плащания на държавата (% от БВП) | fiscal | fiscal | +2.02 | up | 2.40 | 2026-04-01 | ✓ max |
| **EA_IMPORT_PRICE_ENERGY** | Импортни цени — енергия (индекс 2021=100) | external | input_costs | +2.00 | up | 70.25 | 2026-10-01 | - |

### Narrative hints от макро лещите
- **EA_OAT_BUND_SPREAD**: Core-but-not-DE EA stress proxy. Captures France-specific stress (e.g., 2024 budget crisis).
- **EA_BUND_2Y**: EA-aggregate 2Y yield. Curve slope (10Y-2Y) проксира policy expectations и recession risk.
- **EA_TRADE_BALANCE**: Стоковият баланс с третите страни. Срив към дефицит (2022) = енергийната сметка изпреварва износа. Полярност +1.
- **FR_10Y**: France sovereign yield — компонент на OAT-Bund spread. Core-but-not-DE EA stress indicator.
- **EA_SELLING_PRICE_EXP**: Forward-looking inflation сигнал от business side — мениджърите казват дали ще вдигат цени. Изпреварва HICP с 3-6 месеца.
- **EA_EMPLOYMENT_PERSONS**: Домашна концепция за заетост (брой наети) от тримесечните нац. сметки. Допълва employment RATE (EA_LFS_EMP) с обемен сигнал — същата полярност. De-singleton-ва employment.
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
  - `state`: a_up_b_down
  - `interpretation`: Hike-ове + сжимащи се spreads — smooth transmission, credible policy.
  - `slot_a_label`: Политика (реална лихва + баланс)
  - `slot_b_label`: Sovereign spreads (BTP/OAT-Bund)
  - `breadth_a`: 1.0
  - `breadth_b`: 0.2
  - `state_raw`: a_up_b_down
  - `breadth_a_raw`: 1.0
  - `breadth_b_raw`: 0.2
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
  - `breadth_b_raw`: 0.75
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
  - `breadth_a_raw`: 0.75
  - `breadth_b_raw`: 0.25

### Executive narrative
> Синхронно охлаждане — labor и инфлация отстъпват заедно. Рискът се мести към overshooting, ако claims ускорят. Най-отклонена леща: Инфлация и цени — breadth 11% (свиване), 1 аномалии, 0 нови екстремума. За наблюдение следващия релиз: EA_OAT_BUND_SPREAD (нови 5-годишни екстремуми).

### Supporting signals
- Най-силна аномалия: EA_OAT_BUND_SPREAD z=+5.22 · NEW-5Y-MAX
- 3 нови екстремуми в top-8 (lookback 5г.)
- Активни двойки: Stagflation test=both_down; fragmentation_risk=a_up_b_down; Inflation anchoring=both_down



---

## 8. CN Macro State — пълен snapshot

**Дата:** 2026-12-28 00:00:00 · **Generated:** NaT

**Режим:** `deteriorating` (ВЛОШАВАЩ СЕ)  
**Primary driver:** `None`

### Lens scores
| Lens | Score | Direction | Breadth % | N anomalies | N new extremes |
|---|---:|---|---:|---:|---:|
| **growth** | 32.0 | contracting | -% | - | - |
| **inflation** | 47.0 | mixed | -% | - | - |
| **labor** | 56.3 | mixed | -% | - | - |
| **credit** | 43.5 | mixed | -% | - | - |
| **property** | 22.9 | contracting | -% | - | - |

### Top anomalies (4 серии)
| Series ID | Name BG | Lens | Peer group | Z | Direction | Value | Last obs | NEW-EXT |
|---|---|---|---|---:|---|---:|---|:---:|
| **CN_LPR_1Y** | 1-годишен Loan Prime Rate (PBoC) | credit | rates | -2.52 | down | 3.00 | 2026-12-21 | ✓ min |
| **CN_YOUTH_UNEMPLOYMENT** | Младежка безработица (16-24 г., %) | labor | unemployment | +2.23 | up | 15.79 | 2025-12-31 | ✓ max |
| **CN_GDP_DEFLATOR_Q** | БВП дефлатор (тримесечен, YoY %) | inflation | deflator_quarterly | +2.15 | up | 1.50 | 2026-09-30 | - |
| **CN_RE_INVEST_YOY** | Инвестиции в имоти — натрупани от началото на годината (YoY %) | property | investment | -2.08 | down | -22.10 | 2026-11-01 | ✓ min |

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
  - `breadth_b`: 0.667
- 🔔 **?**
  - `pair_id`: monetary_inflation_trap
  - `name_bg`: Монетарно разхлабване × Инфлация
  - `question_bg`: Води ли разхлабването на PBoC до инфлация, или политиката бута в дефлация (policy trap)?
  - `state`: a_up_b_down
  - `interpretation`: Policy trap — PBoC разхлабва, но инфлацията пада/е в дефлация. Трансмисията е счупена (Japan-style): по-ниските лихви не вдигат цените при deleveraging.
  - `slot_a_label`: Монетарно разхлабване
  - `slot_b_label`: Инфлация
  - `breadth_a`: 1.0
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
  - `breadth_b`: 0.5

### Executive narrative
> Претеглен композитен macro score 40.3/100 → режим „ВЛОШАВАЩ СЕ“ (6/6 лещи). 6 лещи, 4 flagged аномалии, 3 cross-lens двойки.



---

## 9. VRM — пълен текущ snapshot

### VRM (жив мозък — data-core overlay)
| Field | Value |
|---|---|
| `date` | 2026-12-25 |
| `as_of` | 2026-12-25 |
| `regime` | REFLATION |
| `alignment_score` | 3.0 |
| `gms_score` | 0.0 |
| `gms_max` | 8 |
| `gms_tier` | LOW |
| `ks_status` | active |

_4W GAP панелът (spy_4w..iwm_4w), `signal` и KS variant/portfolio етикетите нямат жив източник — ръчната серия (vrm_week) е пенсионирана 07.2026._



---

## 10. Rotation events — US + EU, пълни списъци

### US (period: 2026-12-24 → 2026-12-30)

**stable_winner (1m):** +10 entered, -4 exited
  - **Entered:** CASY, CB, DAL, DELL, GOOG, GOOGL, SATS, STX, WAB, WDC _(включително 2 за първи път в историята: CB, DELL)_
  - **Exited:** DD, SNDK, VLO, VTRS

**stable_winner (3m):** +7 entered, -5 exited
  - **Entered:** CB, DELL, IEX, MAR, RL, WAB, WDC _(включително 3 за първи път в историята: CB, DELL, IEX)_
  - **Exited:** D, DD, NUE, PNW, TGT

**quality_dip (1m):** +4 entered, -8 exited
  - **Entered:** IEX, SNDK, VLO, VTRS _(включително 1 за първи път в историята: IEX)_
  - **Exited:** CASY, DAL, GOOG, GOOGL, SATS, STX, WAB, WDC

**quality_dip (3m):** +4 entered, -4 exited
  - **Entered:** D, NUE, PNW, TGT _(включително 1 за първи път в историята: PNW)_
  - **Exited:** MAR, RL, WAB, WDC

**faded_bounce (1m):** +7 entered, -8 exited
  - **Entered:** BLDR, LDOS, LII, NRG, STZ, UHS, WYNN _(включително 1 за първи път в историята: WYNN)_
  - **Exited:** CBRE, CRH, EFX, HRL, MLM, NFLX, NKE, VICI

**faded_bounce (3m):** +3 entered, -5 exited
  - **Entered:** CRH, IP, STZ _(включително 1 за първи път в историята: CRH)_
  - **Exited:** BR, EFX, HRL, PAYX, UBER

### EU (period: 2026-12-24 → 2026-12-30)

**stable_winner (1m):** +8 entered, -6 exited
  - **Entered:** AALB.AS, ABN.AS, ASML.AS, BBVA.MC, BGEO.L, HOC.L, RBI.VI, SAN.MC
  - **Exited:** HUBN.SW, JYSK.CO, LOTB.BR, NOKIA.HE, SPSN.SW, TIT.MI

**stable_winner (3m):** +2 entered, -4 exited
  - **Entered:** AALB.AS, ASML.AS
  - **Exited:** AIXA.DE, HUBN.SW, LPP.WA, REP.MC

**quality_dip (1m):** +6 entered, -10 exited
  - **Entered:** HUBN.SW, JYSK.CO, LOTB.BR, NOKIA.HE, SPSN.SW, TIT.MI
  - **Exited:** AALB.AS, ABN.AS, ABVX.PA, ASML.AS, BBVA.MC, BGEO.L, BIRG.IR, HOC.L, RBI.VI, SAN.MC

**quality_dip (3m):** +4 entered, -4 exited
  - **Entered:** AIXA.DE, HUBN.SW, LPP.WA, REP.MC
  - **Exited:** AALB.AS, ABVX.PA, ASML.AS, BIRG.IR

**faded_bounce (1m):** +3 entered, -7 exited
  - **Entered:** BTRW.L, GJF.OL, STJ.L _(включително 1 за първи път в историята: GJF.OL)_
  - **Exited:** EL.PA, G24.DE, GF.SW, LISP.SW, PRU.L, ROCK-B.CO, SQN.SW

**faded_bounce (3m):** +8 entered, -5 exited
  - **Entered:** CNA.L, EVD.DE, GJF.OL, INW.MI, MRO.L, TW.L, VNA.DE, VTY.L _(включително 3 за първи път в историята: CNA.L, GJF.OL, INW.MI)_
  - **Exited:** COLO-B.CO, GF.SW, ROCK-B.CO, SQN.SW, ZEAL.CO



---

## 11. COT positioning — текуща картина (cot_monitor)

### COT Monitor (38 markets) (snapshot: 2026-12-21 00:00:00)
_Percentile = пълна история, N седмици (`hist_weeks`) — несравним между пазари._
| Market | Asset class | Net position | Net % | Percentile (пълна история) | Ист. седмици | Weekly change |
|---|---|---:|---:|---:|---:|---:|
| **soymeal** | Commodities | 126461 | 97.0 | 97.0 | 1073 | -24280 |
| **cotton** | Commodities | 87739 | 95.8 | 95.8 | 1073 | 29908 |
| **rbob** | Commodities | 80414 | 88.2 | 88.2 | 1073 | 7007 |
| **dxy** | FX | 5893 | 76.6 | 76.6 | 1073 | 7439 |
| **soybeans** | Commodities | 122245 | 72.0 | 72.0 | 1073 | -5157 |
| **vix** | Volatility | -15240 | 71.5 | 71.5 | 1032 | 20382 |
| **copper** | Commodities | 24546 | 70.8 | 70.8 | 1073 | 6331 |
| **russell** | US Equities | -26229 | 69.3 | 69.3 | 609 | 4939 |
| **sugar** | Commodities | 124027 | 66.1 | 66.1 | 1073 | -33339 |
| **aud** | FX | 21363 | 56.9 | 56.9 | 1073 | 11742 |
| **jpy** | FX | -18220 | 56.6 | 56.6 | 1073 | 7292 |
| **nasdaq** | US Equities | -9957 | 46.3 | 46.3 | 1073 | 8104 |
| **bitcoin** | Crypto | -5273 | 45.6 | 45.6 | 456 | -4405 |
| **gold** | Commodities | 106699 | 44.3 | 44.3 | 1073 | 14137 |
| **coffee** | Commodities | 6048 | 43.5 | 43.5 | 1073 | 3388 |
| **us30y** | Rates | -137015 | 37.7 | 37.7 | 1073 | -34454 |
| **gbpfx** | FX | -1667 | 34.7 | 34.7 | 1073 | -22360 |
| **soyoil** | Commodities | -3503 | 32.1 | 32.1 | 1073 | 665 |
| **heatingoil** | Commodities | 3926 | 31.9 | 31.9 | 1073 | -3523 |
| **cattle** | Commodities | 35479 | 28.5 | 28.5 | 1073 | -10504 |
| **sp500** | US Equities | -376183 | 26.8 | 26.8 | 1073 | -127823 |
| **brent** | Commodities | -78 | 26.6 | 26.6 | 256 | -2679 |
| **eurfx** | FX | -80125 | 20.8 | 20.8 | 1073 | -17424 |
| **us2y** | Rates | -1176027 | 19.9 | 19.9 | 1073 | -1608 |
| **cocoa** | Commodities | -11023 | 16.8 | 16.8 | 1073 | 6618 |
| **chf** | FX | -13175 | 16.7 | 16.7 | 1073 | -1120 |
| **wheat** | Commodities | -81876 | 15.1 | 15.1 | 1073 | 3127 |
| **cad** | FX | -52897 | 12.4 | 12.4 | 1073 | 11459 |
| **us5y** | Rates | -2466638 | 9.3 | 9.3 | 1073 | -258100 |
| **silver** | Commodities | -4343 | 8.6 | 8.6 | 1073 | -1673 |
| **platinum** | Commodities | -8708 | 6.9 | 6.9 | 1073 | -3102 |
| **wti** | Commodities | 50666 | 6.7 | 6.7 | 1073 | -10134 |
| **usultra10y** | Rates | -397844 | 4.6 | 4.6 | 563 | -45905 |
| **corn** | Commodities | -227812 | 4.1 | 4.1 | 1073 | -119442 |
| **natgas** | Commodities | -210694 | 3.8 | 3.8 | 1073 | 39881 |
| **hogs** | Commodities | -43003 | 0.9 | 0.9 | 1073 | 5860 |
| **palladium** | Commodities | -16683 | 0.4 | 0.4 | 1073 | 805 |
| **us10y** | Rates | -2607232 | 0.2 | 0.2 | 1073 | -138768 |



---

## 12. Momentum leaders (SP500 + STOXX600)

### SP500 momentum top 20
| Rank | Symbol | Sector | Mom score | 1m | 3m | 6m | 12m | Sharpe | Drawdown |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **MRNA** | Healthcare | 95.4 | 6.6% | 35.0% | 258.5% | 682.7% | 1.59 | -34.2% |
| 2 | **SN** | Consumer Cyclical | 92.9 | 3.7% | 35.6% | 60.9% | 108.0% | 1.68 | -25.7% |
| 3 | **PANW** | Technology | 92.8 | 29.4% | 31.6% | 48.5% | 116.2% | 1.79 | -28.8% |
| 4 | **OKTA** | Technology | 91.4 | 17.5% | 21.5% | 80.9% | 145.5% | 1.41 | -33.1% |
| 5 | **CRL** | Healthcare | 87.2 | 4.0% | 22.2% | 57.4% | 70.6% | 1.10 | -33.9% |
| 6 | **FTNT** | Technology | 86.4 | 48.8% | 20.2% | 35.1% | 78.7% | 1.75 | -39.0% |
| 7 | **BIIB** | Healthcare | 85.8 | 16.7% | 34.8% | 45.1% | 47.5% | 1.31 | -14.3% |
| 8 | **CBOE** | Financial Services | 85.5 | 6.6% | 39.2% | 55.2% | 41.4% | 0.98 | -36.7% |
| 9 | **MSI** | Technology | 84.5 | 5.2% | 28.9% | 37.6% | 46.1% | 1.52 | -20.8% |
| 10 | **PSX** | Energy | 84.1 | 5.8% | 2.4% | 50.6% | 96.2% | 2.07 | -22.2% |
| 11 | **LNG** | Energy | 84.1 | 4.3% | 19.3% | 33.7% | 62.6% | 1.50 | -24.1% |
| 12 | **LH** | Healthcare | 83.0 | 3.1% | 24.1% | 35.0% | 47.8% | 1.57 | -13.4% |
| 13 | **CRWD** | Technology | 82.5 | 15.7% | 2.8% | 40.9% | 97.7% | 1.28 | -33.2% |
| 14 | **REGN** | Healthcare | 82.5 | 7.1% | 37.1% | 66.6% | 24.8% | 0.75 | -25.9% |
| 15 | **ROIV** | Healthcare | 82.5 | -4.3% | 16.6% | 21.7% | 105.4% | 1.37 | -20.2% |
| 16 | **BDX** | Healthcare | 82.3 | -0.9% | 20.0% | 41.3% | 44.0% | 1.19 | -23.1% |
| 17 | **NUE** | Basic Materials | 82.0 | 7.5% | 19.0% | 27.3% | 58.3% | 1.42 | -18.4% |
| 18 | **TRGP** | Energy | 81.9 | 9.9% | 18.4% | 24.7% | 60.5% | 1.71 | -16.0% |
| 19 | **MPC** | Energy | 81.5 | 1.2% | -4.6% | 42.8% | 130.4% | 2.11 | -30.7% |
| 20 | **P** | Technology | 81.3 | 31.1% | 6.4% | 80.4% | 55.1% | 0.92 | -41.4% |

### STOXX600 momentum top 20
| Rank | Symbol | Sector | Mom score | 1m | 3m | 6m | 12m | Sharpe | Drawdown |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **ALE.WA** | Consumer Cyclical | 95.9 | 11.7% | 49.4% | 93.1% | 117.7% | 2.81 | -21.6% |
| 2 | **GMAB.CO** | Healthcare | 93.3 | -4.4% | 59.7% | 97.4% | 88.1% | 1.21 | -32.3% |
| 3 | **BME.L** | Consumer Cyclical | 93.1 | -1.0% | 38.0% | 80.0% | 107.1% | 1.56 | -19.8% |
| 4 | **BFT.WA** | Industrials | 92.3 | 7.6% | 39.6% | 48.0% | 98.6% | 2.52 | -17.4% |
| 5 | **PGE.WA** | Utilities | 90.0 | 12.7% | 24.7% | 86.5% | 80.1% | 1.59 | -17.8% |
| 6 | **DEMANT.CO** | Healthcare | 88.1 | 25.0% | 33.2% | 50.1% | 58.7% | 1.89 | -24.8% |
| 7 | **SECT-B.ST** | Healthcare | 87.6 | 11.8% | 47.1% | 46.5% | 53.1% | 1.46 | -39.5% |
| 8 | **TECN.SW** | Healthcare | 87.5 | 13.9% | 16.4% | 54.2% | 90.1% | 1.84 | -28.4% |
| 9 | **ORNBV.HE** | Healthcare | 87.4 | 2.7% | 28.9% | 47.2% | 64.9% | 1.61 | -12.2% |
| 10 | **FRO.OL** | Energy | 87.4 | 14.6% | 14.1% | 48.1% | 117.8% | 1.99 | -26.5% |
| 11 | **SPM.MI** | Energy | 86.7 | 23.5% | 26.7% | 30.0% | 85.5% | 2.20 | -18.4% |
| 12 | **LPP.WA** | Consumer Cyclical | 85.8 | 16.1% | 33.8% | 79.5% | 40.1% | 1.26 | -24.2% |
| 13 | **SOON.SW** | Healthcare | 85.1 | 9.9% | 26.2% | 57.7% | 44.4% | 1.65 | -24.4% |
| 14 | **DSFIR.AS** | Basic Materials | 85.0 | 11.4% | 22.2% | 40.2% | 61.3% | 1.79 | -21.8% |
| 15 | **VPK.AS** | Energy | 83.7 | 16.2% | 28.9% | 35.1% | 45.1% | 2.26 | -12.3% |
| 16 | **SUBC.OL** | Energy | 83.5 | 23.0% | 26.2% | 22.6% | 70.1% | 2.06 | -13.8% |
| 17 | **LOTB.BR** | Consumer Defensive | 83.2 | 4.3% | 20.1% | 24.8% | 71.3% | 2.38 | -11.1% |
| 18 | **RAND.AS** | Industrials | 82.5 | 2.9% | 24.6% | 56.9% | 41.1% | 0.85 | -31.7% |
| 19 | **BPT.L** | Financial Services | 82.3 | 2.9% | 24.5% | 49.1% | 43.3% | 0.86 | -24.6% |
| 20 | **KRZ.IR** | Consumer Defensive | 81.6 | 4.8% | 31.8% | 33.6% | 38.3% | 1.43 | -19.4% |



---

## 13. Stock Selection — top 15 + bottom 5 (composite score)

### Top 15 (composite score)
| Rank | Ticker | Sector | Composite | Trend | Quality | Value | Risk | 52w ret | P/E | ROE |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | **SNDK** | Information Technology | 2.118 | 1.890 | 1.657 | 1.869 | -0.097 | - | 5.4 | +141.2% |
| 2 | **CF** | Materials | 1.699 | 1.607 | 1.274 | 1.481 | 0.467 | - | 7.8 | +30.9% |
| 3 | **EIX** | Utilities | 1.644 | 0.223 | 0.890 | 2.935 | -0.806 | - | 6.8 | +18.8% |
| 4 | **MU** | Information Technology | 1.623 | 1.671 | 1.396 | 1.111 | -0.360 | - | 6.1 | +104.5% |
| 5 | **MO** | Consumer Staples | 1.538 | 1.430 | 1.829 | 0.654 | -0.107 | - | 15.8 | - |
| 6 | **HST** | Real Estate | 1.344 | 1.863 | 0.346 | 1.366 | -0.395 | - | 17.4 | +14.2% |
| 7 | **MAS** | Industrials | 1.288 | 1.370 | 0.584 | 1.400 | -0.271 | - | 16.2 | - |
| 8 | **APA** | Energy | 1.232 | 1.195 | 1.174 | 0.790 | 0.124 | - | 6.7 | +33.3% |
| 9 | **SPG** | Real Estate | 1.152 | 1.096 | 1.371 | 0.469 | -1.316 | - | 15.8 | +125.2% |
| 10 | **DVA** | Health Care | 1.134 | 0.989 | 0.191 | 1.761 | -1.357 | - | 12.2 | +96.8% |
| 11 | **MPC** | Energy | 1.115 | 1.530 | 0.334 | 1.098 | -1.002 | - | 7.5 | +60.5% |
| 12 | **TRV** | Financials | 1.099 | 1.833 | 0.322 | 0.813 | 0.718 | - | 10.1 | +27.5% |
| 13 | **HAS** | Consumer Discretionary | 1.075 | 1.761 | 0.939 | 0.166 | -0.002 | - | 15.7 | +139.8% |
| 14 | **CPAY** | Financials | 1.067 | 2.065 | 0.994 | -0.174 | -0.686 | - | 25.4 | +32.2% |
| 15 | **VLO** | Energy | 1.033 | 1.389 | 0.333 | 1.019 | -0.452 | - | 8.6 | +46.9% |

### Bottom 5 (worst composite score)
| Rank | Ticker | Sector | Composite | Trend | Quality | Value | Risk |
|---:|---|---|---:|---:|---:|---:|---:|
| 503 | **AXON** | Industrials | -2.363 | -1.914 | -1.385 | -2.713 | -1.217 |
| 502 | **BA** | Industrials | -1.964 | -1.439 | -2.444 | -1.020 | -1.072 |
| 501 | **TSLA** | Consumer Discretionary | -1.779 | -0.494 | -1.302 | -2.575 | -0.542 |
| 500 | **ARES** | Financials | -1.562 | -1.146 | -1.381 | -1.402 | -1.043 |
| 499 | **COIN** | Financials | -1.489 | -2.795 | -1.200 | 0.000 | -1.678 |



---

## Mета — навигация и употреба

**Този файл е comprehensive raw data dump за downstream AI агенти (parallel-thinking, deep research, custom workflows).** Не е narrative, не е bullet sheet. Структуриран за machine + human парсване.

### Свързани сателитни артефакти

- **Structured briefing:** `briefings/2026-W53.md` — TLDR + 8 sections, ~10KB
- **Narrative briefing:** `briefings/narrative_2026-W53.md` — БГ prose за weekly-story-teller, ~5KB
- **Backtest reports:** `briefings/backtests/backtest_*.md` — пълни forward returns per canonical query
- **Interactive dashboard:** https://tsvetoslavtsachev.github.io/macro-satellite/
- **Raw archives:** `storage/raw/YYYY-MM-DD/` — оригиналните JSON-и от dashboards

### Регенериране

```
cd C:\Projects\macro\macro-satellite
python -m macro_satellite export-week                      # current week
python -m macro_satellite export-week --week 2026-12-28  # anchor date
```

Регенерира се автоматично при weekly-briefing.yml workflow всеки петък 09:00 София.
