# Сателит — пълен data export за 2026-W49

_Период: 2026-11-30 → 2026-12-06_  
_Генериран: 2026-12-04 14:26 UTC_  
_Тип: comprehensive raw data dump (за downstream analysis с parallel-thinking, deep research, custom workflows)_  
_Различава се от: `2026-W49.md` (structured briefing) и `narrative_2026-W49.md` (prose narrative)._

_Източник: macro-satellite, 12 dashboards, ~100k Parquet rows._


---

## 1. ETF anomalies — пълен universe (всички с |z| >= 1.0σ)

_Седмично изменение vs trailing 13-week distribution на същия symbol. z-score = брой стандартни отклонения от mean._

**6 ETF в universe-а от 37 с |z| >= 1.0σ:**

| Symbol | Week chg | Z-score | Price A | Price B | Date A | Date B | Trailing mean | Trailing std | N base |
|---|---:|---:|---:|---:|---|---|---:|---:|---:|
| **SHY** | -0.63% | -2.13σ | 81.62 | 81.11 | 2026-11-27 | 2026-12-02 | -0.02% | +0.28% | 13 |
| **TIP** | -1.52% | -1.88σ | 105.67 | 104.06 | 2026-11-27 | 2026-12-02 | -0.09% | +0.76% | 13 |
| **URA** | +5.11% | +1.55σ | 29.17 | 30.66 | 2026-11-27 | 2026-12-02 | -3.22% | +5.37% | 13 |
| **DFEN** | +10.57% | +1.26σ | 47.03 | 52.00 | 2026-11-27 | 2026-12-02 | -2.24% | +10.20% | 13 |
| **IEF** | -1.36% | -1.24σ | 91.66 | 90.41 | 2026-11-27 | 2026-12-02 | -0.09% | +1.03% | 13 |
| **XLI** | +3.21% | +1.21σ | 165.56 | 170.88 | 2026-11-27 | 2026-12-02 | -0.47% | +3.06% | 13 |


---

## 2. Cross-asset divergence patterns — пълно evaluation

_2 активни canonical patterns от `config/divergence_rules.yaml` (пенсионираните с `enabled: false` не се оценяват — П3а), evaluated за края на седмицата._

### Стагфлационна дивергенция (модел vs наратив) (`stagflation_hint`) — не активен
_S&P 500 нормално нагоре, но реалните потоци казват: енергия+ , отбрана-, инфлационни хеджове-, долар+. Класически 7-15 май 2026 pattern._  
**Window:** 8d ending 2026-12-06 · **Conditions matched:** 2/5

| Symbol | Target | Actual | Match | Price A | Price B | Date A | Date B |
|---|---|---:|:---:|---:|---:|---|---|
| USO | up ≥ 3.0% | +5.58% | ✅ | 137.77 | 145.46 | 2026-11-27 | 2026-12-02 |
| DFEN | down ≥ 3.0% | +10.57% | ❌ | 47.03 | 52.00 | 2026-11-27 | 2026-12-02 |
| GLD | down ≥ 1.0% | +0.30% | ❌ | 334.40 | 335.41 | 2026-11-27 | 2026-12-02 |
| URA | down ≥ 3.0% | +5.11% | ❌ | 29.17 | 30.66 | 2026-11-27 | 2026-12-02 |
| UUP | up ≥ 0.5% | +0.81% | ✅ | 29.72 | 29.96 | 2026-11-27 | 2026-12-02 |

### Risk-on ротация (small caps лидиращи) (`risk_on_rotation`) — не активен
_IWM (small caps) > SPY, XLF + XLY нагоре, dollar надолу, gold надолу. Reflationar narrative._  
**Window:** 7d ending 2026-12-06 · **Conditions matched:** 1/4

| Symbol | Target | Actual | Match | Price A | Price B | Date A | Date B |
|---|---|---:|:---:|---:|---:|---|---|
| IWM | up ≥ 1.5% | +1.16% | ❌ | 273.79 | 276.97 | 2026-11-27 | 2026-12-02 |
| XLF | up ≥ 1.0% | +0.09% | ❌ | 57.16 | 57.21 | 2026-11-27 | 2026-12-02 |
| XLY | up ≥ 1.0% | +1.16% | ✅ | 119.97 | 121.36 | 2026-11-27 | 2026-12-02 |
| GLD | down ≥ 0.5% | +0.30% | ❌ | 334.40 | 335.41 | 2026-11-27 | 2026-12-02 |



---

## 3. Исторически паралели — top 10 най-similar weeks

_Cosine similarity vs 10-ETF macro signature vector (SPY, IWM, TLT, GLD, USO, UUP, HYG, XLE, XLK, XLF). Forward returns 1m/3m/6m за SPY, USO, GLD, TLT, XLE, IWM._

### Паралел #1: 2023-W30 (week ending 2023-07-30)
**Cosine similarity:** 0.9734 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -1.70% | -10.12% | +6.67% |
| **USO** | +1.71% | +8.70% | +1.40% |
| **GLD** | -1.09% | +2.36% | +2.83% |
| **TLT** | -3.51% | -15.47% | -6.04% |
| **XLE** | +2.99% | -1.42% | -1.86% |
| **IWM** | -4.17% | -17.42% | -0.23% |

### Паралел #2: 2026-W28 (week ending 2026-07-12)
**Cosine similarity:** 0.9499 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +2.07% | +3.13% | -2.13% |
| **USO** | +17.40% | +36.34% | +33.82% |
| **GLD** | +6.35% | +2.01% | -11.03% |
| **TLT** | -2.70% | -7.68% | -5.53% |
| **XLE** | +10.62% | +18.16% | +15.54% |
| **IWM** | +1.69% | -5.76% | -6.43% |

### Паралел #3: 2025-W23 (week ending 2025-06-08)
**Cosine similarity:** 0.9425 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +3.54% | +8.03% | +14.45% |
| **USO** | +7.82% | +1.75% | +0.76% |
| **GLD** | -0.33% | +8.48% | +26.63% |
| **TLT** | +0.80% | +3.76% | +3.30% |
| **XLE** | +6.11% | +4.74% | +10.11% |
| **IWM** | +4.41% | +12.21% | +18.34% |

### Паралел #4: 2022-W12 (week ending 2022-03-27)
**Cosine similarity:** 0.9389 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -8.08% | -13.83% | -18.72% |
| **USO** | -5.30% | +0.66% | -19.10% |
| **GLD** | -2.77% | -6.74% | -16.10% |
| **TLT** | -4.86% | -12.51% | -17.85% |
| **XLE** | -6.31% | -9.09% | -10.50% |
| **IWM** | -8.92% | -15.05% | -18.83% |

### Паралел #5: 2021-W49 (week ending 2021-12-12)
**Cosine similarity:** 0.9381 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -0.21% | -10.76% | -17.19% |
| **USO** | +11.78% | +46.84% | +73.23% |
| **GLD** | +2.23% | +11.11% | +4.78% |
| **TLT** | -3.56% | -9.37% | -23.57% |
| **XLE** | +10.46% | +34.26% | +54.98% |
| **IWM** | -1.05% | -10.54% | -18.79% |

### Паралел #6: 2022-W40 (week ending 2022-10-09)
**Cosine similarity:** 0.9071 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +5.30% | +6.97% | +12.79% |
| **USO** | -0.84% | -13.68% | -6.44% |
| **GLD** | +0.99% | +10.03% | +18.12% |
| **TLT** | -6.62% | +4.15% | +7.47% |
| **XLE** | +13.79% | +7.04% | +3.89% |
| **IWM** | +6.49% | +5.32% | +3.13% |

### Паралел #7: 2023-W12 (week ending 2023-03-26)
**Cosine similarity:** 0.9044 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +2.61% | +9.47% | +8.76% |
| **USO** | +10.93% | +2.40% | +32.27% |
| **GLD** | +1.14% | -2.97% | -2.74% |
| **TLT** | +0.10% | -3.29% | -14.43% |
| **XLE** | +8.69% | -0.68% | +14.66% |
| **IWM** | +0.74% | +5.11% | +2.84% |

### Паралел #8: 2026-W18 (week ending 2026-05-03)
**Cosine similarity:** 0.9017 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +5.40% | +3.66% | +4.87% |
| **USO** | -3.87% | -9.54% | +18.23% |
| **GLD** | -2.65% | -12.20% | -15.93% |
| **TLT** | +0.05% | -3.92% | -4.40% |
| **XLE** | -1.51% | +1.19% | +18.98% |
| **IWM** | +4.43% | +4.27% | +0.02% |

### Паралел #9: 2023-W35 (week ending 2023-09-03)
**Cosine similarity:** 0.9008 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -6.56% | +1.75% | +13.67% |
| **USO** | +3.91% | -9.98% | -2.55% |
| **GLD** | -6.08% | +6.61% | +7.10% |
| **TLT** | -10.32% | -1.96% | -0.40% |
| **XLE** | -2.44% | -6.30% | -3.97% |
| **IWM** | -10.33% | -3.11% | +7.88% |

### Паралел #10: 2024-W04 (week ending 2024-01-28)
**Cosine similarity:** 0.8961 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +4.00% | +4.28% | +11.70% |
| **USO** | +1.03% | +9.97% | +4.12% |
| **GLD** | +0.53% | +15.83% | +17.98% |
| **TLT** | -0.91% | -5.91% | -0.84% |
| **XLE** | +1.95% | +13.64% | +9.42% |
| **IWM** | +4.09% | +1.21% | +14.41% |



---

## 4. Backtest на canonical queries

_8 предефинирани hypothesis-а. За всеки: брой episodes в 5y history + forward returns статистика (mean/median/win_rate)._

### `stagflation_signature` — Стагфлационна signature (USO силен, DFEN слаб, GLD слаб)
_Седмици когато USO е +5%+ за 4w, DFEN -3%- за 4w, GLD -1%- за 4w. Reproducира 7-15 май 2026 incident._  
**Episodes:** 16 · **Total matching days:** 96 · **History:** 2021-05-17 → 2026-12-02

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 16 | +2.0% | +2.2% | -3.1% | +7.4% | 69% |
| **SPY** | 3m | 16 | +2.1% | +2.5% | -7.3% | +12.0% | 69% |
| **SPY** | 6m | 16 | +6.1% | +8.6% | -6.8% | +21.8% | 62% |
| **USO** | 1m | 16 | -0.6% | -1.2% | -14.3% | +12.7% | 44% |
| **USO** | 3m | 16 | -1.0% | -5.1% | -18.9% | +30.5% | 44% |
| **USO** | 6m | 16 | +12.4% | +2.1% | -10.1% | +109.4% | 56% |
| **GLD** | 1m | 16 | +2.1% | +0.8% | -7.0% | +9.0% | 69% |
| **GLD** | 3m | 16 | +3.1% | +3.4% | -15.4% | +24.5% | 62% |
| **GLD** | 6m | 16 | +2.8% | +3.4% | -15.4% | +25.3% | 56% |
| **TLT** | 1m | 16 | -1.5% | -1.1% | -6.7% | +3.6% | 31% |
| **TLT** | 3m | 16 | -0.8% | -0.4% | -16.5% | +11.1% | 44% |
| **TLT** | 6m | 16 | -4.2% | -3.9% | -18.0% | +7.5% | 25% |

**Episodes (последни 5 от 16):**
- `2026-03-18 → 2026-04-10` (17d)
- `2026-04-29 → 2026-05-19` (10d)
- `2026-07-17 → 2026-08-03` (5d)
- `2026-09-10 → 2026-10-01` (14d)
- `2026-10-16 → 2026-10-27` (8d)

### `spy_near_high_with_oil_high` — SPY близо до ATH + петролни цени високи
_SPY в рамките на 3% от 52w high, USO в горните 20% от 52w range._  
**Episodes:** 2 · **Total matching days:** 122 · **History:** 2021-05-17 → 2026-12-02

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 2 | +6.3% | +6.3% | +3.5% | +9.1% | 100% |
| **SPY** | 3m | 2 | +6.9% | +6.9% | +3.5% | +10.3% | 100% |
| **SPY** | 6m | 2 | +6.6% | +6.6% | -1.7% | +15.0% | 50% |
| **USO** | 1m | 2 | +5.6% | +5.6% | +4.0% | +7.2% | 100% |
| **USO** | 3m | 2 | +8.7% | +8.7% | -9.9% | +27.4% | 50% |
| **USO** | 6m | 2 | +18.3% | +18.3% | +15.5% | +21.0% | 100% |
| **GLD** | 1m | 2 | +3.5% | +3.5% | -0.2% | +7.2% | 50% |
| **GLD** | 3m | 2 | -5.6% | -5.6% | -13.8% | +2.6% | 50% |
| **GLD** | 6m | 2 | -11.7% | -11.7% | -13.5% | -9.9% | 0% |
| **TLT** | 1m | 2 | -1.4% | -1.4% | -1.8% | -1.0% | 0% |
| **TLT** | 3m | 2 | -4.9% | -4.9% | -6.8% | -2.9% | 0% |
| **TLT** | 6m | 2 | -8.2% | -8.2% | -11.2% | -5.1% | 0% |

**Episodes (последни 5 от 2):**
- `2026-04-08 → 2026-06-15` (47d)
- `2026-07-14 → 2026-11-12` (75d)

### `tlt_yields_high` — Дългосрочни yields високи (TLT депресиран)
_TLT < 90 (proxy за 10Y > ~4.5%)._  
**Episodes:** 8 · **Total matching days:** 497 · **History:** 2021-05-17 → 2026-12-02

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
- `2025-11-03 → 2026-12-02` (265d)

### `late_cycle_warning` — Late-cycle warning: SPY ATH + GLD rising + HYG weak
_SPY близо до ATH (-3% или по-добре), GLD +5%+ за 13w, HYG -2%- за 13w._  
**Episodes:** 1 · **Total matching days:** 1 · **History:** 2021-05-17 → 2026-12-02

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 1 | -1.5% | -1.5% | -1.5% | -1.5% | 0% |
| **SPY** | 3m | 1 | -4.2% | -4.2% | -4.2% | -4.2% | 0% |
| **SPY** | 6m | 1 | -4.2% | -4.2% | -4.2% | -4.2% | 0% |
| **USO** | 1m | 1 | +14.3% | +14.3% | +14.3% | +14.3% | 100% |
| **USO** | 3m | 1 | -1.9% | -1.9% | -1.9% | -1.9% | 0% |
| **USO** | 6m | 1 | -1.9% | -1.9% | -1.9% | -1.9% | 0% |
| **GLD** | 1m | 1 | -6.8% | -6.8% | -6.8% | -6.8% | 0% |
| **GLD** | 3m | 1 | -14.7% | -14.7% | -14.7% | -14.7% | 0% |
| **GLD** | 6m | 1 | -14.7% | -14.7% | -14.7% | -14.7% | 0% |
| **TLT** | 1m | 1 | +2.5% | +2.5% | +2.5% | +2.5% | 100% |
| **TLT** | 3m | 1 | +0.6% | +0.6% | +0.6% | +0.6% | 100% |
| **TLT** | 6m | 1 | +0.6% | +0.6% | +0.6% | +0.6% | 100% |

**Episodes (последни 5 от 1):**
- `2026-09-25 → 2026-09-25` (1d)

### `oil_supply_shock` — Oil supply shock (USO 4w > +15%)
_Рядко event — USO +15% за 4 седмици._  
**Episodes:** 10 · **Total matching days:** 101 · **History:** 2021-05-17 → 2026-12-02

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 10 | -0.1% | +0.6% | -7.2% | +7.8% | 60% |
| **SPY** | 3m | 10 | +1.6% | +0.2% | -8.3% | +11.6% | 50% |
| **SPY** | 6m | 10 | +0.4% | +1.5% | -20.8% | +14.2% | 50% |
| **USO** | 1m | 10 | +4.1% | +0.5% | -15.0% | +52.9% | 50% |
| **USO** | 3m | 10 | +9.9% | +6.4% | -20.7% | +52.2% | 60% |
| **USO** | 6m | 10 | +11.0% | +3.8% | -27.6% | +56.3% | 60% |
| **GLD** | 1m | 10 | -1.2% | -1.9% | -8.3% | +11.7% | 20% |
| **GLD** | 3m | 10 | -2.8% | -1.4% | -16.7% | +6.4% | 40% |
| **GLD** | 6m | 10 | -3.1% | -5.9% | -15.5% | +25.0% | 30% |
| **TLT** | 1m | 10 | -2.4% | -2.7% | -6.0% | +2.5% | 10% |
| **TLT** | 3m | 10 | -6.2% | -4.9% | -17.6% | +4.2% | 20% |
| **TLT** | 6m | 10 | -9.7% | -8.1% | -22.3% | +1.2% | 10% |

**Episodes (последни 5 от 10):**
- `2023-07-26 → 2023-08-01` (3d)
- `2025-06-13 → 2025-06-20` (5d)
- `2026-03-03 → 2026-05-19` (36d)
- `2026-07-22 → 2026-08-03` (8d)
- `2026-09-01 → 2026-09-28` (15d)

### `gold_flight` — Flight to gold (GLD 4w > +5%)
_Сериозен gold rally — често risk-off или real-rates compression сигнал._  
**Episodes:** 17 · **Total matching days:** 294 · **History:** 2021-05-17 → 2026-12-02

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 17 | +1.9% | +1.6% | -4.8% | +9.0% | 71% |
| **SPY** | 3m | 17 | +2.8% | +4.2% | -12.6% | +16.2% | 71% |
| **SPY** | 6m | 17 | +6.2% | +8.1% | -14.0% | +21.0% | 76% |
| **USO** | 1m | 17 | +2.4% | -2.2% | -13.0% | +22.9% | 41% |
| **USO** | 3m | 17 | +3.4% | -0.8% | -14.5% | +29.9% | 41% |
| **USO** | 6m | 17 | +14.1% | +2.6% | -12.4% | +87.1% | 71% |
| **GLD** | 1m | 17 | +2.4% | +2.1% | -5.6% | +9.0% | 76% |
| **GLD** | 3m | 17 | +5.5% | +7.2% | -16.8% | +23.6% | 65% |
| **GLD** | 6m | 17 | +9.5% | +9.8% | -15.8% | +43.8% | 71% |
| **TLT** | 1m | 17 | +0.3% | -0.0% | -6.3% | +8.2% | 47% |
| **TLT** | 3m | 17 | -1.5% | -1.1% | -15.3% | +11.9% | 35% |
| **TLT** | 6m | 17 | -4.8% | -3.6% | -21.3% | +7.0% | 35% |

**Episodes (последни 5 от 17):**
- `2025-06-12 → 2025-06-16` (3d)
- `2025-09-03 → 2025-10-24` (38d)
- `2025-11-26 → 2026-03-06` (49d)
- `2026-04-20 → 2026-04-24` (4d)
- `2026-08-07 → 2026-09-03` (19d)

### `dollar_squeeze` — Dollar squeeze (UUP 4w > +2%)
_Доларова сила — често крос-asset stress signal._  
**Episodes:** 21 · **Total matching days:** 314 · **History:** 2021-05-17 → 2026-12-02

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 21 | +0.2% | -0.0% | -8.7% | +7.0% | 48% |
| **SPY** | 3m | 21 | +1.6% | +2.7% | -13.7% | +9.1% | 62% |
| **SPY** | 6m | 21 | +2.5% | +1.3% | -16.4% | +16.9% | 67% |
| **USO** | 1m | 21 | -0.2% | -1.7% | -21.8% | +55.8% | 43% |
| **USO** | 3m | 21 | +3.4% | -0.6% | -12.7% | +64.3% | 43% |
| **USO** | 6m | 21 | +8.0% | -0.1% | -16.0% | +75.1% | 48% |
| **GLD** | 1m | 21 | -1.0% | -0.2% | -12.4% | +7.6% | 43% |
| **GLD** | 3m | 21 | +0.7% | +1.3% | -15.8% | +19.0% | 62% |
| **GLD** | 6m | 21 | +5.5% | +2.7% | -15.8% | +55.5% | 62% |
| **TLT** | 1m | 21 | -0.2% | -0.1% | -5.6% | +5.2% | 48% |
| **TLT** | 3m | 21 | -3.4% | -3.4% | -17.3% | +8.7% | 33% |
| **TLT** | 6m | 21 | -6.4% | -6.2% | -21.4% | +4.6% | 24% |

**Episodes (последни 5 от 21):**
- `2025-10-09 → 2025-11-03` (8d)
- `2026-02-25 → 2026-03-30` (13d)
- `2026-06-05 → 2026-07-01` (13d)
- `2026-09-21 → 2026-10-15` (16d)
- `2026-11-13 → 2026-12-02` (10d)

### `energy_outperformance` — Енергията води (XLE/SPY ratio в нагоре trend)
_XLE/SPY ratio в горните 15% от 52w range — енергията outperform-ва._  
**Episodes:** 0 · **Total matching days:** 0 · **History:** 2021-05-17 → 2026-12-02

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|



---

## 5. Persistent макро аномалии (US + EU + CN)

_Серии, появили се в top_anomalies на macro_state в няколко поредни snapshots. Сегашната history е малка (~2 weeks); pers signal става информативен с time._

### US (9 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **US_PMI_COMPOSITE** | S&P Global US Composite PMI | growth | diffusion_indices | 6 | 2.60 | 2.60 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | ✓ |
| **PPIFIS** | PPI — Final Demand (производствени цени) | inflation | headline_measures | 6 | 2.52 | 2.54 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | - |
| **US_PMI_SVCS** | S&P Global US Services PMI | growth | diffusion_indices | 6 | 2.09 | 2.09 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | ✓ |
| **LABOR_SHARE_NBS** | Labor share — нефермерски бизнес | labor | labor_share | 6 | 2.08 | 2.08 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | ✓ |
| **US_PMI_MFG** | S&P Global US Manufacturing PMI | growth | diffusion_indices | 6 | 2.07 | 2.07 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | ✓ |
| **HY_OAS** | High Yield спред (HY OAS) | liquidity | credit_spreads | 2 | 2.39 | 2.41 | 2026-11-23 00:00:00 | 2026-11-28 00:00:00 | - |
| **MICH_INFL_1Y** | Инфлационни очаквания (Michigan, 1 година) | inflation | expectations | 2 | 2.16 | 2.16 | 2026-11-07 00:00:00 | 2026-11-14 00:00:00 | - |
| **BOPGSTB** | Търговско салдо, стоки и услуги (млрд. $) | external | external_trade | 1 | 2.25 | 2.25 | 2026-11-28 00:00:00 | 2026-11-28 00:00:00 | - |
| **CPI_GOODS** | CPI — стоки (commodities) | inflation | goods_services | 1 | 2.06 | 2.06 | 2026-11-07 00:00:00 | 2026-11-07 00:00:00 | - |

### EU (9 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **EA_BUND_2Y** | Bund 2Y benchmark yield | credit | sovereign_yields | 6 | 5.21 | 5.21 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | - |
| **EA_OAT_BUND_SPREAD** | OAT-Bund spread (FR-DE 10Y, pp) | credit | sovereign_spreads | 6 | 4.72 | 5.17 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | ✓ |
| **FR_10Y** | France 10Y government bond yield | credit | sovereign_yields | 6 | 2.66 | 2.70 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | ✓ |
| **EA_TRADE_BALANCE** | Търговски баланс (стоки, извън-ЕА, M€, SCA) | external | external_balance | 6 | 2.30 | 2.32 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | - |
| **EA_SELLING_PRICE_EXP** | Очаквания за продажни цени (промишленост, 3m напред) | inflation | sentiment | 6 | 2.26 | 2.28 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | - |
| **EA_HICP_ENERGY** | HICP енергия, YoY | inflation | headline_measures | 6 | 2.18 | 2.19 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | - |
| **EA_EMPLOYMENT_PERSONS** | Заетост — брой наети (нац. сметки, EA-20, хил. лица) | labor | employment | 6 | 2.12 | 2.14 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | ✓ |
| **DE_10Y** | Germany 10Y Bund yield (Maastricht measure) | credit | sovereign_yields | 6 | 2.09 | 2.25 | 2026-11-07 00:00:00 | 2026-11-28 00:00:00 | ✓ |
| **EA_GOV_INTEREST** | Лихвени плащания на държавата (% от БВП) | fiscal | fiscal | 1 | 2.02 | 2.02 | 2026-11-28 00:00:00 | 2026-11-28 00:00:00 | ✓ |

### CN (5 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **CN_YOUTH_UNEMPLOYMENT** | Младежка безработица (16-24 г., %) | labor | unemployment | 10 | 2.23 | 2.23 | 2026-11-07 00:00:00 | 2026-12-01 00:00:00 | ✓ |
| **CN_LPR_1Y** | 1-годишен Loan Prime Rate (PBoC) | credit | rates | 8 | 2.53 | 2.53 | 2026-11-07 00:00:00 | 2026-12-01 00:00:00 | ✓ |
| **CN_CGB_10Y** | 10Y China Government Bond yield | credit | rates | 6 | 2.19 | 2.19 | 2026-11-07 00:00:00 | 2026-11-22 00:00:00 | - |
| **CN_GDP_DEFLATOR_Q** | БВП дефлатор (тримесечен, YoY %) | inflation | deflator_quarterly | 3 | 2.15 | 2.15 | 2026-11-26 00:00:00 | 2026-12-01 00:00:00 | - |
| **CN_RE_INVEST_YOY** | Инвестиции в имоти — натрупани от началото на годината (YoY %) | property | investment | 3 | 2.07 | 2.07 | 2026-11-26 00:00:00 | 2026-12-01 00:00:00 | ✓ |



---

## 6. US Macro State — пълен snapshot

**Дата:** 2026-11-28 00:00:00 · **Generated:** 2026-11-28 14:34:30.400978+00:00

**Режим:** `policy_dilemma` (Policy dilemma)  
**Primary driver:** `stagflation_test`

### Lens scores
| Lens | Score | Direction | Breadth % | N anomalies | N new extremes |
|---|---:|---|---:|---:|---:|
| **labor** | 44.2 | mixed | 37.0% | 1 | 1 |
| **growth** | 49.7 | mixed | 44.0% | 3 | 3 |
| **inflation** | 38.5 | mixed | 33.3% | 2 | 1 |
| **liquidity** | 33.4 | contracting | 26.3% | 1 | 0 |
| **external** | 16.9 | contracting | 33.3% | 0 | 0 |

### Top anomalies (7 серии)
| Series ID | Name BG | Lens | Peer group | Z | Direction | Value | Last obs | NEW-EXT |
|---|---|---|---|---:|---|---:|---|:---:|
| **US_PMI_COMPOSITE** | S&P Global US Composite PMI | growth | diffusion_indices | +2.60 | up | 58.40 | 2026-09-01 | ✓ max |
| **PPIFIS** | PPI — Final Demand (производствени цени) | inflation | headline_measures | +2.54 | up | 6.52 | 2026-10-01 | - |
| **HY_OAS** | High Yield спред (HY OAS) | liquidity | credit_spreads | +2.41 | up | 3.77 | 2026-11-26 | - |
| **BOPGSTB** | Търговско салдо, стоки и услуги (млрд. $) | external | external_trade | -2.25 | down | -105047.00 | 2026-09-01 | - |
| **US_PMI_SVCS** | S&P Global US Services PMI | growth | diffusion_indices | +2.09 | up | 58.80 | 2026-09-01 | ✓ max |
| **LABOR_SHARE_NBS** | Labor share — нефермерски бизнес | labor, inflation | labor_share | -2.08 | down | 93.73 | 2026-07-01 | ✓ min |
| **US_PMI_MFG** | S&P Global US Manufacturing PMI | growth | diffusion_indices | +2.07 | up | 55.90 | 2026-09-01 | ✓ max |

### Narrative hints от макро лещите
- **US_PMI_COMPOSITE**: Markit композит — global benchmark, complement към ISM. Flash + final estimates.
- **PPIFIS**: Производствени цени → consumer prices с 1-3 месечен lag. Водещ за CPI при трендови промени.
- **HY_OAS**: Risk premium на junk bonds. Spikes предхождат equity volatility и рецесионен стрес. < 300 bps = risk-on; > 800 bps = distress.
- **BOPGSTB**: Census/BEA, месечно. Дефицитът расте и при силно вътрешно търсене, затова посоката е U около собствената норма.
- **US_PMI_SVCS**: Markit services — global comparable. ISM Services има различна methodology.
- **LABOR_SHARE_NBS**: BLS productivity data. Cyclical fluctuations, но структурният trend е низходящ.
- **US_PMI_MFG**: Markit mfg — comparable cross-country. ISM е US-only.

### Cross-lens divergences (6 entries)
- 🔔 **?**
  - `pair_id`: stagflation_test
  - `name_bg`: Labor tightness × Inflation pressure
  - `question_bg`: Дали labor tightness потвърждава inflation pressure (стагфлация)?
  - `state`: a_down_b_up
  - `interpretation`: Policy dilemma — labor loose, но inflation still hot.
  - `slot_a_label`: Labor tightness
  - `slot_b_label`: Inflation pressure
  - `breadth_a`: 0.1
  - `breadth_b`: 0.833
  - `state_raw`: transition
  - `breadth_a_raw`: 0.6
  - `breadth_b_raw`: 1.0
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
  - `breadth_a_raw`: 0.6
  - `breadth_b_raw`: 1.0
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
  - `breadth_a_raw`: 1.0
  - `breadth_b_raw`: 1.0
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
  - `breadth_b_raw`: 0.6
- 🔔 **?**
  - `pair_id`: model_vs_market
  - `name_bg`: Model-implied × Market-implied inflation
  - `question_bg`: Дали underlying persistence и market pricing-а са съгласни за инфлацията?
  - `state`: both_up
  - `interpretation`: Съгласие — underlying persistent + пазар pricing-ва inflation. Fed зад кривата.
  - `slot_a_label`: Модел (sticky inflation)
  - `slot_b_label`: Пазар (breakevens + survey)
  - `breadth_a`: 1.0
  - `breadth_b`: 1.0
  - `state_raw`: both_up
  - `breadth_a_raw`: 1.0
  - `breadth_b_raw`: 1.0

### Executive narrative
> Policy dilemma — labor market е loose, но инфлацията remains hot. Fed е заклещен между двата мандата. Най-отклонена леща: Инфлация и цени — breadth 93% (разширяване), 2 аномалии, 1 нови екстремума. Expectations също нагоре — de-anchoring в ход, рискът ескалира. За наблюдение следващия релиз: US_PMI_COMPOSITE, US_PMI_SVCS (нови 5-годишни екстремуми).

### Supporting signals
- Най-силна аномалия: US_PMI_COMPOSITE z=+2.60 · NEW-5Y-MAX
- 4 нови екстремуми в top-7 (lookback 5г.)
- Активни двойки: Stagflation test=a_down_b_up; Inflation anchoring=both_up; Credit × Policy=a_down_b_up



---

## 7. EU Macro State — пълен snapshot

**Дата:** 2026-11-28 00:00:00 · **Generated:** 2026-11-28 14:34:07.221775+00:00

**Режим:** `policy_dilemma` (Policy dilemma)  
**Primary driver:** `stagflation_test`

### Lens scores
| Lens | Score | Direction | Breadth % | N anomalies | N new extremes |
|---|---:|---|---:|---:|---:|
| **labor** | 37.4 | contracting | 42.9% | 1 | 1 |
| **growth** | 42.3 | mixed | 25.0% | 1 | 0 |
| **inflation** | 41.5 | mixed | 50.0% | 2 | 0 |
| **credit** | 37.4 | contracting | 36.8% | 4 | 2 |
| **external** | 70.3 | expanding | 50.0% | 1 | 0 |

### Top anomalies (9 серии)
| Series ID | Name BG | Lens | Peer group | Z | Direction | Value | Last obs | NEW-EXT |
|---|---|---|---|---:|---|---:|---|:---:|
| **EA_BUND_2Y** | Bund 2Y benchmark yield | credit | sovereign_yields | +5.21 | up | 3.39 | 2026-10-01 | - |
| **EA_OAT_BUND_SPREAD** | OAT-Bund spread (FR-DE 10Y, pp) | credit | sovereign_spreads | +5.17 | up | 1.47 | 2026-10-01 | ✓ max |
| **FR_10Y** | France 10Y government bond yield | credit | sovereign_yields | +2.70 | up | 4.89 | 2026-10-01 | ✓ max |
| **EA_TRADE_BALANCE** | Търговски баланс (стоки, извън-ЕА, M€, SCA) | external | external_balance | -2.32 | down | -8677.60 | 2026-09-01 | - |
| **EA_HICP_ENERGY** | HICP енергия, YoY | inflation | headline_measures | +2.19 | up | 21.00 | 2026-10-01 | - |
| **EA_SELLING_PRICE_EXP** | Очаквания за продажни цени (промишленост, 3m напред) | inflation, growth | sentiment | +2.15 | up | 25.00 | 2026-11-01 | - |
| **EA_EMPLOYMENT_PERSONS** | Заетост — брой наети (нац. сметки, EA-20, хил. лица) | labor | employment | -2.14 | down | 0.37 | 2026-07-01 | ✓ min |
| **DE_10Y** | Germany 10Y Bund yield (Maastricht measure) | credit | sovereign_yields | +2.06 | up | 3.42 | 2026-10-01 | - |
| **EA_GOV_INTEREST** | Лихвени плащания на държавата (% от БВП) | fiscal | fiscal | +2.02 | up | 2.40 | 2026-04-01 | ✓ max |

### Narrative hints от макро лещите
- **EA_BUND_2Y**: EA-aggregate 2Y yield. Curve slope (10Y-2Y) проксира policy expectations и recession risk.
- **EA_OAT_BUND_SPREAD**: Core-but-not-DE EA stress proxy. Captures France-specific stress (e.g., 2024 budget crisis).
- **FR_10Y**: France sovereign yield — компонент на OAT-Bund spread. Core-but-not-DE EA stress indicator.
- **EA_TRADE_BALANCE**: Стоковият баланс с третите страни. Срив към дефицит (2022) = енергийната сметка изпреварва износа. Полярност +1.
- **EA_HICP_ENERGY**: Volatile component на headline. Oil shock dependent. Headline-core gap explainer; de-singleton-ва headline_measures.
- **EA_SELLING_PRICE_EXP**: Forward-looking inflation сигнал от business side — мениджърите казват дали ще вдигат цени. Изпреварва HICP с 3-6 месеца.
- **EA_EMPLOYMENT_PERSONS**: Домашна концепция за заетост (брой наети) от тримесечните нац. сметки. Допълва employment RATE (EA_LFS_EMP) с обемен сигнал — същата полярност. De-singleton-ва employment.
- **DE_10Y**: Germany 10Y, Maastricht-criterion measure. Reference за BTP-Bund / OAT-Bund spread изчисления.
- **EA_GOV_INTEREST**: Без сезонно изглаждане (Евростат не дава SCA). Повече лихви е по-зле за бюджета.

### Cross-lens divergences (7 entries)
- 🔔 **?**
  - `pair_id`: stagflation_test
  - `name_bg`: Стагфлационен тест
  - `question_bg`: Заплатите ли движат услугите нагоре?
  - `state`: a_down_b_up
  - `interpretation`: Sticky services без wage support — не sustainable. Очаквай корекция надолу в core.
  - `slot_a_label`: Натиск от заплати
  - `slot_b_label`: Базова/услуги инфлация
  - `breadth_a`: 0.0
  - `breadth_b`: 1.0
  - `state_raw`: both_up
  - `breadth_a_raw`: 1.0
  - `breadth_b_raw`: 1.0
- 🔔 **?**
  - `pair_id`: ecb_transmission
  - `name_bg`: Трансмисия на ЕЦБ политиката
  - `question_bg`: ЕЦБ hike-овете стигат ли до банковото кредитиране?
  - `state`: transition
  - `interpretation`: Смесена картина — типично около policy turning points.
  - `slot_a_label`: Политика (реална лихва + баланс)
  - `slot_b_label`: Банково кредитиране (свиване)
  - `breadth_a`: 0.5
  - `breadth_b`: 0.5
  - `state_raw`: transition
  - `breadth_a_raw`: 0.5
  - `breadth_b_raw`: 0.5
- 🔔 **?**
  - `pair_id`: fragmentation_risk
  - `name_bg`: Фрагментационен риск
  - `question_bg`: ЕЦБ hike-овете разширяват ли периферните spreads?
  - `state`: transition
  - `interpretation`: Mixed signals — гледай individual country drivers.
  - `slot_a_label`: Политика (реална лихва + баланс)
  - `slot_b_label`: Sovereign spreads (BTP/OAT-Bund)
  - `breadth_a`: 0.5
  - `breadth_b`: 1.0
  - `state_raw`: transition
  - `breadth_a_raw`: 0.5
  - `breadth_b_raw`: 1.0
- 🔔 **?**
  - `pair_id`: inflation_anchoring
  - `name_bg`: Закотвеност на инфлационните очаквания
  - `question_bg`: Headline отскача — очакванията остават ли закотвени?
  - `state`: a_up_b_down
  - `interpretation`: Headline ↑ но expectations стабилни/ниски — temporary shock interpretation; anchoring intact.
  - `slot_a_label`: Реализирана headline инфлация
  - `slot_b_label`: SPF дългосрочни очаквания
  - `breadth_a`: 1.0
  - `breadth_b`: 0.0
  - `state_raw`: a_up_b_down
  - `breadth_a_raw`: 1.0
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
  - `breadth_b`: 1.0
  - `state_raw`: insufficient_data
  - `breadth_a_raw`: None
  - `breadth_b_raw`: 1.0
- 🔔 **?**
  - `pair_id`: sentiment_vs_hard_data
  - `name_bg`: Очаквания срещу твърди данни
  - `question_bg`: Sentiment отразява ли реалната икономика?
  - `state`: transition
  - `interpretation`: Sentiment turn обикновено leads hard data 3-6mo.
  - `slot_a_label`: Sentiment (ESI, confidence)
  - `slot_b_label`: Hard activity (IP, retail, GDP)
  - `breadth_a`: 0.444
  - `breadth_b`: 0.25
  - `state_raw`: transition
  - `breadth_a_raw`: 0.444
  - `breadth_b_raw`: 0.75
- 🔔 **?**
  - `pair_id`: growth_labor_lead_lag
  - `name_bg`: Растеж срещу труд (lead-lag)
  - `question_bg`: Активността и пазарът на труда движат ли се заедно?
  - `state`: both_down
  - `interpretation`: Синхронно забавяне: активността и трудът отслабват заедно. Late-cycle — гледай дали инфлацията позволява отговор на ЕЦБ.
  - `slot_a_label`: Твърда активност (IP, retail, GDP)
  - `slot_b_label`: Пазар на труда (сила)
  - `breadth_a`: 0.25
  - `breadth_b`: 0.25
  - `state_raw`: transition
  - `breadth_a_raw`: 0.75
  - `breadth_b_raw`: 0.5

### Executive narrative
> Policy dilemma — labor market е loose, но инфлацията remains hot. ЕЦБ е заклещена между инфлацията и растежа. Най-отклонена леща: Финансови условия, кредит и спредове — breadth 72% (смесено), 4 аномалии, 2 нови екстремума. Обаче inflation expectations остават anchored — ЕЦБ narrative-ът за момента държи. За наблюдение следващия релиз: EA_OAT_BUND_SPREAD, FR_10Y (нови 5-годишни екстремуми).

### Supporting signals
- Най-силна аномалия: EA_BUND_2Y z=+5.21
- 4 нови екстремуми в top-9 (lookback 5г.)
- Активни двойки: Stagflation test=a_down_b_up; Inflation anchoring=a_up_b_down; Growth × Labor=both_down



---

## 8. CN Macro State — пълен snapshot

**Дата:** 2026-12-01 00:00:00 · **Generated:** NaT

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
| `date` | 2026-11-27 |
| `as_of` | 2026-11-27 |
| `regime` | REFLATION |
| `alignment_score` | 2.0 |
| `gms_score` | 0.0 |
| `gms_max` | 8 |
| `gms_tier` | LOW |
| `ks_status` | active |

_4W GAP панелът (spy_4w..iwm_4w), `signal` и KS variant/portfolio етикетите нямат жив източник — ръчната серия (vrm_week) е пенсионирана 07.2026._



---

## 10. Rotation events — US + EU, пълни списъци

### US (period: 2026-11-27 → 2026-12-02)

**stable_winner (1m):** +6 entered, -8 exited
  - **Entered:** GM, KO, PSX, TGT, TRV, WBD _(включително 1 за първи път в историята: KO)_
  - **Exited:** DVA, ETR, IBKR, INTC, STLD, STT, USB, VRT

**stable_winner (3m):** +3 entered, -7 exited
  - **Entered:** AIZ, EVRG, KO
  - **Exited:** ADM, AES, DAL, INTC, LITE, NEM, NTRS

**quality_dip (1m):** +8 entered, -8 exited
  - **Entered:** DVA, ETR, IBKR, INTC, STLD, STT, USB, VRT _(включително 1 за първи път в историята: INTC)_
  - **Exited:** AES, FDX, GM, KO, PSX, TGT, TRV, WBD

**quality_dip (3m):** +6 entered, -4 exited
  - **Entered:** ADM, DAL, INTC, LITE, NEM, NTRS _(включително 1 за първи път в историята: INTC)_
  - **Exited:** AIZ, EVRG, FDX, KO

**faded_bounce (1m):** +10 entered, -9 exited
  - **Entered:** CSGP, FIS, GIS, ICE, LDOS, LEN, NFLX, PNR, SHW, TSCO
  - **Exited:** ARE, BLDR, BR, CMG, EQT, KMI, TTD, VRSK, VST

**faded_bounce (3m):** +4 entered, -3 exited
  - **Entered:** APTV, ARES, CMG, SHW _(включително 1 за първи път в историята: APTV)_
  - **Exited:** COIN, LULU, PYPL

### EU (period: 2026-11-27 → 2026-12-02)

**stable_winner (1m):** +5 entered, -8 exited
  - **Entered:** LPP.WA, MAERSK-B.CO, NOKIA.HE, PKN.WA, SPSN.SW _(включително 1 за първи път в историята: MAERSK-B.CO)_
  - **Exited:** AALB.AS, ANA.MC, BEZ.L, BLND.L, COFB.BR, FRO.OL, GL9.IR, SPM.MI

**stable_winner (3m):** +3 entered, -11 exited
  - **Entered:** MAERSK-B.CO, REP.MC, VOD.L _(включително 1 за първи път в историята: MAERSK-B.CO)_
  - **Exited:** ASML.AS, BCP.LS, BG.VI, DANSKE.CO, EMG.L, INDU-C.ST, INGA.AS, PUM.DE, SDZ.SW, SPM.MI, ZEG.L

**quality_dip (1m):** +9 entered, -5 exited
  - **Entered:** AALB.AS, BEZ.L, BLND.L, BMPS.MI, COFB.BR, DHL.DE, FRO.OL, GL9.IR, SPM.MI _(включително 4 за първи път в историята: AALB.AS, BLND.L, BMPS.MI, DHL.DE)_
  - **Exited:** ALLN.SW, LPP.WA, NOKIA.HE, PKN.WA, SPSN.SW

**quality_dip (3m):** +13 entered, -4 exited
  - **Entered:** ASML.AS, BCP.LS, BG.VI, BMPS.MI, DANSKE.CO, DHL.DE, EMG.L, INDU-C.ST, INGA.AS, PUM.DE, SDZ.SW, SPM.MI, ZEG.L _(включително 3 за първи път в историята: BMPS.MI, DHL.DE, SDZ.SW)_
  - **Exited:** ALLN.SW, ANA.MC, REP.MC, VOD.L

**faded_bounce (1m):** +10 entered, -9 exited
  - **Entered:** BMW.DE, BOL.PA, DSY.PA, GFC.PA, HEI.DE, JMT.LS, MRO.L, PGHN.SW, RNO.PA, UMG.AS _(включително 3 за първи път в историята: BMW.DE, HEI.DE, JMT.LS)_
  - **Exited:** ALO.PA, BTRW.L, BWY.L, CMBN.SW, SAP.DE, SIKA.SW, TOM.OL, TW.L, VPK.AS

**faded_bounce (3m):** +10 entered, -6 exited
  - **Entered:** BMW.DE, BWY.L, CVC.AS, EQT.ST, GFC.PA, ICG.L, MRO.L, RHM.DE, SAMPO.HE, UMG.AS _(включително 3 за първи път в историята: BMW.DE, MRO.L, SAMPO.HE)_
  - **Exited:** BALD-B.ST, CMBN.SW, ORSTED.CO, SIKA.SW, SQN.SW, VPK.AS



---

## 11. COT positioning — текуща картина (cot_monitor)

### COT Monitor (38 markets) (snapshot: 2026-11-17 00:00:00)
_Percentile = пълна история, N седмици (`hist_weeks`) — несравним между пазари._
| Market | Asset class | Net position | Net % | Percentile (пълна история) | Ист. седмици | Weekly change |
|---|---|---:|---:|---:|---:|---:|
| **soymeal** | Commodities | 86283 | 90.2 | 90.2 | 1067 | -118410 |
| **rbob** | Commodities | 79636 | 87.3 | 87.3 | 1067 | -13955 |
| **sugar** | Commodities | 181463 | 85.0 | 85.0 | 1067 | -87545 |
| **bitcoin** | Crypto | -1211 | 76.7 | 76.7 | 450 | 3731 |
| **copper** | Commodities | 27347 | 72.9 | 72.9 | 1067 | -20662 |
| **aud** | FX | 37980 | 71.9 | 71.9 | 1067 | -14517 |
| **gbpfx** | FX | 28790 | 69.5 | 69.5 | 1067 | 4686 |
| **cotton** | Commodities | 48998 | 68.1 | 68.1 | 1067 | -17468 |
| **sp500** | US Equities | -234978 | 67.2 | 67.2 | 1067 | 136267 |
| **soybeans** | Commodities | 99698 | 61.6 | 61.6 | 1067 | -107238 |
| **jpy** | FX | -23790 | 53.8 | 53.8 | 1067 | -900 |
| **russell** | US Equities | -42353 | 52.4 | 52.4 | 603 | 10682 |
| **dxy** | FX | -1251 | 51.4 | 51.4 | 1067 | -4434 |
| **nasdaq** | US Equities | -10928 | 45.5 | 45.5 | 1067 | -11878 |
| **coffee** | Commodities | 6767 | 43.9 | 43.9 | 1067 | -9580 |
| **gold** | Commodities | 104270 | 42.2 | 42.2 | 1067 | -4415 |
| **brent** | Commodities | 3091 | 38.0 | 38.0 | 250 | 1932 |
| **soyoil** | Commodities | 4024 | 38.0 | 38.0 | 1067 | -65834 |
| **cattle** | Commodities | 43321 | 37.9 | 37.9 | 1067 | -7822 |
| **us30y** | Rates | -145229 | 36.5 | 36.5 | 1067 | 17528 |
| **heatingoil** | Commodities | 4453 | 32.8 | 32.8 | 1067 | -8868 |
| **vix** | Volatility | -72916 | 32.3 | 32.3 | 1026 | -52026 |
| **corn** | Commodities | -71080 | 24.7 | 24.7 | 1067 | -217337 |
| **eurfx** | FX | -76587 | 21.5 | 21.5 | 1067 | -7747 |
| **us2y** | Rates | -1288895 | 18.0 | 18.0 | 1067 | -3347 |
| **platinum** | Commodities | -675 | 14.4 | 14.4 | 1067 | -7290 |
| **wheat** | Commodities | -83763 | 13.6 | 13.6 | 1067 | -32629 |
| **us5y** | Rates | -2224698 | 10.8 | 10.8 | 1067 | -107154 |
| **silver** | Commodities | 17 | 10.2 | 10.2 | 1067 | -3729 |
| **usultra10y** | Rates | -343870 | 9.5 | 9.5 | 557 | -25393 |
| **chf** | FX | -19763 | 8.2 | 8.2 | 1067 | -6156 |
| **wti** | Commodities | 60819 | 8.2 | 8.2 | 1067 | -41087 |
| **cocoa** | Commodities | -20268 | 7.8 | 7.8 | 1067 | -9414 |
| **cad** | FX | -72118 | 6.1 | 6.1 | 1067 | 18995 |
| **natgas** | Commodities | -211476 | 3.1 | 3.1 | 1067 | -54628 |
| **palladium** | Commodities | -14816 | 0.9 | 0.9 | 1067 | -2673 |
| **us10y** | Rates | -2482443 | 0.3 | 0.3 | 1067 | -375219 |
| **hogs** | Commodities | -52250 | 0.1 | 0.1 | 1067 | -11117 |



---

## 12. Momentum leaders (SP500 + STOXX600)

### SP500 momentum top 20
| Rank | Symbol | Sector | Mom score | 1m | 3m | 6m | 12m | Sharpe | Drawdown |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **MRNA** | Healthcare | 97.5 | 14.4% | 67.5% | 415.0% | 814.0% | 1.77 | -34.2% |
| 2 | **OKTA** | Technology | 92.1 | 13.8% | 28.9% | 68.7% | 129.2% | 1.31 | -33.1% |
| 3 | **CRL** | Healthcare | 91.1 | 7.1% | 24.3% | 101.6% | 92.2% | 1.41 | -33.9% |
| 4 | **PANW** | Technology | 89.0 | 15.0% | 23.2% | 44.3% | 87.3% | 1.37 | -35.7% |
| 5 | **TGT** | Consumer Defensive | 84.6 | 12.1% | 8.7% | 43.3% | 78.1% | 2.08 | -12.9% |
| 6 | **CRWD** | Technology | 84.3 | -1.1% | 17.6% | 28.0% | 91.9% | 1.02 | -37.2% |
| 7 | **VTRS** | Healthcare | 83.8 | 6.5% | 16.3% | 28.7% | 78.6% | 1.94 | -19.0% |
| 8 | **SWK** | Industrials | 83.5 | 5.6% | 17.4% | 46.2% | 55.9% | 1.21 | -26.1% |
| 9 | **RVTY** | Healthcare | 83.3 | 3.3% | 19.6% | 55.0% | 48.2% | 0.95 | -30.1% |
| 10 | **MPC** | Energy | 81.7 | -11.8% | -1.9% | 42.5% | 122.0% | 1.64 | -28.4% |
| 11 | **HAS** | Consumer Cyclical | 81.0 | -4.0% | 21.6% | 36.1% | 46.4% | 0.91 | -27.3% |
| 12 | **PSX** | Energy | 81.0 | -7.6% | -0.8% | 38.3% | 100.9% | 1.71 | -20.2% |
| 13 | **APA** | Energy | 80.9 | -1.6% | 8.0% | 26.8% | 98.6% | 1.40 | -27.7% |
| 14 | **VLO** | Energy | 80.7 | -6.1% | -2.2% | 37.5% | 114.4% | 1.66 | -29.5% |
| 15 | **BDX** | Healthcare | 80.6 | 8.7% | 15.8% | 50.2% | 35.0% | 1.29 | -23.1% |
| 16 | **GILD** | Healthcare | 80.6 | 2.3% | 17.1% | 36.7% | 40.4% | 1.16 | -21.6% |
| 17 | **HUM** | Healthcare | 80.5 | 5.3% | 8.0% | 32.5% | 71.6% | 1.11 | -43.9% |
| 18 | **TRV** | Financial Services | 79.6 | 2.3% | 11.8% | 41.8% | 39.4% | 1.49 | -9.9% |
| 19 | **AMGN** | Healthcare | 79.4 | 4.2% | 9.6% | 44.3% | 40.7% | 1.15 | -16.6% |
| 20 | **LH** | Healthcare | 79.4 | 7.4% | 15.1% | 47.8% | 33.8% | 1.32 | -13.4% |

### STOXX600 momentum top 20
| Rank | Symbol | Sector | Mom score | 1m | 3m | 6m | 12m | Sharpe | Drawdown |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **ALE.WA** | Consumer Cyclical | 94.8 | 16.5% | 55.0% | 102.9% | 87.2% | 2.45 | -26.4% |
| 2 | **GMAB.CO** | Healthcare | 93.9 | 8.9% | 87.1% | 151.5% | 81.2% | 1.46 | -32.3% |
| 3 | **BME.L** | Consumer Cyclical | 91.8 | 28.9% | 55.1% | 72.0% | 67.5% | 1.66 | -19.8% |
| 4 | **BFT.WA** | Industrials | 90.9 | 18.7% | 36.4% | 56.4% | 71.3% | 2.42 | -17.4% |
| 5 | **TECN.SW** | Healthcare | 90.0 | 1.9% | 29.0% | 63.2% | 82.2% | 1.48 | -28.4% |
| 6 | **ORNBV.HE** | Healthcare | 87.1 | 1.2% | 27.9% | 44.8% | 66.0% | 1.60 | -12.2% |
| 7 | **BPT.L** | Financial Services | 86.7 | 1.6% | 35.9% | 66.5% | 49.9% | 0.95 | -27.8% |
| 8 | **LPP.WA** | Consumer Cyclical | 86.3 | 4.9% | 38.8% | 33.1% | 64.7% | 1.48 | -24.2% |
| 9 | **DSFIR.AS** | Basic Materials | 85.2 | 4.5% | 18.6% | 54.2% | 59.8% | 1.56 | -24.8% |
| 10 | **LOTB.BR** | Consumer Defensive | 85.0 | 6.1% | 19.3% | 29.9% | 80.0% | 2.60 | -11.1% |
| 11 | **FRO.OL** | Energy | 84.5 | -0.7% | 10.8% | 42.4% | 101.0% | 1.52 | -26.2% |
| 12 | **SOON.SW** | Healthcare | 84.1 | 5.6% | 26.7% | 48.3% | 44.2% | 1.49 | -24.7% |
| 13 | **DEMANT.CO** | Healthcare | 83.6 | -4.4% | 19.8% | 36.6% | 67.3% | 1.28 | -24.8% |
| 14 | **ERF.PA** | Healthcare | 82.8 | 2.6% | 23.1% | 37.8% | 50.1% | 1.47 | -20.4% |
| 15 | **BAYN.DE** | Healthcare | 81.8 | 5.3% | 11.7% | 53.8% | 51.8% | 1.13 | -30.6% |
| 16 | **SPM.MI** | Energy | 81.7 | 18.8% | 18.4% | 17.0% | 90.9% | 2.17 | -18.4% |
| 17 | **REP.MC** | Energy | 81.3 | -3.2% | 5.8% | 32.6% | 96.8% | 1.75 | -20.4% |
| 18 | **MOH.AT** | Energy | 81.3 | -5.6% | -5.7% | 54.5% | 131.1% | 2.17 | -23.6% |
| 19 | **DKSH.SW** | Industrials | 80.9 | 5.6% | 22.5% | 30.1% | 43.1% | 2.05 | -11.5% |
| 20 | **OCTV-SDB.ST** | Technology | 80.6 | 12.9% | 25.7% | 29.3% | -% | 1.51 | -20.5% |



---

## 13. Stock Selection — top 15 + bottom 5 (composite score)

### Top 15 (composite score)
| Rank | Ticker | Sector | Composite | Trend | Quality | Value | Risk | 52w ret | P/E | ROE |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | **SNDK** | Information Technology | 2.059 | 1.871 | 1.671 | 1.714 | -0.129 | - | 6.5 | +141.2% |
| 2 | **EIX** | Utilities | 1.663 | 0.259 | 0.886 | 2.968 | -0.869 | - | 6.8 | +18.8% |
| 3 | **MO** | Consumer Staples | 1.588 | 1.386 | 1.835 | 0.778 | 0.009 | - | 15.9 | - |
| 4 | **CF** | Materials | 1.568 | 1.311 | 1.278 | 1.399 | 0.534 | - | 8.5 | +30.9% |
| 5 | **HST** | Real Estate | 1.467 | 2.390 | 0.343 | 1.241 | -0.222 | - | 18.5 | +14.2% |
| 6 | **MU** | Information Technology | 1.398 | 1.734 | 1.165 | 0.736 | -0.459 | - | 10.2 | +88.3% |
| 7 | **DVA** | Health Care | 1.212 | 1.283 | 0.183 | 1.732 | -1.344 | - | 12.7 | +96.8% |
| 8 | **APA** | Energy | 1.174 | 1.064 | 1.169 | 0.749 | 0.184 | - | 7.3 | +33.3% |
| 9 | **NEM** | Materials | 1.140 | -0.040 | 1.794 | 0.933 | 0.469 | - | 12.9 | +27.3% |
| 10 | **MPC** | Energy | 1.061 | 1.401 | 0.332 | 1.093 | -1.027 | - | 7.4 | +60.5% |
| 11 | **VLO** | Energy | 1.046 | 1.227 | 0.342 | 1.193 | -0.484 | - | 8.1 | +46.9% |
| 12 | **HAS** | Consumer Discretionary | 1.042 | 1.710 | 0.943 | 0.113 | 0.099 | - | 16.7 | +139.8% |
| 13 | **SPG** | Real Estate | 1.025 | 0.856 | 1.364 | 0.346 | -1.447 | - | 16.6 | +125.2% |
| 14 | **TRV** | Financials | 1.009 | 1.530 | 0.322 | 0.862 | 0.767 | - | 10.6 | +27.5% |
| 15 | **WDC** | Information Technology | 0.991 | 1.303 | 0.887 | 0.397 | -0.658 | - | 11.6 | +129.6% |

### Bottom 5 (worst composite score)
| Rank | Ticker | Sector | Composite | Trend | Quality | Value | Risk |
|---:|---|---|---:|---:|---:|---:|---:|
| 503 | **AXON** | Industrials | -2.173 | -1.529 | -1.382 | -2.578 | -1.270 |
| 502 | **BA** | Industrials | -1.849 | -0.982 | -2.453 | -1.073 | -1.081 |
| 501 | **TSLA** | Consumer Discretionary | -1.776 | -0.430 | -1.311 | -2.613 | -0.459 |
| 500 | **ARES** | Financials | -1.679 | -1.417 | -1.377 | -1.450 | -1.229 |
| 499 | **COIN** | Financials | -1.557 | -2.982 | -1.193 | 0.000 | -1.584 |



---

## Mета — навигация и употреба

**Този файл е comprehensive raw data dump за downstream AI агенти (parallel-thinking, deep research, custom workflows).** Не е narrative, не е bullet sheet. Структуриран за machine + human парсване.

### Свързани сателитни артефакти

- **Structured briefing:** `briefings/2026-W49.md` — TLDR + 8 sections, ~10KB
- **Narrative briefing:** `briefings/narrative_2026-W49.md` — БГ prose за weekly-story-teller, ~5KB
- **Backtest reports:** `briefings/backtests/backtest_*.md` — пълни forward returns per canonical query
- **Interactive dashboard:** https://tsvetoslavtsachev.github.io/macro-satellite/
- **Raw archives:** `storage/raw/YYYY-MM-DD/` — оригиналните JSON-и от dashboards

### Регенериране

```
cd C:\Projects\macro\macro-satellite
python -m macro_satellite export-week                      # current week
python -m macro_satellite export-week --week 2026-11-30  # anchor date
```

Регенерира се автоматично при weekly-briefing.yml workflow всеки петък 09:00 София.
