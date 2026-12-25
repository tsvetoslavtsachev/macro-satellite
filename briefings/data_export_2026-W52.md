# Сателит — пълен data export за 2026-W52

_Период: 2026-12-21 → 2026-12-27_  
_Генериран: 2026-12-25 13:11 UTC_  
_Тип: comprehensive raw data dump (за downstream analysis с parallel-thinking, deep research, custom workflows)_  
_Различава се от: `2026-W52.md` (structured briefing) и `narrative_2026-W52.md` (prose narrative)._

_Източник: macro-satellite, 12 dashboards, ~100k Parquet rows._


---

## 1. ETF anomalies — пълен universe (всички с |z| >= 1.0σ)

_Седмично изменение vs trailing 13-week distribution на същия symbol. z-score = брой стандартни отклонения от mean._

**6 ETF в universe-а от 37 с |z| >= 1.0σ:**

| Symbol | Week chg | Z-score | Price A | Price B | Date A | Date B | Trailing mean | Trailing std | N base |
|---|---:|---:|---:|---:|---|---|---:|---:|---:|
| **UUP** | -2.66% | -7.36σ | 30.49 | 29.68 | 2026-12-18 | 2026-12-24 | +0.55% | +0.44% | 13 |
| **IBIT** | +8.83% | +2.04σ | 25.82 | 28.10 | 2026-12-18 | 2026-12-24 | -4.13% | +6.35% | 13 |
| **HYG** | +0.43% | +1.34σ | 76.04 | 76.37 | 2026-12-18 | 2026-12-24 | -0.25% | +0.51% | 13 |
| **EFA** | +3.03% | +1.28σ | 97.66 | 100.62 | 2026-12-18 | 2026-12-24 | -0.51% | +2.76% | 13 |
| **VEA** | +2.81% | +1.16σ | 64.67 | 66.49 | 2026-12-18 | 2026-12-24 | -0.71% | +3.03% | 13 |
| **DFEN** | +11.36% | +1.05σ | 52.31 | 58.25 | 2026-12-18 | 2026-12-24 | +0.56% | +10.29% | 13 |


---

## 2. Cross-asset divergence patterns — пълно evaluation

_2 активни canonical patterns от `config/divergence_rules.yaml` (пенсионираните с `enabled: false` не се оценяват — П3а), evaluated за края на седмицата._

### Стагфлационна дивергенция (модел vs наратив) (`stagflation_hint`) — не активен
_S&P 500 нормално нагоре, но реалните потоци казват: енергия+ , отбрана-, инфлационни хеджове-, долар+. Класически 7-15 май 2026 pattern._  
**Window:** 8d ending 2026-12-27 · **Conditions matched:** 0/5

| Symbol | Target | Actual | Match | Price A | Price B | Date A | Date B |
|---|---|---:|:---:|---:|---:|---|---|
| USO | up ≥ 3.0% | -0.44% | ❌ | 136.62 | 136.02 | 2026-12-18 | 2026-12-24 |
| DFEN | down ≥ 3.0% | +11.36% | ❌ | 52.31 | 58.25 | 2026-12-18 | 2026-12-24 |
| GLD | down ≥ 1.0% | -0.46% | ❌ | 333.99 | 332.44 | 2026-12-18 | 2026-12-24 |
| URA | down ≥ 3.0% | +1.39% | ❌ | 30.29 | 30.71 | 2026-12-18 | 2026-12-24 |
| UUP | up ≥ 0.5% | -2.66% | ❌ | 30.49 | 29.68 | 2026-12-18 | 2026-12-24 |

### Risk-on ротация (small caps лидиращи) (`risk_on_rotation`) — не активен
_IWM (small caps) > SPY, XLF + XLY нагоре, dollar надолу, gold надолу. Reflationar narrative._  
**Window:** 7d ending 2026-12-27 · **Conditions matched:** 2/4

| Symbol | Target | Actual | Match | Price A | Price B | Date A | Date B |
|---|---|---:|:---:|---:|---:|---|---|
| IWM | up ≥ 1.5% | +0.47% | ❌ | 266.81 | 268.07 | 2026-12-18 | 2026-12-24 |
| XLF | up ≥ 1.0% | +2.17% | ✅ | 54.91 | 56.10 | 2026-12-18 | 2026-12-24 |
| XLY | up ≥ 1.0% | +1.14% | ✅ | 117.67 | 119.01 | 2026-12-18 | 2026-12-24 |
| GLD | down ≥ 0.5% | -0.46% | ❌ | 333.99 | 332.44 | 2026-12-18 | 2026-12-24 |



---

## 3. Исторически паралели — top 10 най-similar weeks

_Cosine similarity vs 10-ETF macro signature vector (SPY, IWM, TLT, GLD, USO, UUP, HYG, XLE, XLK, XLF). Forward returns 1m/3m/6m за SPY, USO, GLD, TLT, XLE, IWM._

### Паралел #1: 2022-W42 (week ending 2022-10-23)
**Cosine similarity:** 0.6941 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +6.84% | +5.77% | +10.13% |
| **USO** | -0.84% | +1.39% | -3.34% |
| **GLD** | +5.14% | +16.31% | +19.53% |
| **TLT** | +8.92% | +13.99% | +12.05% |
| **XLE** | +7.24% | +4.08% | -2.24% |
| **IWM** | +6.95% | +7.15% | +2.81% |

### Паралел #2: 2025-W30 (week ending 2025-07-27)
**Cosine similarity:** 0.6896 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +1.27% | +6.30% | +8.18% |
| **USO** | -1.07% | -2.23% | -1.20% |
| **GLD** | +1.52% | +22.81% | +48.99% |
| **TLT** | +0.37% | +5.83% | +1.74% |
| **XLE** | +1.30% | +1.11% | +12.95% |
| **IWM** | +4.41% | +11.16% | +18.02% |

### Паралел #3: 2022-W32 (week ending 2022-08-14)
**Cosine similarity:** 0.6788 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -7.96% | -6.69% | -4.46% |
| **USO** | -3.96% | -0.80% | -6.82% |
| **GLD** | -5.56% | -1.97% | +3.27% |
| **TLT** | -6.82% | -15.28% | -10.52% |
| **XLE** | +1.96% | +18.68% | +14.96% |
| **IWM** | -9.04% | -6.72% | -5.02% |

### Паралел #4: 2022-W05 (week ending 2022-02-06)
**Cosine similarity:** 0.6765 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -7.23% | -8.33% | -7.85% |
| **USO** | +31.61% | +26.53% | +10.21% |
| **GLD** | +13.41% | +3.88% | -2.11% |
| **TLT** | -0.89% | -18.23% | -16.21% |
| **XLE** | +12.54% | +20.35% | +6.07% |
| **IWM** | -1.81% | -7.96% | -3.82% |

### Паралел #5: 2025-W03 (week ending 2025-01-19)
**Cosine similarity:** 0.6714 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +2.33% | -11.91% | +5.02% |
| **USO** | -6.74% | -15.80% | -7.99% |
| **GLD** | +8.60% | +22.81% | +23.72% |
| **TLT** | +1.04% | +0.39% | -2.24% |
| **XLE** | -2.83% | -13.26% | -8.51% |
| **IWM** | +0.78% | -17.29% | -1.39% |

### Паралел #6: 2021-W25 (week ending 2021-06-27)
**Cosine similarity:** 0.6655 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +2.91% | +4.06% | +10.31% |
| **USO** | -1.55% | +3.12% | +5.73% |
| **GLD** | +1.11% | -1.97% | +1.43% |
| **TLT** | +5.37% | +3.45% | +4.58% |
| **XLE** | -10.99% | -8.02% | -0.80% |
| **IWM** | -6.31% | -3.97% | -4.41% |

### Паралел #7: 2023-W23 (week ending 2023-06-11)
**Cosine similarity:** 0.6508 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +2.92% | +3.63% | +7.05% |
| **USO** | +6.52% | +24.42% | +5.72% |
| **GLD** | -1.42% | -2.18% | +1.98% |
| **TLT** | -2.16% | -7.41% | -7.24% |
| **XLE** | +2.31% | +13.18% | +1.11% |
| **IWM** | +2.58% | -0.60% | +0.96% |

### Паралел #8: 2022-W30 (week ending 2022-07-31)
**Cosine similarity:** 0.6380 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -3.34% | -5.58% | -1.53% |
| **USO** | -3.31% | -6.70% | -10.95% |
| **GLD** | -2.19% | -6.67% | +9.21% |
| **TLT** | -3.81% | -17.57% | -9.13% |
| **XLE** | +3.60% | +13.81% | +16.34% |
| **IWM** | -1.40% | -2.18% | +1.24% |

### Паралел #9: 2024-W52 (week ending 2024-12-29)
**Cosine similarity:** 0.6341 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +1.60% | -6.61% | +3.34% |
| **USO** | +6.78% | +1.25% | -0.77% |
| **GLD** | +5.71% | +17.67% | +24.78% |
| **TLT** | +1.25% | +3.49% | +0.33% |
| **XLE** | +5.84% | +9.31% | +0.88% |
| **IWM** | +1.96% | -9.87% | -3.11% |

### Паралел #10: 2023-W26 (week ending 2023-07-02)
**Cosine similarity:** 0.6337 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +2.98% | -3.56% | +7.23% |
| **USO** | +14.81% | +27.24% | +4.88% |
| **GLD** | +1.23% | -3.83% | +7.24% |
| **TLT** | -4.66% | -13.84% | -3.94% |
| **XLE** | +7.27% | +11.36% | +3.29% |
| **IWM** | +5.62% | -5.62% | +7.18% |



---

## 4. Backtest на canonical queries

_8 предефинирани hypothesis-а. За всеки: брой episodes в 5y history + forward returns статистика (mean/median/win_rate)._

### `stagflation_signature` — Стагфлационна signature (USO силен, DFEN слаб, GLD слаб)
_Седмици когато USO е +5%+ за 4w, DFEN -3%- за 4w, GLD -1%- за 4w. Reproducира 7-15 май 2026 incident._  
**Episodes:** 16 · **Total matching days:** 96 · **History:** 2021-05-17 → 2026-12-24

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 16 | +2.0% | +2.2% | -3.1% | +7.4% | 69% |
| **SPY** | 3m | 16 | +2.0% | +2.5% | -7.3% | +12.0% | 69% |
| **SPY** | 6m | 16 | +6.1% | +8.6% | -6.8% | +21.8% | 62% |
| **USO** | 1m | 16 | -0.6% | -1.2% | -14.3% | +12.7% | 44% |
| **USO** | 3m | 16 | -1.7% | -5.1% | -18.9% | +30.5% | 44% |
| **USO** | 6m | 16 | +11.1% | +2.1% | -15.9% | +109.4% | 56% |
| **GLD** | 1m | 16 | +2.1% | +0.8% | -7.0% | +9.0% | 69% |
| **GLD** | 3m | 16 | +3.2% | +3.4% | -13.0% | +24.5% | 62% |
| **GLD** | 6m | 16 | +2.7% | +3.4% | -16.1% | +25.3% | 56% |
| **TLT** | 1m | 16 | -1.5% | -1.1% | -6.7% | +3.6% | 31% |
| **TLT** | 3m | 16 | -0.7% | -0.2% | -16.5% | +11.1% | 50% |
| **TLT** | 6m | 16 | -4.2% | -3.9% | -18.0% | +7.5% | 25% |

**Episodes (последни 5 от 16):**
- `2026-03-18 → 2026-04-10` (17d)
- `2026-04-29 → 2026-05-19` (10d)
- `2026-07-17 → 2026-08-03` (5d)
- `2026-09-10 → 2026-10-01` (14d)
- `2026-10-16 → 2026-10-27` (8d)

### `spy_near_high_with_oil_high` — SPY близо до ATH + петролни цени високи
_SPY в рамките на 3% от 52w high, USO в горните 20% от 52w range._  
**Episodes:** 2 · **Total matching days:** 122 · **History:** 2021-05-17 → 2026-12-24

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 2 | +6.3% | +6.3% | +3.5% | +9.1% | 100% |
| **SPY** | 3m | 2 | +6.9% | +6.9% | +3.5% | +10.3% | 100% |
| **SPY** | 6m | 2 | +6.7% | +6.7% | -1.5% | +15.0% | 50% |
| **USO** | 1m | 2 | +5.6% | +5.6% | +4.0% | +7.2% | 100% |
| **USO** | 3m | 2 | +8.7% | +8.7% | -9.9% | +27.4% | 50% |
| **USO** | 6m | 2 | +14.4% | +14.4% | +13.2% | +15.5% | 100% |
| **GLD** | 1m | 2 | +3.5% | +3.5% | -0.2% | +7.2% | 50% |
| **GLD** | 3m | 2 | -5.6% | -5.6% | -13.8% | +2.6% | 50% |
| **GLD** | 6m | 2 | -12.1% | -12.1% | -13.5% | -10.7% | 0% |
| **TLT** | 1m | 2 | -1.4% | -1.4% | -1.8% | -1.0% | 0% |
| **TLT** | 3m | 2 | -4.9% | -4.9% | -6.8% | -2.9% | 0% |
| **TLT** | 6m | 2 | -8.2% | -8.2% | -11.2% | -5.2% | 0% |

**Episodes (последни 5 от 2):**
- `2026-04-08 → 2026-06-15` (47d)
- `2026-07-14 → 2026-11-12` (75d)

### `tlt_yields_high` — Дългосрочни yields високи (TLT депресиран)
_TLT < 90 (proxy за 10Y > ~4.5%)._  
**Episodes:** 8 · **Total matching days:** 513 · **History:** 2021-05-17 → 2026-12-24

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
- `2025-11-03 → 2026-12-24` (281d)

### `late_cycle_warning` — Late-cycle warning: SPY ATH + GLD rising + HYG weak
_SPY близо до ATH (-3% или по-добре), GLD +5%+ за 13w, HYG -2%- за 13w._  
**Episodes:** 1 · **Total matching days:** 1 · **History:** 2021-05-17 → 2026-12-24

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 1 | -1.5% | -1.5% | -1.5% | -1.5% | 0% |
| **SPY** | 3m | 1 | -4.0% | -4.0% | -4.0% | -4.0% | 0% |
| **SPY** | 6m | 1 | -4.0% | -4.0% | -4.0% | -4.0% | 0% |
| **USO** | 1m | 1 | +14.3% | +14.3% | +14.3% | +14.3% | 100% |
| **USO** | 3m | 1 | -8.3% | -8.3% | -8.3% | -8.3% | 0% |
| **USO** | 6m | 1 | -8.3% | -8.3% | -8.3% | -8.3% | 0% |
| **GLD** | 1m | 1 | -6.8% | -6.8% | -6.8% | -6.8% | 0% |
| **GLD** | 3m | 1 | -15.5% | -15.5% | -15.5% | -15.5% | 0% |
| **GLD** | 6m | 1 | -15.5% | -15.5% | -15.5% | -15.5% | 0% |
| **TLT** | 1m | 1 | +2.5% | +2.5% | +2.5% | +2.5% | 100% |
| **TLT** | 3m | 1 | +0.4% | +0.4% | +0.4% | +0.4% | 100% |
| **TLT** | 6m | 1 | +0.4% | +0.4% | +0.4% | +0.4% | 100% |

**Episodes (последни 5 от 1):**
- `2026-09-25 → 2026-09-25` (1d)

### `oil_supply_shock` — Oil supply shock (USO 4w > +15%)
_Рядко event — USO +15% за 4 седмици._  
**Episodes:** 10 · **Total matching days:** 101 · **History:** 2021-05-17 → 2026-12-24

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 10 | -0.1% | +0.6% | -7.2% | +7.8% | 60% |
| **SPY** | 3m | 10 | +1.6% | +0.2% | -8.3% | +11.6% | 50% |
| **SPY** | 6m | 10 | +0.4% | +1.6% | -20.8% | +14.2% | 50% |
| **USO** | 1m | 10 | +4.1% | +0.5% | -15.0% | +52.9% | 50% |
| **USO** | 3m | 10 | +9.9% | +6.4% | -20.7% | +52.2% | 60% |
| **USO** | 6m | 10 | +9.6% | +1.6% | -27.6% | +56.3% | 50% |
| **GLD** | 1m | 10 | -1.2% | -1.9% | -8.3% | +11.7% | 20% |
| **GLD** | 3m | 10 | -2.8% | -1.4% | -16.7% | +6.4% | 40% |
| **GLD** | 6m | 10 | -3.2% | -5.9% | -16.2% | +25.0% | 30% |
| **TLT** | 1m | 10 | -2.4% | -2.7% | -6.0% | +2.5% | 10% |
| **TLT** | 3m | 10 | -6.2% | -4.9% | -17.6% | +4.2% | 20% |
| **TLT** | 6m | 10 | -9.8% | -8.1% | -22.3% | +1.2% | 10% |

**Episodes (последни 5 от 10):**
- `2023-07-26 → 2023-08-01` (3d)
- `2025-06-13 → 2025-06-20` (5d)
- `2026-03-03 → 2026-05-19` (36d)
- `2026-07-22 → 2026-08-03` (8d)
- `2026-09-01 → 2026-09-28` (15d)

### `gold_flight` — Flight to gold (GLD 4w > +5%)
_Сериозен gold rally — често risk-off или real-rates compression сигнал._  
**Episodes:** 17 · **Total matching days:** 294 · **History:** 2021-05-17 → 2026-12-24

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 17 | +1.9% | +1.6% | -4.8% | +9.0% | 71% |
| **SPY** | 3m | 17 | +2.8% | +4.2% | -12.6% | +16.2% | 71% |
| **SPY** | 6m | 17 | +6.2% | +8.1% | -14.0% | +21.0% | 76% |
| **USO** | 1m | 17 | +2.4% | -2.2% | -13.0% | +22.9% | 41% |
| **USO** | 3m | 17 | +3.4% | -0.8% | -14.5% | +29.9% | 41% |
| **USO** | 6m | 17 | +13.6% | +2.6% | -12.4% | +87.1% | 71% |
| **GLD** | 1m | 17 | +2.4% | +2.1% | -5.6% | +9.0% | 76% |
| **GLD** | 3m | 17 | +5.5% | +7.2% | -16.8% | +23.6% | 65% |
| **GLD** | 6m | 17 | +9.4% | +9.8% | -16.6% | +43.8% | 71% |
| **TLT** | 1m | 17 | +0.3% | -0.0% | -6.3% | +8.2% | 47% |
| **TLT** | 3m | 17 | -1.5% | -1.1% | -15.3% | +11.9% | 35% |
| **TLT** | 6m | 17 | -4.8% | -3.7% | -21.3% | +7.0% | 35% |

**Episodes (последни 5 от 17):**
- `2025-06-12 → 2025-06-16` (3d)
- `2025-09-03 → 2025-10-24` (38d)
- `2025-11-26 → 2026-03-06` (49d)
- `2026-04-20 → 2026-04-24` (4d)
- `2026-08-07 → 2026-09-03` (19d)

### `dollar_squeeze` — Dollar squeeze (UUP 4w > +2%)
_Доларова сила — често крос-asset stress signal._  
**Episodes:** 21 · **Total matching days:** 326 · **History:** 2021-05-17 → 2026-12-24

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 21 | +0.0% | -0.0% | -8.7% | +7.0% | 48% |
| **SPY** | 3m | 21 | +1.6% | +2.7% | -13.7% | +9.1% | 62% |
| **SPY** | 6m | 21 | +2.5% | +1.3% | -16.4% | +16.9% | 62% |
| **USO** | 1m | 21 | -0.7% | -5.6% | -21.8% | +55.8% | 43% |
| **USO** | 3m | 21 | +2.9% | -1.3% | -12.7% | +64.3% | 43% |
| **USO** | 6m | 21 | +7.1% | -5.2% | -16.0% | +75.1% | 48% |
| **GLD** | 1m | 21 | -1.0% | -0.2% | -12.4% | +7.6% | 43% |
| **GLD** | 3m | 21 | +0.6% | +1.3% | -16.8% | +19.0% | 62% |
| **GLD** | 6m | 21 | +5.5% | +2.7% | -16.6% | +55.5% | 62% |
| **TLT** | 1m | 21 | -0.1% | -0.1% | -5.6% | +5.2% | 48% |
| **TLT** | 3m | 21 | -3.4% | -3.4% | -17.3% | +8.7% | 33% |
| **TLT** | 6m | 21 | -6.4% | -5.3% | -21.4% | +4.6% | 24% |

**Episodes (последни 5 от 21):**
- `2025-10-09 → 2025-11-03` (8d)
- `2026-02-25 → 2026-03-30` (13d)
- `2026-06-05 → 2026-07-01` (13d)
- `2026-09-21 → 2026-10-15` (16d)
- `2026-11-13 → 2026-12-18` (22d)

### `energy_outperformance` — Енергията води (XLE/SPY ratio в нагоре trend)
_XLE/SPY ratio в горните 15% от 52w range — енергията outperform-ва._  
**Episodes:** 0 · **Total matching days:** 0 · **History:** 2021-05-17 → 2026-12-24

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|



---

## 5. Persistent макро аномалии (US + EU + CN)

_Серии, появили се в top_anomalies на macro_state в няколко поредни snapshots. Сегашната history е малка (~2 weeks); pers signal става информативен с time._

### US (9 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **PPIFIS** | PPI — Final Demand (производствени цени) | inflation | headline_measures | 8 | 2.47 | 2.54 | 2026-11-21 00:00:00 | 2026-12-19 00:00:00 | - |
| **LABOR_SHARE_NBS** | Labor share — нефермерски бизнес | labor | labor_share | 8 | 2.14 | 2.25 | 2026-11-21 00:00:00 | 2026-12-19 00:00:00 | ✓ |
| **US_PMI_COMPOSITE** | S&P Global US Composite PMI | growth | diffusion_indices | 7 | 2.60 | 2.60 | 2026-11-21 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **US_PMI_SVCS** | S&P Global US Services PMI | growth | diffusion_indices | 7 | 2.09 | 2.09 | 2026-11-21 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **US_PMI_MFG** | S&P Global US Manufacturing PMI | growth | diffusion_indices | 7 | 2.07 | 2.07 | 2026-11-21 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **BOPGSTB** | Търговско салдо, стоки и услуги (млрд. $) | external | external_trade | 5 | 2.67 | 2.95 | 2026-11-28 00:00:00 | 2026-12-19 00:00:00 | - |
| **HY_OAS** | High Yield спред (HY OAS) | liquidity | credit_spreads | 5 | 2.28 | 2.41 | 2026-11-23 00:00:00 | 2026-12-19 00:00:00 | - |
| **ICSA** | Нови молби за помощи (седмично) | labor | claims | 2 | 2.15 | 2.15 | 2026-12-05 00:00:00 | 2026-12-19 00:00:00 | ✓ |
| **COMPUTSA** | Завършени жилища (SAAR) | growth | housing_supply | 1 | 2.47 | 2.47 | 2026-12-19 00:00:00 | 2026-12-19 00:00:00 | - |

### EU (10 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **EA_OAT_BUND_SPREAD** | OAT-Bund spread (FR-DE 10Y, pp) | credit | sovereign_spreads | 7 | 5.19 | 5.22 | 2026-11-21 00:00:00 | 2026-12-19 00:00:00 | ✓ |
| **EA_BUND_2Y** | Bund 2Y benchmark yield | credit | sovereign_yields | 7 | 5.08 | 5.21 | 2026-11-21 00:00:00 | 2026-12-19 00:00:00 | - |
| **FR_10Y** | France 10Y government bond yield | credit | sovereign_yields | 7 | 2.67 | 2.70 | 2026-11-21 00:00:00 | 2026-12-19 00:00:00 | ✓ |
| **EA_TRADE_BALANCE** | Търговски баланс (стоки, извън-ЕА, M€, SCA) | external | external_balance | 7 | 2.46 | 3.28 | 2026-11-21 00:00:00 | 2026-12-19 00:00:00 | - |
| **EA_SELLING_PRICE_EXP** | Очаквания за продажни цени (промишленост, 3m напред) | inflation | sentiment | 7 | 2.20 | 2.28 | 2026-11-21 00:00:00 | 2026-12-19 00:00:00 | - |
| **EA_EMPLOYMENT_PERSONS** | Заетост — брой наети (нац. сметки, EA-20, хил. лица) | labor | employment | 7 | 2.12 | 2.14 | 2026-11-21 00:00:00 | 2026-12-19 00:00:00 | ✓ |
| **DE_10Y** | Germany 10Y Bund yield (Maastricht measure) | credit | sovereign_yields | 5 | 2.06 | 2.06 | 2026-11-21 00:00:00 | 2026-12-05 00:00:00 | - |
| **EA_HICP_ENERGY** | HICP енергия, YoY | inflation | headline_measures | 4 | 2.19 | 2.19 | 2026-11-21 00:00:00 | 2026-11-28 00:00:00 | - |
| **EA_GOV_INTEREST** | Лихвени плащания на държавата (% от БВП) | fiscal | fiscal | 4 | 2.02 | 2.02 | 2026-11-28 00:00:00 | 2026-12-19 00:00:00 | ✓ |
| **EA_IMPORT_PRICE_ENERGY** | Импортни цени — енергия (индекс 2021=100) | external | input_costs | 3 | 2.00 | 2.00 | 2026-12-05 00:00:00 | 2026-12-19 00:00:00 | - |

### CN (5 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **CN_LPR_1Y** | 1-годишен Loan Prime Rate (PBoC) | credit | rates | 10 | 2.53 | 2.53 | 2026-11-23 00:00:00 | 2026-12-21 00:00:00 | ✓ |
| **CN_YOUTH_UNEMPLOYMENT** | Младежка безработица (16-24 г., %) | labor | unemployment | 10 | 2.23 | 2.23 | 2026-11-23 00:00:00 | 2026-12-21 00:00:00 | ✓ |
| **CN_GDP_DEFLATOR_Q** | БВП дефлатор (тримесечен, YoY %) | inflation | deflator_quarterly | 9 | 2.15 | 2.15 | 2026-11-26 00:00:00 | 2026-12-21 00:00:00 | - |
| **CN_RE_INVEST_YOY** | Инвестиции в имоти — натрупани от началото на годината (YoY %) | property | investment | 9 | 2.07 | 2.08 | 2026-11-26 00:00:00 | 2026-12-21 00:00:00 | ✓ |
| **CN_CGB_10Y** | 10Y China Government Bond yield | credit | rates | 3 | 2.01 | 2.02 | 2026-12-12 00:00:00 | 2026-12-19 00:00:00 | ✓ |



---

## 6. US Macro State — пълен snapshot

**Дата:** 2026-12-19 00:00:00 · **Generated:** 2026-12-19 08:45:30.442831+00:00

**Режим:** `transition` (Преходно / смесено)  
**Primary driver:** `none`

### Lens scores
| Lens | Score | Direction | Breadth % | N anomalies | N new extremes |
|---|---:|---|---:|---:|---:|
| **labor** | 45.7 | mixed | 44.4% | 2 | 2 |
| **growth** | 43.9 | mixed | 31.8% | 1 | 0 |
| **inflation** | 41.6 | mixed | 38.9% | 2 | 1 |
| **liquidity** | 34.3 | contracting | 26.3% | 1 | 0 |
| **external** | 18.2 | contracting | 0.0% | 0 | 0 |

### Top anomalies (6 серии)
| Series ID | Name BG | Lens | Peer group | Z | Direction | Value | Last obs | NEW-EXT |
|---|---|---|---|---:|---|---:|---|:---:|
| **BOPGSTB** | Търговско салдо, стоки и услуги (млрд. $) | external | external_trade | -2.95 | down | -120267.00 | 2026-10-01 | - |
| **COMPUTSA** | Завършени жилища (SAAR) | growth, housing | housing_supply | -2.47 | down | -23.15 | 2026-11-01 | - |
| **LABOR_SHARE_NBS** | Labor share — нефермерски бизнес | labor, inflation | labor_share | -2.25 | down | 93.28 | 2026-07-01 | ✓ min |
| **HY_OAS** | High Yield спред (HY OAS) | liquidity | credit_spreads | +2.22 | up | 3.71 | 2026-12-17 | - |
| **ICSA** | Нови молби за помощи (седмично) | labor | claims | -2.15 | down | 181000.00 | 2026-12-12 | ✓ min |
| **PPIFIS** | PPI — Final Demand (производствени цени) | inflation | headline_measures | +2.01 | up | 5.74 | 2026-11-01 | - |

### Narrative hints от макро лещите
- **BOPGSTB**: Census/BEA, месечно. Дефицитът расте и при силно вътрешно търсене, затова посоката е U около собствената норма.
- **COMPUTSA**: Завършва construction pipeline (12-18m след starts). Превишение спрямо sales = inventory build.
- **LABOR_SHARE_NBS**: BLS productivity data. Cyclical fluctuations, но структурният trend е низходящ.
- **HY_OAS**: Risk premium на junk bonds. Spikes предхождат equity volatility и рецесионен стрес. < 300 bps = risk-on; > 800 bps = distress.
- **ICSA**: Високочестотен early-warning сигнал. Шумни weekly data — предпочитай IC4WSA за тренд.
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
  - `breadth_b`: 0.833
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
  - `breadth_b`: 0.667
  - `state_raw`: transition
  - `breadth_a_raw`: 0.4
  - `breadth_b_raw`: 0.667
- 🔔 **?**
  - `pair_id`: inflation_anchoring
  - `name_bg`: Realized CPI × Expectations
  - `question_bg`: Дали expectations следват realized inflation, или стоят anchored?
  - `state`: a_up_b_down
  - `interpretation`: Anchored — realized hot, expectations stable. Credibility holds.
  - `slot_a_label`: Realized inflation
  - `slot_b_label`: Inflation expectations
  - `breadth_a`: 0.833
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
  - `breadth_b`: 0.667
  - `state_raw`: a_down_b_up
  - `breadth_a_raw`: 0.0
  - `breadth_b_raw`: 0.667
- 🔔 **?**
  - `pair_id`: sentiment_vs_hard_data
  - `name_bg`: Consumer sentiment × Hard activity
  - `question_bg`: Дали sentiment потвърждава hard data, или има разминаване?
  - `state`: transition
  - `interpretation`: Monitoring — divergence typical в political transitions.
  - `slot_a_label`: Consumer sentiment
  - `slot_b_label`: Hard activity
  - `breadth_a`: 1.0
  - `breadth_b`: 0.6
  - `state_raw`: transition
  - `breadth_a_raw`: 1.0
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
> Сигналите са в преход — няма доминираща конфигурация. Следващите 2-3 релиза ще ориентират посоката. Най-отклонена леща: Инфлация и цени — breadth 60% (смесено), 2 аномалии, 1 нови екстремума. За наблюдение следващия релиз: LABOR_SHARE_NBS, ICSA (нови 5-годишни екстремуми).

### Supporting signals
- Най-силна аномалия: BOPGSTB z=-2.95
- 2 нови екстремуми в top-6 (lookback 5г.)
- Активни двойки: Inflation anchoring=a_up_b_down; Credit × Policy=a_down_b_up; model_vs_market=both_down



---

## 7. EU Macro State — пълен snapshot

**Дата:** 2026-12-19 00:00:00 · **Generated:** 2026-12-19 08:45:40.055676+00:00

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

**Дата:** 2026-12-21 00:00:00 · **Generated:** NaT

**Режим:** `deteriorating` (ВЛОШАВАЩ СЕ)  
**Primary driver:** `None`

### Lens scores
| Lens | Score | Direction | Breadth % | N anomalies | N new extremes |
|---|---:|---|---:|---:|---:|
| **growth** | 32.0 | contracting | -% | - | - |
| **inflation** | 47.0 | mixed | -% | - | - |
| **labor** | 56.3 | mixed | -% | - | - |
| **credit** | 43.5 | mixed | -% | - | - |
| **property** | 22.2 | contracting | -% | - | - |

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
  - `breadth_b`: 0.5

### Executive narrative
> Претеглен композитен macro score 40.2/100 → режим „ВЛОШАВАЩ СЕ“ (6/6 лещи). 6 лещи, 4 flagged аномалии, 3 cross-lens двойки.



---

## 9. VRM — пълен текущ snapshot

### VRM (жив мозък — data-core overlay)
| Field | Value |
|---|---|
| `date` | 2026-12-18 |
| `as_of` | 2026-12-18 |
| `regime` | REFLATION |
| `alignment_score` | 2.0 |
| `gms_score` | 0.0 |
| `gms_max` | 8 |
| `gms_tier` | LOW |
| `ks_status` | active |

_4W GAP панелът (spy_4w..iwm_4w), `signal` и KS variant/portfolio етикетите нямат жив източник — ръчната серия (vrm_week) е пенсионирана 07.2026._



---

## 10. Rotation events — US + EU, пълни списъци

### US (period: 2026-12-18 → 2026-12-23)

**stable_winner (1m):** +6 entered, -10 exited
  - **Entered:** BBY, CPAY, NDSN, PSX, TGT, TRV _(включително 3 за първи път в историята: BBY, CPAY, NDSN)_
  - **Exited:** APA, BEN, CASY, CNC, CSX, IRM, MU, VRT, WAB, WSM

**stable_winner (3m):** +5 entered, -2 exited
  - **Entered:** BBY, CPAY, HAS, INTC, STX _(включително 2 за първи път в историята: BBY, CPAY)_
  - **Exited:** EQIX, VTRS

**quality_dip (1m):** +12 entered, -6 exited
  - **Entered:** ABNB, APA, BEN, CASY, CNC, CSX, HAS, IRM, MU, VRT, WAB, WSM _(включително 3 за първи път в историята: ABNB, CSX, WAB)_
  - **Exited:** ALB, F, NDSN, PSX, TGT, TRV

**quality_dip (3m):** +3 entered, -4 exited
  - **Entered:** ABNB, EQIX, VTRS _(включително 1 за първи път в историята: ABNB)_
  - **Exited:** ALB, F, INTC, STX

**faded_bounce (1m):** +10 entered, -8 exited
  - **Entered:** ARES, BR, CBRE, EFX, KMB, MKC, MLM, NKE, NVR, TTD _(включително 1 за първи път в историята: CBRE)_
  - **Exited:** BLDR, BX, CCI, LDOS, MRSH, PEG, PSKY, STZ

**faded_bounce (3m):** +0 entered, -6 exited
  - **Exited:** ARES, CHTR, GEHC, KKR, MRSH, UBER

### EU (period: 2026-12-18 → 2026-12-23)

**stable_winner (1m):** +24 entered, -11 exited
  - **Entered:** AALB.AS, BIRG.IR, BMPS.MI, CFR.SW, DANSKE.CO, DLG.MI, DPLM.L, ENGI.PA, FRO.OL, GAW.L, HUBN.SW, IHG.L, ING.WA, JYSK.CO, MT.AS, PRY.MI, RBI.VI, RWE.DE, SGRO.L, SPM.MI, SPSN.SW, SSE.L, UHR.SW, ZEG.L _(включително 2 за първи път в историята: CFR.SW, DPLM.L)_
  - **Exited:** ABI.BR, ASML.AS, CCL.L, COFB.BR, ELE.MC, FORTUM.HE, GL9.IR, LPP.WA, NDX1.DE, SDR.L, STMMI.MI

**stable_winner (3m):** +3 entered, -10 exited
  - **Entered:** HUBN.SW, SPM.MI, ZEG.L
  - **Exited:** AALB.AS, ABI.BR, ASML.AS, BMPS.MI, DPLM.L, FORTUM.HE, INGA.AS, MAERSK-B.CO, PKO.WA, TIT.MI

**quality_dip (1m):** +11 entered, -25 exited
  - **Entered:** ABI.BR, ASML.AS, CCL.L, COFB.BR, ELE.MC, FORTUM.HE, GL9.IR, LPP.WA, NDX1.DE, SDR.L, STMMI.MI
  - **Exited:** AALB.AS, BIRG.IR, BMPS.MI, CFR.SW, DANSKE.CO, DLG.MI, DPLM.L, ENGI.PA, FRO.OL, GAW.L, HUBN.SW, IHG.L, ING.WA, JYSK.CO, MT.AS, PKN.WA, PRY.MI, RBI.VI, RWE.DE, SGRO.L, SPM.MI, SPSN.SW, SSE.L, UHR.SW, ZEG.L

**quality_dip (3m):** +10 entered, -4 exited
  - **Entered:** AALB.AS, ABI.BR, ASML.AS, BMPS.MI, DPLM.L, FORTUM.HE, INGA.AS, MAERSK-B.CO, PKO.WA, TIT.MI _(включително 4 за първи път в историята: AALB.AS, DPLM.L, MAERSK-B.CO, PKO.WA)_
  - **Exited:** HUBN.SW, PKN.WA, SPM.MI, ZEG.L

**faded_bounce (1m):** +16 entered, -17 exited
  - **Entered:** AAK.ST, AMBU-B.CO, BOL.PA, EVD.DE, GF.SW, HER.MI, ICG.L, INW.MI, LIGHT.AS, RNO.PA, SQN.SW, TOM.OL, VNA.DE, VTY.L, WIE.VI, WISE.L
  - **Exited:** BEIJ-B.ST, COLO-B.CO, DNP.WA, DSY.PA, EQT.ST, EXPN.L, HAG.DE, NEXI.MI, PRX.AS, R3NK.DE, SAP.DE, SCA-B.ST, STJ.L, TLX.DE, TW.L, UMG.AS, UTG.L

**faded_bounce (3m):** +6 entered, -2 exited
  - **Entered:** BZU.MI, CVC.AS, GRF.MC, HOLM-B.ST, RNO.PA, ZEAL.CO _(включително 3 за първи път в историята: GRF.MC, HOLM-B.ST, ZEAL.CO)_
  - **Exited:** BEIJ-B.ST, TLX.DE



---

## 11. COT positioning — текуща картина (cot_monitor)

### COT Monitor (38 markets) (snapshot: 2026-12-16 00:00:00)
_Percentile = пълна история, N седмици (`hist_weeks`) — несравним между пазари._
| Market | Asset class | Net position | Net % | Percentile (пълна история) | Ист. седмици | Weekly change |
|---|---|---:|---:|---:|---:|---:|
| **soymeal** | Commodities | 126188 | 97.0 | 97.0 | 1072 | 14927 |
| **cotton** | Commodities | 85814 | 95.3 | 95.3 | 1072 | 39011 |
| **rbob** | Commodities | 77069 | 85.7 | 85.7 | 1072 | 3253 |
| **russell** | US Equities | -8138 | 84.2 | 84.2 | 608 | 401 |
| **sp500** | US Equities | -176284 | 79.3 | 79.3 | 1072 | 56153 |
| **vix** | Volatility | -17902 | 69.5 | 69.5 | 1031 | 36575 |
| **soybeans** | Commodities | 112920 | 68.6 | 68.6 | 1072 | 1199 |
| **copper** | Commodities | 22703 | 68.4 | 68.4 | 1072 | -445 |
| **sugar** | Commodities | 121140 | 65.4 | 65.4 | 1072 | -27700 |
| **bitcoin** | Crypto | -2942 | 63.3 | 63.3 | 455 | -2001 |
| **dxy** | FX | 1386 | 60.9 | 60.9 | 1072 | 1951 |
| **nasdaq** | US Equities | 6566 | 59.5 | 59.5 | 1072 | 15503 |
| **aud** | FX | 20437 | 56.5 | 56.5 | 1072 | -15543 |
| **jpy** | FX | -27749 | 51.1 | 51.1 | 1072 | -20067 |
| **gold** | Commodities | 108566 | 45.4 | 45.4 | 1072 | 8042 |
| **gbpfx** | FX | 5188 | 41.9 | 41.9 | 1072 | -21720 |
| **coffee** | Commodities | 507 | 37.7 | 37.7 | 1072 | -3238 |
| **us30y** | Rates | -140211 | 37.2 | 37.2 | 1072 | -49756 |
| **soyoil** | Commodities | -4998 | 30.8 | 30.8 | 1072 | 2944 |
| **brent** | Commodities | 901 | 29.8 | 29.8 | 255 | -2544 |
| **cattle** | Commodities | 34941 | 27.8 | 27.8 | 1072 | -12149 |
| **heatingoil** | Commodities | 1838 | 27.1 | 27.1 | 1072 | -2512 |
| **eurfx** | FX | -79224 | 21.1 | 21.1 | 1072 | -23001 |
| **us2y** | Rates | -1257905 | 18.5 | 18.5 | 1072 | -113009 |
| **chf** | FX | -12750 | 17.8 | 17.8 | 1072 | 4052 |
| **wheat** | Commodities | -86163 | 12.8 | 12.8 | 1072 | -2229 |
| **cad** | FX | -57168 | 11.0 | 11.0 | 1072 | 14629 |
| **us5y** | Rates | -2318215 | 10.3 | 10.3 | 1072 | -199009 |
| **silver** | Commodities | -4468 | 8.5 | 8.5 | 1072 | -1705 |
| **cocoa** | Commodities | -19335 | 8.2 | 8.2 | 1072 | -1924 |
| **platinum** | Commodities | -9528 | 6.3 | 6.3 | 1072 | -6947 |
| **corn** | Commodities | -203136 | 5.8 | 5.8 | 1072 | -108244 |
| **wti** | Commodities | 38400 | 3.8 | 3.8 | 1072 | -19164 |
| **usultra10y** | Rates | -411164 | 3.0 | 3.0 | 562 | -66138 |
| **natgas** | Commodities | -238427 | 2.0 | 2.0 | 1072 | 1525 |
| **hogs** | Commodities | -44473 | 0.8 | 0.8 | 1072 | 7487 |
| **us10y** | Rates | -2539222 | 0.4 | 0.4 | 1072 | 27694 |
| **palladium** | Commodities | -17300 | 0.2 | 0.2 | 1072 | -786 |



---

## 12. Momentum leaders (SP500 + STOXX600)

### SP500 momentum top 20
| Rank | Symbol | Sector | Mom score | 1m | 3m | 6m | 12m | Sharpe | Drawdown |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **MRNA** | Healthcare | 94.5 | 18.9% | 29.4% | 322.0% | 507.7% | 1.48 | -34.2% |
| 2 | **SN** | Consumer Cyclical | 93.0 | 8.6% | 38.3% | 71.3% | 92.6% | 1.61 | -25.7% |
| 3 | **PANW** | Technology | 92.3 | 40.5% | 27.4% | 69.4% | 86.5% | 1.67 | -29.1% |
| 4 | **OKTA** | Technology | 88.3 | 12.0% | 11.8% | 93.8% | 126.8% | 1.24 | -33.1% |
| 5 | **CRL** | Healthcare | 86.6 | 4.3% | 19.8% | 65.8% | 66.6% | 1.05 | -33.9% |
| 6 | **BIIB** | Healthcare | 85.8 | 17.1% | 32.8% | 48.9% | 46.9% | 1.31 | -14.3% |
| 7 | **CBOE** | Financial Services | 85.4 | 5.5% | 39.8% | 53.1% | 41.9% | 0.96 | -36.7% |
| 8 | **MSI** | Technology | 84.0 | 6.8% | 24.4% | 42.9% | 43.3% | 1.50 | -20.8% |
| 9 | **LH** | Healthcare | 83.8 | 2.1% | 23.1% | 43.1% | 47.1% | 1.51 | -13.4% |
| 10 | **P** | Technology | 83.5 | 37.8% | 14.2% | 94.2% | 50.0% | 0.94 | -41.4% |
| 11 | **ROIV** | Healthcare | 83.0 | 9.1% | 19.7% | 27.1% | 74.7% | 1.30 | -20.2% |
| 12 | **PSX** | Energy | 82.0 | 6.1% | -1.1% | 48.1% | 88.7% | 1.97 | -22.2% |
| 13 | **FTNT** | Technology | 81.5 | 52.1% | 11.6% | 33.0% | 60.4% | 1.59 | -39.0% |
| 14 | **VLO** | Energy | 81.3 | 11.9% | -3.7% | 45.1% | 104.4% | 1.97 | -29.5% |
| 15 | **BDX** | Healthcare | 81.1 | -1.7% | 18.1% | 40.7% | 42.0% | 1.10 | -23.1% |
| 16 | **REGN** | Healthcare | 81.0 | 10.7% | 31.2% | 68.6% | 21.5% | 0.77 | -25.9% |
| 17 | **LNG** | Energy | 80.9 | 4.8% | 12.3% | 32.2% | 57.5% | 1.41 | -24.1% |
| 18 | **DGX** | Healthcare | 80.8 | 2.8% | 14.8% | 32.2% | 51.7% | 1.69 | -11.6% |
| 19 | **MPC** | Energy | 80.7 | 2.0% | -6.5% | 44.6% | 120.2% | 2.01 | -30.7% |
| 20 | **CRWD** | Technology | 80.6 | 23.0% | -1.0% | 51.5% | 73.0% | 1.17 | -33.2% |

### STOXX600 momentum top 20
| Rank | Symbol | Sector | Mom score | 1m | 3m | 6m | 12m | Sharpe | Drawdown |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **ALE.WA** | Consumer Cyclical | 96.0 | 7.6% | 49.8% | 95.9% | 121.7% | 2.77 | -21.6% |
| 2 | **GMAB.CO** | Healthcare | 93.1 | 3.5% | 62.8% | 114.9% | 79.7% | 1.28 | -32.3% |
| 3 | **BME.L** | Consumer Cyclical | 93.1 | -3.3% | 39.3% | 65.6% | 118.2% | 1.63 | -19.8% |
| 4 | **BFT.WA** | Industrials | 91.1 | 6.6% | 36.1% | 44.7% | 91.9% | 2.37 | -17.4% |
| 5 | **TECN.SW** | Healthcare | 89.6 | 8.6% | 20.1% | 65.6% | 97.8% | 1.82 | -28.4% |
| 6 | **DEMANT.CO** | Healthcare | 89.3 | 17.8% | 34.9% | 55.9% | 63.9% | 1.81 | -24.8% |
| 7 | **PGE.WA** | Utilities | 89.3 | 10.3% | 25.2% | 74.8% | 75.0% | 1.49 | -19.2% |
| 8 | **ORNBV.HE** | Healthcare | 88.0 | 2.6% | 27.4% | 48.6% | 70.1% | 1.71 | -12.2% |
| 9 | **SOON.SW** | Healthcare | 86.6 | 6.2% | 30.9% | 64.4% | 46.6% | 1.58 | -24.4% |
| 10 | **BPT.L** | Financial Services | 85.8 | 2.1% | 38.2% | 78.2% | 42.5% | 0.83 | -24.6% |
| 11 | **LPP.WA** | Consumer Cyclical | 85.3 | 12.6% | 33.1% | 78.2% | 39.1% | 1.16 | -24.2% |
| 12 | **SPM.MI** | Energy | 84.8 | 23.5% | 22.5% | 25.7% | 84.9% | 2.18 | -18.4% |
| 13 | **DSFIR.AS** | Basic Materials | 84.6 | 11.1% | 19.6% | 44.0% | 59.2% | 1.74 | -22.5% |
| 14 | **VPK.AS** | Energy | 84.5 | 13.6% | 28.1% | 35.2% | 50.1% | 2.30 | -12.3% |
| 15 | **SECT-B.ST** | Healthcare | 84.3 | 28.2% | 50.6% | 54.9% | 30.3% | 1.39 | -39.5% |
| 16 | **SUBC.OL** | Energy | 83.6 | 22.3% | 24.2% | 22.6% | 75.5% | 2.12 | -13.8% |
| 17 | **LOTB.BR** | Consumer Defensive | 83.2 | 5.8% | 16.5% | 26.0% | 78.1% | 2.57 | -11.1% |
| 18 | **FRO.OL** | Energy | 82.7 | 7.7% | 7.0% | 37.9% | 101.7% | 1.67 | -26.5% |
| 19 | **BRAV.ST** | Industrials | 81.8 | 12.8% | 11.4% | 31.6% | 71.7% | 2.01 | -10.8% |
| 20 | **KRZ.IR** | Consumer Defensive | 81.1 | 7.6% | 29.1% | 36.2% | 35.5% | 1.45 | -19.4% |



---

## 13. Stock Selection — top 15 + bottom 5 (composite score)

### Top 15 (composite score)
| Rank | Ticker | Sector | Composite | Trend | Quality | Value | Risk | 52w ret | P/E | ROE |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | **SNDK** | Information Technology | 2.128 | 1.918 | 1.657 | 1.870 | -0.111 | - | 5.6 | +141.2% |
| 2 | **CF** | Materials | 1.750 | 1.754 | 1.274 | 1.483 | 0.476 | - | 7.9 | +30.9% |
| 3 | **MU** | Information Technology | 1.609 | 1.695 | 1.396 | 1.056 | -0.352 | - | 6.9 | +104.5% |
| 4 | **EIX** | Utilities | 1.593 | 0.064 | 0.890 | 2.940 | -0.796 | - | 6.9 | +18.8% |
| 5 | **MO** | Consumer Staples | 1.467 | 1.185 | 1.829 | 0.685 | -0.078 | - | 16.0 | - |
| 6 | **HST** | Real Estate | 1.315 | 1.776 | 0.346 | 1.373 | -0.418 | - | 17.8 | +14.2% |
| 7 | **MAS** | Industrials | 1.278 | 1.417 | 0.584 | 1.336 | -0.286 | - | 16.9 | - |
| 8 | **APA** | Energy | 1.249 | 1.224 | 1.174 | 0.806 | 0.125 | - | 6.6 | +33.3% |
| 9 | **HAS** | Consumer Discretionary | 1.152 | 1.996 | 0.939 | 0.158 | -0.014 | - | 16.2 | +139.8% |
| 10 | **MPC** | Energy | 1.121 | 1.548 | 0.334 | 1.102 | -0.994 | - | 7.3 | +60.5% |
| 11 | **SPG** | Real Estate | 1.098 | 0.918 | 1.371 | 0.486 | -1.334 | - | 16.1 | +125.2% |
| 12 | **TRV** | Financials | 1.078 | 1.761 | 0.322 | 0.829 | 0.733 | - | 10.2 | +27.5% |
| 13 | **VLO** | Energy | 1.068 | 1.412 | 0.333 | 1.090 | -0.444 | - | 8.3 | +46.9% |
| 14 | **DVA** | Health Care | 1.059 | 0.779 | 0.191 | 1.757 | -1.392 | - | 12.5 | +96.8% |
| 15 | **CPAY** | Financials | 1.010 | 1.895 | 0.994 | -0.164 | -0.698 | - | 25.6 | +32.2% |

### Bottom 5 (worst composite score)
| Rank | Ticker | Sector | Composite | Trend | Quality | Value | Risk |
|---:|---|---|---:|---:|---:|---:|---:|
| 503 | **AXON** | Industrials | -2.493 | -2.251 | -1.385 | -2.747 | -1.326 |
| 502 | **BA** | Industrials | -1.979 | -1.454 | -2.444 | -1.039 | -1.079 |
| 501 | **TSLA** | Consumer Discretionary | -1.907 | -0.792 | -1.302 | -2.632 | -0.534 |
| 500 | **ARES** | Financials | -1.611 | -1.259 | -1.381 | -1.421 | -1.030 |
| 499 | **COIN** | Financials | -1.472 | -2.752 | -1.200 | 0.000 | -1.688 |



---

## Mета — навигация и употреба

**Този файл е comprehensive raw data dump за downstream AI агенти (parallel-thinking, deep research, custom workflows).** Не е narrative, не е bullet sheet. Структуриран за machine + human парсване.

### Свързани сателитни артефакти

- **Structured briefing:** `briefings/2026-W52.md` — TLDR + 8 sections, ~10KB
- **Narrative briefing:** `briefings/narrative_2026-W52.md` — БГ prose за weekly-story-teller, ~5KB
- **Backtest reports:** `briefings/backtests/backtest_*.md` — пълни forward returns per canonical query
- **Interactive dashboard:** https://tsvetoslavtsachev.github.io/macro-satellite/
- **Raw archives:** `storage/raw/YYYY-MM-DD/` — оригиналните JSON-и от dashboards

### Регенериране

```
cd C:\Projects\macro\macro-satellite
python -m macro_satellite export-week                      # current week
python -m macro_satellite export-week --week 2026-12-21  # anchor date
```

Регенерира се автоматично при weekly-briefing.yml workflow всеки петък 09:00 София.
