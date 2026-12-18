# Сателит — пълен data export за 2026-W51

_Период: 2026-12-14 → 2026-12-20_  
_Генериран: 2026-12-18 12:06 UTC_  
_Тип: comprehensive raw data dump (за downstream analysis с parallel-thinking, deep research, custom workflows)_  
_Различава се от: `2026-W51.md` (structured briefing) и `narrative_2026-W51.md` (prose narrative)._

_Източник: macro-satellite, 12 dashboards, ~100k Parquet rows._


---

## 1. ETF anomalies — пълен universe (всички с |z| >= 1.0σ)

_Седмично изменение vs trailing 13-week distribution на същия symbol. z-score = брой стандартни отклонения от mean._

**10 ETF в universe-а от 37 с |z| >= 1.0σ:**

| Symbol | Week chg | Z-score | Price A | Price B | Date A | Date B | Trailing mean | Trailing std | N base |
|---|---:|---:|---:|---:|---|---|---:|---:|---:|
| **USO** | +6.15% | +1.50σ | 128.14 | 136.02 | 2026-12-11 | 2026-12-17 | -1.32% | +4.99% | 13 |
| **XLK** | +6.58% | +1.49σ | 155.27 | 165.48 | 2026-12-11 | 2026-12-17 | -1.30% | +5.27% | 13 |
| **URA** | +5.03% | +1.46σ | 28.65 | 30.09 | 2026-12-11 | 2026-12-17 | -3.01% | +5.52% | 13 |
| **XLP** | -2.56% | -1.45σ | 90.33 | 88.02 | 2026-12-11 | 2026-12-17 | +0.64% | +2.20% | 13 |
| **DFEN** | -14.49% | -1.42σ | 54.24 | 46.38 | 2026-12-11 | 2026-12-16 | +0.30% | +10.44% | 13 |
| **QQQ** | +4.49% | +1.22σ | 638.69 | 667.39 | 2026-12-11 | 2026-12-17 | -0.77% | +4.32% | 13 |
| **XLB** | -3.98% | -1.12σ | 50.48 | 48.47 | 2026-12-11 | 2026-12-17 | -0.01% | +3.54% | 13 |
| **DBC** | +1.64% | +1.11σ | 28.72 | 29.19 | 2026-12-11 | 2026-12-17 | -1.07% | +2.43% | 13 |
| **TLT** | -1.81% | -1.07σ | 82.07 | 80.58 | 2026-12-11 | 2026-12-17 | +0.13% | +1.81% | 13 |
| **SOXX** | +12.95% | +1.03σ | 131.72 | 148.78 | 2026-12-11 | 2026-12-17 | -6.90% | +19.19% | 13 |


---

## 2. Cross-asset divergence patterns — пълно evaluation

_2 активни canonical patterns от `config/divergence_rules.yaml` (пенсионираните с `enabled: false` не се оценяват — П3а), evaluated за края на седмицата._

### Стагфлационна дивергенция (модел vs наратив) (`stagflation_hint`) — не активен
_S&P 500 нормално нагоре, но реалните потоци казват: енергия+ , отбрана-, инфлационни хеджове-, долар+. Класически 7-15 май 2026 pattern._  
**Window:** 8d ending 2026-12-20 · **Conditions matched:** 3/5

| Symbol | Target | Actual | Match | Price A | Price B | Date A | Date B |
|---|---|---:|:---:|---:|---:|---|---|
| USO | up ≥ 3.0% | +6.15% | ✅ | 128.14 | 136.02 | 2026-12-11 | 2026-12-17 |
| DFEN | down ≥ 3.0% | -14.49% | ✅ | 54.24 | 46.38 | 2026-12-11 | 2026-12-16 |
| GLD | down ≥ 1.0% | +0.11% | ❌ | 338.82 | 339.19 | 2026-12-11 | 2026-12-17 |
| URA | down ≥ 3.0% | +5.03% | ❌ | 28.65 | 30.09 | 2026-12-11 | 2026-12-17 |
| UUP | up ≥ 0.5% | +0.61% | ✅ | 30.16 | 30.34 | 2026-12-11 | 2026-12-17 |

### Risk-on ротация (small caps лидиращи) (`risk_on_rotation`) — не активен
_IWM (small caps) > SPY, XLF + XLY нагоре, dollar надолу, gold надолу. Reflationar narrative._  
**Window:** 7d ending 2026-12-20 · **Conditions matched:** 0/4

| Symbol | Target | Actual | Match | Price A | Price B | Date A | Date B |
|---|---|---:|:---:|---:|---:|---|---|
| IWM | up ≥ 1.5% | -0.14% | ❌ | 265.28 | 264.92 | 2026-12-11 | 2026-12-17 |
| XLF | up ≥ 1.0% | -1.11% | ❌ | 54.86 | 54.25 | 2026-12-11 | 2026-12-17 |
| XLY | up ≥ 1.0% | -0.92% | ❌ | 116.43 | 115.36 | 2026-12-11 | 2026-12-17 |
| GLD | down ≥ 0.5% | +0.11% | ❌ | 338.82 | 339.19 | 2026-12-11 | 2026-12-17 |



---

## 3. Исторически паралели — top 10 най-similar weeks

_Cosine similarity vs 10-ETF macro signature vector (SPY, IWM, TLT, GLD, USO, UUP, HYG, XLE, XLK, XLF). Forward returns 1m/3m/6m за SPY, USO, GLD, TLT, XLE, IWM._

### Паралел #1: 2024-W06 (week ending 2024-02-11)
**Cosine similarity:** 0.8520 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +3.11% | +3.92% | +6.34% |
| **USO** | +2.34% | +5.06% | +6.35% |
| **GLD** | +6.50% | +16.58% | +19.70% |
| **TLT** | +1.10% | -3.97% | +2.57% |
| **XLE** | +6.76% | +12.63% | +7.32% |
| **IWM** | +2.79% | +2.49% | +3.57% |

### Паралел #2: 2023-W12 (week ending 2023-03-26)
**Cosine similarity:** 0.8240 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +2.61% | +9.47% | +8.76% |
| **USO** | +10.93% | +2.40% | +32.27% |
| **GLD** | +1.14% | -2.97% | -2.74% |
| **TLT** | +0.10% | -3.29% | -14.43% |
| **XLE** | +8.69% | -0.68% | +14.66% |
| **IWM** | +0.74% | +5.11% | +2.84% |

### Паралел #3: 2021-W49 (week ending 2021-12-12)
**Cosine similarity:** 0.8181 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -0.21% | -10.76% | -17.19% |
| **USO** | +11.78% | +46.84% | +73.23% |
| **GLD** | +2.23% | +11.11% | +4.78% |
| **TLT** | -3.56% | -9.37% | -23.57% |
| **XLE** | +10.46% | +34.26% | +54.98% |
| **IWM** | -1.05% | -10.54% | -18.79% |

### Паралел #4: 2023-W21 (week ending 2023-05-28)
**Cosine similarity:** 0.8137 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +3.85% | +4.75% | +8.40% |
| **USO** | -5.40% | +11.81% | +9.29% |
| **GLD** | -1.79% | -1.82% | +2.54% |
| **TLT** | +2.06% | -5.81% | -11.17% |
| **XLE** | +0.20% | +11.20% | +7.82% |
| **IWM** | +4.09% | +4.46% | +1.81% |

### Паралел #5: 2023-W24 (week ending 2023-06-18)
**Cosine similarity:** 0.7942 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +3.35% | +0.89% | +6.80% |
| **USO** | +5.61% | +26.32% | +4.35% |
| **GLD** | +1.11% | -1.81% | +2.96% |
| **TLT** | -0.78% | -9.40% | -3.36% |
| **XLE** | +1.55% | +13.79% | +4.25% |
| **IWM** | +5.39% | -1.25% | +5.97% |

### Паралел #6: 2021-W51 (week ending 2021-12-26)
**Cosine similarity:** 0.7836 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | -7.68% | -3.81% | -17.11% |
| **USO** | +14.76% | +51.97% | +52.96% |
| **GLD** | +2.14% | +7.94% | +0.66% |
| **TLT** | -4.24% | -13.37% | -24.21% |
| **XLE** | +18.96% | +43.44% | +30.40% |
| **IWM** | -10.45% | -7.17% | -21.14% |

### Паралел #7: 2025-W23 (week ending 2025-06-08)
**Cosine similarity:** 0.7799 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +3.54% | +8.03% | +14.45% |
| **USO** | +7.82% | +1.75% | +0.76% |
| **GLD** | -0.33% | +8.48% | +26.63% |
| **TLT** | +0.80% | +3.76% | +3.30% |
| **XLE** | +6.11% | +4.74% | +10.11% |
| **IWM** | +4.41% | +12.21% | +18.34% |

### Паралел #8: 2026-W17 (week ending 2026-04-26)
**Cosine similarity:** 0.7795 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +5.13% | +3.50% | +6.45% |
| **USO** | +3.47% | +3.24% | +28.04% |
| **GLD** | -4.44% | -14.16% | -15.38% |
| **TLT** | -1.86% | -3.99% | -6.19% |
| **XLE** | +1.72% | +4.84% | +21.91% |
| **IWM** | +5.01% | +5.25% | -0.33% |

### Паралел #9: 2026-W28 (week ending 2026-07-12)
**Cosine similarity:** 0.7785 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +2.07% | +3.13% | -4.74% |
| **USO** | +17.40% | +36.34% | +25.13% |
| **GLD** | +6.35% | +2.01% | -10.03% |
| **TLT** | -2.70% | -7.68% | -4.61% |
| **XLE** | +10.62% | +18.16% | +6.55% |
| **IWM** | +1.69% | -5.76% | -10.50% |

### Паралел #10: 2024-W24 (week ending 2024-06-16)
**Cosine similarity:** 0.7598 · **Common symbols:** 10/10

| Symbol | +1m | +3m | +6m |
|---|---:|---:|---:|
| **SPY** | +4.07% | +3.54% | +11.32% |
| **USO** | +3.92% | -8.20% | -2.46% |
| **GLD** | +5.82% | +10.64% | +13.24% |
| **TLT** | -0.53% | +6.06% | -4.77% |
| **XLE** | +4.84% | -2.78% | +1.34% |
| **IWM** | +13.02% | +9.11% | +17.28% |



---

## 4. Backtest на canonical queries

_8 предефинирани hypothesis-а. За всеки: брой episodes в 5y history + forward returns статистика (mean/median/win_rate)._

### `stagflation_signature` — Стагфлационна signature (USO силен, DFEN слаб, GLD слаб)
_Седмици когато USO е +5%+ за 4w, DFEN -3%- за 4w, GLD -1%- за 4w. Reproducира 7-15 май 2026 incident._  
**Episodes:** 16 · **Total matching days:** 96 · **History:** 2021-05-17 → 2026-12-17

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 16 | +2.0% | +2.2% | -3.1% | +7.4% | 69% |
| **SPY** | 3m | 16 | +1.8% | +2.5% | -7.3% | +12.0% | 69% |
| **SPY** | 6m | 16 | +5.6% | +8.6% | -6.8% | +21.8% | 62% |
| **USO** | 1m | 16 | -0.6% | -1.2% | -14.3% | +12.7% | 44% |
| **USO** | 3m | 16 | -1.7% | -5.1% | -18.9% | +30.5% | 44% |
| **USO** | 6m | 16 | +11.1% | +2.1% | -15.9% | +109.4% | 56% |
| **GLD** | 1m | 16 | +2.1% | +0.8% | -7.0% | +9.0% | 69% |
| **GLD** | 3m | 16 | +3.3% | +3.4% | -12.7% | +24.5% | 62% |
| **GLD** | 6m | 16 | +3.0% | +3.4% | -14.4% | +25.3% | 56% |
| **TLT** | 1m | 16 | -1.5% | -1.1% | -6.7% | +3.6% | 31% |
| **TLT** | 3m | 16 | -0.6% | +0.2% | -16.5% | +11.1% | 56% |
| **TLT** | 6m | 16 | -4.0% | -3.5% | -18.0% | +7.5% | 31% |

**Episodes (последни 5 от 16):**
- `2026-03-18 → 2026-04-10` (17d)
- `2026-04-29 → 2026-05-19` (10d)
- `2026-07-17 → 2026-08-03` (5d)
- `2026-09-10 → 2026-10-01` (14d)
- `2026-10-16 → 2026-10-27` (8d)

### `spy_near_high_with_oil_high` — SPY близо до ATH + петролни цени високи
_SPY в рамките на 3% от 52w high, USO в горните 20% от 52w range._  
**Episodes:** 2 · **Total matching days:** 122 · **History:** 2021-05-17 → 2026-12-17

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 2 | +6.3% | +6.3% | +3.5% | +9.1% | 100% |
| **SPY** | 3m | 2 | +6.9% | +6.9% | +3.5% | +10.3% | 100% |
| **SPY** | 6m | 2 | +5.3% | +5.3% | -4.3% | +15.0% | 50% |
| **USO** | 1m | 2 | +5.6% | +5.6% | +4.0% | +7.2% | 100% |
| **USO** | 3m | 2 | +8.7% | +8.7% | -9.9% | +27.4% | 50% |
| **USO** | 6m | 2 | +14.4% | +14.4% | +13.2% | +15.5% | 100% |
| **GLD** | 1m | 2 | +3.5% | +3.5% | -0.2% | +7.2% | 50% |
| **GLD** | 3m | 2 | -5.6% | -5.6% | -13.8% | +2.6% | 50% |
| **GLD** | 6m | 2 | -11.2% | -11.2% | -13.5% | -8.9% | 0% |
| **TLT** | 1m | 2 | -1.4% | -1.4% | -1.8% | -1.0% | 0% |
| **TLT** | 3m | 2 | -4.9% | -4.9% | -6.8% | -2.9% | 0% |
| **TLT** | 6m | 2 | -7.7% | -7.7% | -11.2% | -4.2% | 0% |

**Episodes (последни 5 от 2):**
- `2026-04-08 → 2026-06-15` (47d)
- `2026-07-14 → 2026-11-12` (75d)

### `tlt_yields_high` — Дългосрочни yields високи (TLT депресиран)
_TLT < 90 (proxy за 10Y > ~4.5%)._  
**Episodes:** 8 · **Total matching days:** 508 · **History:** 2021-05-17 → 2026-12-17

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
- `2025-11-03 → 2026-12-17` (276d)

### `late_cycle_warning` — Late-cycle warning: SPY ATH + GLD rising + HYG weak
_SPY близо до ATH (-3% или по-добре), GLD +5%+ за 13w, HYG -2%- за 13w._  
**Episodes:** 1 · **Total matching days:** 1 · **History:** 2021-05-17 → 2026-12-17

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 1 | -1.5% | -1.5% | -1.5% | -1.5% | 0% |
| **SPY** | 3m | 1 | -6.8% | -6.8% | -6.8% | -6.8% | 0% |
| **SPY** | 6m | 1 | -6.8% | -6.8% | -6.8% | -6.8% | 0% |
| **USO** | 1m | 1 | +14.3% | +14.3% | +14.3% | +14.3% | 100% |
| **USO** | 3m | 1 | -8.3% | -8.3% | -8.3% | -8.3% | 0% |
| **USO** | 6m | 1 | -8.3% | -8.3% | -8.3% | -8.3% | 0% |
| **GLD** | 1m | 1 | -6.8% | -6.8% | -6.8% | -6.8% | 0% |
| **GLD** | 3m | 1 | -13.8% | -13.8% | -13.8% | -13.8% | 0% |
| **GLD** | 6m | 1 | -13.8% | -13.8% | -13.8% | -13.8% | 0% |
| **TLT** | 1m | 1 | +2.5% | +2.5% | +2.5% | +2.5% | 100% |
| **TLT** | 3m | 1 | +1.6% | +1.6% | +1.6% | +1.6% | 100% |
| **TLT** | 6m | 1 | +1.6% | +1.6% | +1.6% | +1.6% | 100% |

**Episodes (последни 5 от 1):**
- `2026-09-25 → 2026-09-25` (1d)

### `oil_supply_shock` — Oil supply shock (USO 4w > +15%)
_Рядко event — USO +15% за 4 седмици._  
**Episodes:** 10 · **Total matching days:** 101 · **History:** 2021-05-17 → 2026-12-17

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 10 | -0.1% | +0.6% | -7.2% | +7.8% | 60% |
| **SPY** | 3m | 10 | +1.6% | +0.2% | -8.3% | +11.6% | 50% |
| **SPY** | 6m | 10 | -0.1% | +0.2% | -20.8% | +14.2% | 50% |
| **USO** | 1m | 10 | +4.1% | +0.5% | -15.0% | +52.9% | 50% |
| **USO** | 3m | 10 | +9.9% | +6.4% | -20.7% | +52.2% | 60% |
| **USO** | 6m | 10 | +9.6% | +1.6% | -27.6% | +56.3% | 50% |
| **GLD** | 1m | 10 | -1.2% | -1.9% | -8.3% | +11.7% | 20% |
| **GLD** | 3m | 10 | -2.8% | -1.4% | -16.7% | +6.4% | 40% |
| **GLD** | 6m | 10 | -2.9% | -5.9% | -15.2% | +25.0% | 30% |
| **TLT** | 1m | 10 | -2.4% | -2.7% | -6.0% | +2.5% | 10% |
| **TLT** | 3m | 10 | -6.2% | -4.9% | -17.6% | +4.2% | 20% |
| **TLT** | 6m | 10 | -9.5% | -8.1% | -22.3% | +1.2% | 10% |

**Episodes (последни 5 от 10):**
- `2023-07-26 → 2023-08-01` (3d)
- `2025-06-13 → 2025-06-20` (5d)
- `2026-03-03 → 2026-05-19` (36d)
- `2026-07-22 → 2026-08-03` (8d)
- `2026-09-01 → 2026-09-28` (15d)

### `gold_flight` — Flight to gold (GLD 4w > +5%)
_Сериозен gold rally — често risk-off или real-rates compression сигнал._  
**Episodes:** 17 · **Total matching days:** 294 · **History:** 2021-05-17 → 2026-12-17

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
| **GLD** | 6m | 17 | +9.5% | +9.8% | -14.9% | +43.8% | 71% |
| **TLT** | 1m | 17 | +0.3% | -0.0% | -6.3% | +8.2% | 47% |
| **TLT** | 3m | 17 | -1.5% | -1.1% | -15.3% | +11.9% | 35% |
| **TLT** | 6m | 17 | -4.7% | -2.6% | -21.3% | +7.0% | 35% |

**Episodes (последни 5 от 17):**
- `2025-06-12 → 2025-06-16` (3d)
- `2025-09-03 → 2025-10-24` (38d)
- `2025-11-26 → 2026-03-06` (49d)
- `2026-04-20 → 2026-04-24` (4d)
- `2026-08-07 → 2026-09-03` (19d)

### `dollar_squeeze` — Dollar squeeze (UUP 4w > +2%)
_Доларова сила — често крос-asset stress signal._  
**Episodes:** 21 · **Total matching days:** 325 · **History:** 2021-05-17 → 2026-12-17

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|
| **SPY** | 1m | 21 | +0.0% | -0.0% | -8.7% | +7.0% | 48% |
| **SPY** | 3m | 21 | +1.4% | +2.7% | -13.7% | +9.1% | 62% |
| **SPY** | 6m | 21 | +2.2% | +1.3% | -16.4% | +16.9% | 62% |
| **USO** | 1m | 21 | -0.7% | -5.6% | -21.8% | +55.8% | 43% |
| **USO** | 3m | 21 | +2.8% | -1.3% | -12.7% | +64.3% | 43% |
| **USO** | 6m | 21 | +7.1% | -5.2% | -16.0% | +75.1% | 48% |
| **GLD** | 1m | 21 | -1.0% | -0.2% | -12.4% | +7.6% | 43% |
| **GLD** | 3m | 21 | +0.8% | +1.3% | -14.9% | +19.0% | 62% |
| **GLD** | 6m | 21 | +5.7% | +2.7% | -15.8% | +55.5% | 62% |
| **TLT** | 1m | 21 | -0.1% | -0.1% | -5.6% | +5.2% | 48% |
| **TLT** | 3m | 21 | -3.3% | -3.4% | -17.3% | +8.7% | 33% |
| **TLT** | 6m | 21 | -6.3% | -5.3% | -21.4% | +4.6% | 24% |

**Episodes (последни 5 от 21):**
- `2025-10-09 → 2025-11-03` (8d)
- `2026-02-25 → 2026-03-30` (13d)
- `2026-06-05 → 2026-07-01` (13d)
- `2026-09-21 → 2026-10-15` (16d)
- `2026-11-13 → 2026-12-17` (21d)

### `energy_outperformance` — Енергията води (XLE/SPY ratio в нагоре trend)
_XLE/SPY ratio в горните 15% от 52w range — енергията outperform-ва._  
**Episodes:** 0 · **Total matching days:** 0 · **History:** 2021-05-17 → 2026-12-17

| Symbol | Horizon | n | Mean | Median | Min | Max | Win rate |
|---|---|---:|---:|---:|---:|---:|---:|



---

## 5. Persistent макро аномалии (US + EU + CN)

_Серии, появили се в top_anomalies на macro_state в няколко поредни snapshots. Сегашната history е малка (~2 weeks); pers signal става информативен с time._

### US (9 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **US_PMI_COMPOSITE** | S&P Global US Composite PMI | growth | diffusion_indices | 8 | 2.60 | 2.60 | 2026-11-14 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **PPIFIS** | PPI — Final Demand (производствени цени) | inflation | headline_measures | 8 | 2.54 | 2.54 | 2026-11-14 00:00:00 | 2026-12-12 00:00:00 | - |
| **LABOR_SHARE_NBS** | Labor share — нефермерски бизнес | labor | labor_share | 8 | 2.12 | 2.25 | 2026-11-14 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **US_PMI_SVCS** | S&P Global US Services PMI | growth | diffusion_indices | 8 | 2.09 | 2.09 | 2026-11-14 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **US_PMI_MFG** | S&P Global US Manufacturing PMI | growth | diffusion_indices | 8 | 2.07 | 2.07 | 2026-11-14 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **BOPGSTB** | Търговско салдо, стоки и услуги (млрд. $) | external | external_trade | 4 | 2.60 | 2.95 | 2026-11-28 00:00:00 | 2026-12-12 00:00:00 | - |
| **HY_OAS** | High Yield спред (HY OAS) | liquidity | credit_spreads | 4 | 2.30 | 2.41 | 2026-11-23 00:00:00 | 2026-12-12 00:00:00 | - |
| **MICH_INFL_1Y** | Инфлационни очаквания (Michigan, 1 година) | inflation | expectations | 1 | 2.16 | 2.16 | 2026-11-14 00:00:00 | 2026-11-14 00:00:00 | - |
| **ICSA** | Нови молби за помощи (седмично) | labor | claims | 1 | 2.15 | 2.15 | 2026-12-05 00:00:00 | 2026-12-05 00:00:00 | ✓ |

### EU (10 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **EA_OAT_BUND_SPREAD** | OAT-Bund spread (FR-DE 10Y, pp) | credit | sovereign_spreads | 7 | 5.18 | 5.22 | 2026-11-14 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **EA_BUND_2Y** | Bund 2Y benchmark yield | credit | sovereign_yields | 7 | 5.12 | 5.21 | 2026-11-14 00:00:00 | 2026-12-12 00:00:00 | - |
| **FR_10Y** | France 10Y government bond yield | credit | sovereign_yields | 7 | 2.68 | 2.70 | 2026-11-14 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **EA_TRADE_BALANCE** | Търговски баланс (стоки, извън-ЕА, M€, SCA) | external | external_balance | 7 | 2.32 | 2.32 | 2026-11-14 00:00:00 | 2026-12-12 00:00:00 | - |
| **EA_SELLING_PRICE_EXP** | Очаквания за продажни цени (промишленост, 3m напред) | inflation | sentiment | 7 | 2.22 | 2.28 | 2026-11-14 00:00:00 | 2026-12-12 00:00:00 | - |
| **EA_EMPLOYMENT_PERSONS** | Заетост — брой наети (нац. сметки, EA-20, хил. лица) | labor | employment | 7 | 2.13 | 2.14 | 2026-11-14 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **DE_10Y** | Germany 10Y Bund yield (Maastricht measure) | credit | sovereign_yields | 6 | 2.06 | 2.06 | 2026-11-14 00:00:00 | 2026-12-05 00:00:00 | - |
| **EA_HICP_ENERGY** | HICP енергия, YoY | inflation | headline_measures | 5 | 2.18 | 2.19 | 2026-11-14 00:00:00 | 2026-11-28 00:00:00 | - |
| **EA_GOV_INTEREST** | Лихвени плащания на държавата (% от БВП) | fiscal | fiscal | 3 | 2.02 | 2.02 | 2026-11-28 00:00:00 | 2026-12-12 00:00:00 | ✓ |
| **EA_IMPORT_PRICE_ENERGY** | Импортни цени — енергия (индекс 2021=100) | external | input_costs | 2 | 2.00 | 2.00 | 2026-12-05 00:00:00 | 2026-12-12 00:00:00 | - |

### CN (5 серии)

| Series ID | Name BG | Lens | Peer group | Occurrences | Mean \|z\| | Max \|z\| | First date | Last date | NEW-EXTREME |
|---|---|---|---|---:|---:|---:|---|---|:---:|
| **CN_YOUTH_UNEMPLOYMENT** | Младежка безработица (16-24 г., %) | labor | unemployment | 11 | 2.23 | 2.23 | 2026-11-16 00:00:00 | 2026-12-14 00:00:00 | ✓ |
| **CN_LPR_1Y** | 1-годишен Loan Prime Rate (PBoC) | credit | rates | 9 | 2.53 | 2.53 | 2026-11-16 00:00:00 | 2026-12-14 00:00:00 | ✓ |
| **CN_GDP_DEFLATOR_Q** | БВП дефлатор (тримесечен, YoY %) | inflation | deflator_quarterly | 7 | 2.15 | 2.15 | 2026-11-26 00:00:00 | 2026-12-14 00:00:00 | - |
| **CN_RE_INVEST_YOY** | Инвестиции в имоти — натрупани от началото на годината (YoY %) | property | investment | 7 | 2.07 | 2.07 | 2026-11-26 00:00:00 | 2026-12-14 00:00:00 | ✓ |
| **CN_CGB_10Y** | 10Y China Government Bond yield | credit | rates | 5 | 2.12 | 2.19 | 2026-11-16 00:00:00 | 2026-12-14 00:00:00 | ✓ |



---

## 6. US Macro State — пълен snapshot

**Дата:** 2026-12-12 00:00:00 · **Generated:** 2026-12-12 16:53:56.540575+00:00

**Режим:** `transition` (Преходно / смесено)  
**Primary driver:** `none`

### Lens scores
| Lens | Score | Direction | Breadth % | N anomalies | N new extremes |
|---|---:|---|---:|---:|---:|
| **labor** | 44.9 | mixed | 44.4% | 1 | 1 |
| **growth** | 50.3 | mixed | 44.0% | 3 | 3 |
| **inflation** | 40.4 | mixed | 38.9% | 2 | 1 |
| **liquidity** | 35.4 | contracting | 21.1% | 1 | 0 |
| **external** | 20.2 | contracting | 0.0% | 0 | 0 |

### Top anomalies (7 серии)
| Series ID | Name BG | Lens | Peer group | Z | Direction | Value | Last obs | NEW-EXT |
|---|---|---|---|---:|---|---:|---|:---:|
| **BOPGSTB** | Търговско салдо, стоки и услуги (млрд. $) | external | external_trade | -2.95 | down | -120267.00 | 2026-10-01 | - |
| **US_PMI_COMPOSITE** | S&P Global US Composite PMI | growth | diffusion_indices | +2.60 | up | 58.40 | 2026-09-01 | ✓ max |
| **PPIFIS** | PPI — Final Demand (производствени цени) | inflation | headline_measures | +2.54 | up | 6.52 | 2026-10-01 | - |
| **HY_OAS** | High Yield спред (HY OAS) | liquidity | credit_spreads | +2.38 | up | 3.76 | 2026-12-10 | - |
| **LABOR_SHARE_NBS** | Labor share — нефермерски бизнес | labor, inflation | labor_share | -2.25 | down | 93.28 | 2026-07-01 | ✓ min |
| **US_PMI_SVCS** | S&P Global US Services PMI | growth | diffusion_indices | +2.09 | up | 58.80 | 2026-09-01 | ✓ max |
| **US_PMI_MFG** | S&P Global US Manufacturing PMI | growth | diffusion_indices | +2.07 | up | 55.90 | 2026-09-01 | ✓ max |

### Narrative hints от макро лещите
- **BOPGSTB**: Census/BEA, месечно. Дефицитът расте и при силно вътрешно търсене, затова посоката е U около собствената норма.
- **US_PMI_COMPOSITE**: Markit композит — global benchmark, complement към ISM. Flash + final estimates.
- **PPIFIS**: Производствени цени → consumer prices с 1-3 месечен lag. Водещ за CPI при трендови промени.
- **HY_OAS**: Risk premium на junk bonds. Spikes предхождат equity volatility и рецесионен стрес. < 300 bps = risk-on; > 800 bps = distress.
- **LABOR_SHARE_NBS**: BLS productivity data. Cyclical fluctuations, но структурният trend е низходящ.
- **US_PMI_SVCS**: Markit services — global comparable. ISM Services има различна methodology.
- **US_PMI_MFG**: Markit mfg — comparable cross-country. ISM е US-only.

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
  - `state`: a_up_b_down
  - `interpretation`: Anchored — realized hot, expectations stable. Credibility holds.
  - `slot_a_label`: Realized inflation
  - `slot_b_label`: Inflation expectations
  - `breadth_a`: 0.833
  - `breadth_b`: 0.333
  - `state_raw`: a_up_b_down
  - `breadth_a_raw`: 0.833
  - `breadth_b_raw`: 0.333
- 🔔 **?**
  - `pair_id`: credit_policy_transmission
  - `name_bg`: Credit spreads × Policy rates
  - `question_bg`: Дали credit следва policy направление — transmission intact?
  - `state`: both_up
  - `interpretation`: Tightening transmits — rates up + credit widens.
  - `slot_a_label`: Credit stress
  - `slot_b_label`: Policy tightening
  - `breadth_a`: 1.0
  - `breadth_b`: 1.0
  - `state_raw`: both_up
  - `breadth_a_raw`: 1.0
  - `breadth_b_raw`: 1.0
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
> Сигналите са в преход — няма доминираща конфигурация. Следващите 2-3 релиза ще ориентират посоката. Най-отклонена леща: Монетарна политика и кредит — breadth 71% (смесено), 1 аномалии, 0 нови екстремума. За наблюдение следващия релиз: US_PMI_COMPOSITE, LABOR_SHARE_NBS (нови 5-годишни екстремуми).

### Supporting signals
- Най-силна аномалия: BOPGSTB z=-2.95
- 4 нови екстремуми в top-7 (lookback 5г.)
- Активни двойки: Inflation anchoring=a_up_b_down; Credit × Policy=both_up; model_vs_market=both_down



---

## 7. EU Macro State — пълен snapshot

**Дата:** 2026-12-12 00:00:00 · **Generated:** 2026-12-12 17:19:05.920064+00:00

**Режим:** `disinflation_cooling` (Дезинфлация и охлаждане)  
**Primary driver:** `stagflation_test`

### Lens scores
| Lens | Score | Direction | Breadth % | N anomalies | N new extremes |
|---|---:|---|---:|---:|---:|
| **labor** | 36.2 | contracting | 28.6% | 1 | 1 |
| **growth** | 41.9 | mixed | 16.7% | 1 | 0 |
| **inflation** | 42.8 | mixed | 50.0% | 1 | 0 |
| **credit** | 40.0 | mixed | 36.8% | 3 | 1 |
| **external** | 56.7 | mixed | 50.0% | 2 | 0 |

### Top anomalies (8 серии)
| Series ID | Name BG | Lens | Peer group | Z | Direction | Value | Last obs | NEW-EXT |
|---|---|---|---|---:|---|---:|---|:---:|
| **EA_OAT_BUND_SPREAD** | OAT-Bund spread (FR-DE 10Y, pp) | credit | sovereign_spreads | +5.22 | up | 1.52 | 2026-11-01 | ✓ max |
| **EA_BUND_2Y** | Bund 2Y benchmark yield | credit | sovereign_yields | +4.91 | up | 3.34 | 2026-11-01 | - |
| **FR_10Y** | France 10Y government bond yield | credit | sovereign_yields | +2.59 | up | 4.81 | 2026-11-01 | - |
| **EA_TRADE_BALANCE** | Търговски баланс (стоки, извън-ЕА, M€, SCA) | external | external_balance | -2.32 | down | -8677.60 | 2026-09-01 | - |
| **EA_SELLING_PRICE_EXP** | Очаквания за продажни цени (промишленост, 3m напред) | inflation, growth | sentiment | +2.15 | up | 25.00 | 2026-11-01 | - |
| **EA_EMPLOYMENT_PERSONS** | Заетост — брой наети (нац. сметки, EA-20, хил. лица) | labor | employment | -2.06 | down | 0.40 | 2026-07-01 | ✓ min |
| **EA_GOV_INTEREST** | Лихвени плащания на държавата (% от БВП) | fiscal | fiscal | +2.02 | up | 2.40 | 2026-04-01 | ✓ max |
| **EA_IMPORT_PRICE_ENERGY** | Импортни цени — енергия (индекс 2021=100) | external | input_costs | +2.00 | up | 70.25 | 2026-10-01 | - |

### Narrative hints от макро лещите
- **EA_OAT_BUND_SPREAD**: Core-but-not-DE EA stress proxy. Captures France-specific stress (e.g., 2024 budget crisis).
- **EA_BUND_2Y**: EA-aggregate 2Y yield. Curve slope (10Y-2Y) проксира policy expectations и recession risk.
- **FR_10Y**: France sovereign yield — компонент на OAT-Bund spread. Core-but-not-DE EA stress indicator.
- **EA_TRADE_BALANCE**: Стоковият баланс с третите страни. Срив към дефицит (2022) = енергийната сметка изпреварва износа. Полярност +1.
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
> Синхронно охлаждане — labor и инфлация отстъпват заедно. Рискът се мести към overshooting, ако claims ускорят. Най-отклонена леща: Инфлация и цени — breadth 11% (свиване), 1 аномалии, 0 нови екстремума. За наблюдение следващия релиз: EA_OAT_BUND_SPREAD (нови 5-годишни екстремуми).

### Supporting signals
- Най-силна аномалия: EA_OAT_BUND_SPREAD z=+5.22 · NEW-5Y-MAX
- 3 нови екстремуми в top-8 (lookback 5г.)
- Активни двойки: Stagflation test=both_down; fragmentation_risk=a_up_b_down; Inflation anchoring=both_down



---

## 8. CN Macro State — пълен snapshot

**Дата:** 2026-12-14 00:00:00 · **Generated:** NaT

**Режим:** `deteriorating` (ВЛОШАВАЩ СЕ)  
**Primary driver:** `None`

### Lens scores
| Lens | Score | Direction | Breadth % | N anomalies | N new extremes |
|---|---:|---|---:|---:|---:|
| **growth** | 32.2 | contracting | -% | - | - |
| **inflation** | 47.0 | mixed | -% | - | - |
| **labor** | 51.6 | mixed | -% | - | - |
| **credit** | 41.5 | mixed | -% | - | - |
| **property** | 19.5 | contracting | -% | - | - |

### Top anomalies (5 серии)
| Series ID | Name BG | Lens | Peer group | Z | Direction | Value | Last obs | NEW-EXT |
|---|---|---|---|---:|---|---:|---|:---:|
| **CN_LPR_1Y** | 1-годишен Loan Prime Rate (PBoC) | credit | rates | -2.53 | down | 3.00 | 2026-11-20 | ✓ min |
| **CN_YOUTH_UNEMPLOYMENT** | Младежка безработица (16-24 г., %) | labor | unemployment | +2.23 | up | 15.79 | 2025-12-31 | ✓ max |
| **CN_GDP_DEFLATOR_Q** | БВП дефлатор (тримесечен, YoY %) | inflation | deflator_quarterly | +2.15 | up | 1.50 | 2026-09-30 | - |
| **CN_RE_INVEST_YOY** | Инвестиции в имоти — натрупани от началото на годината (YoY %) | property | investment | -2.07 | down | -21.60 | 2026-10-01 | ✓ min |
| **CN_CGB_10Y** | 10Y China Government Bond yield | credit | rates | -2.02 | down | 1.51 | 2026-12-14 | ✓ min |

### Narrative hints от макро лещите
- **CN_LPR_1Y**: Замества benchmark lending rate от 2019. Главен policy signal.
- **CN_YOUTH_UNEMPLOYMENT**: Рекорд 21.3% юни 2023. НБС спря публикуването за 6 месеца. Структурен проблем — образователна система произвежда повече дипломирани, отколкото пазарът може да абсорбира.
- **CN_GDP_DEFLATOR_Q**: Имплицитен дефлатор = номинален YoY − реален YoY (от НБС тримесечни данни). Отрицателен 12 поредни тримесечия (2Q2023–1Q2026) → debt-deflation. Ключов falsifier сигнал за recessionary режима.
- **CN_RE_INVEST_YOY**: НБС (чрез chinadata.live). ВНИМАНИЕ: това е темп от началото на годината (YTD), не месечен; през годината се изглажда и се нулира всеки януари/февруари. Дълбок и устойчив спад.
- **CN_CGB_10Y**: Sovereign benchmark. CGB-UST 10Y spread = capital flow incentive.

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
> Претеглен композитен macro score 38.9/100 → режим „ВЛОШАВАЩ СЕ“ (6/6 лещи). 6 лещи, 5 flagged аномалии, 3 cross-lens двойки.



---

## 9. VRM — пълен текущ snapshot

### VRM (жив мозък — data-core overlay)
| Field | Value |
|---|---|
| `date` | 2026-12-11 |
| `as_of` | 2026-12-11 |
| `regime` | REFLATION |
| `alignment_score` | 2.0 |
| `gms_score` | 0.0 |
| `gms_max` | 8 |
| `gms_tier` | LOW |
| `ks_status` | active |

_4W GAP панелът (spy_4w..iwm_4w), `signal` и KS variant/portfolio етикетите нямат жив източник — ръчната серия (vrm_week) е пенсионирана 07.2026._



---

## 10. Rotation events — US + EU, пълни списъци

### US (period: 2026-12-11 → 2026-12-16)

**stable_winner (1m):** +4 entered, -6 exited
  - **Entered:** CNC, DAL, EIX, IBKR
  - **Exited:** D, HST, LLY, TRV, WDC, WSM

**stable_winner (3m):** +2 entered, -2 exited
  - **Entered:** DD, IRM
  - **Exited:** DAL, TRGP

**quality_dip (1m):** +5 entered, -7 exited
  - **Entered:** D, HST, TRV, WDC, WSM _(включително 1 за първи път в историята: WSM)_
  - **Exited:** BIIB, CNC, DAL, EIX, IBKR, KEY, MGM

**quality_dip (3m):** +2 entered, -6 exited
  - **Entered:** DAL, TRGP
  - **Exited:** BIIB, DD, IRM, KEY, LLY, MGM

**faded_bounce (1m):** +4 entered, -7 exited
  - **Entered:** BLDR, PSKY, ROL, UBER
  - **Exited:** ADP, EXE, ICE, KMI, MKC, PODD, SYK

**faded_bounce (3m):** +1 entered, -3 exited
  - **Entered:** UBER
  - **Exited:** ADP, AMT, ICE

### EU (period: 2026-12-11 → 2026-12-17)

**stable_winner (1m):** +5 entered, -7 exited
  - **Entered:** ALE.WA, GL9.IR, ING.WA, SOBI.ST, SWED-A.ST _(включително 2 за първи път в историята: ALE.WA, SOBI.ST)_
  - **Exited:** DHER.DE, IHG.L, INDU-C.ST, MT.AS, RBI.VI, SDZ.SW, UNI.MI

**stable_winner (3m):** +2 entered, -6 exited
  - **Entered:** ABN.AS, ALE.WA _(включително 1 за първи път в историята: ALE.WA)_
  - **Exited:** AAL.L, INDU-C.ST, JYSK.CO, RBI.VI, SGRO.L, ZEG.L

**quality_dip (1m):** +6 entered, -4 exited
  - **Entered:** DHER.DE, IHG.L, MT.AS, RBI.VI, SDZ.SW, UNI.MI _(включително 1 за първи път в историята: DHER.DE)_
  - **Exited:** GL9.IR, ING.WA, SOBI.ST, SWED-A.ST

**quality_dip (3m):** +5 entered, -1 exited
  - **Entered:** AAL.L, JYSK.CO, RBI.VI, SGRO.L, ZEG.L
  - **Exited:** ABN.AS

**faded_bounce (1m):** +6 entered, -3 exited
  - **Entered:** BEIJ-B.ST, HOLM-B.ST, MNDI.L, RED.MC, SAP.DE, UMG.AS
  - **Exited:** BIM.PA, BWY.L, RNO.PA

**faded_bounce (3m):** +8 entered, -5 exited
  - **Entered:** BALD-B.ST, BEIJ-B.ST, BZU.MI, MNDI.L, MRO.L, SHL.DE, TOM.OL, UMG.AS _(включително 2 за първи път в историята: BZU.MI, SHL.DE)_
  - **Exited:** BEI.DE, LIGHT.AS, RNO.PA, VEND.OL, WIE.VI



---

## 11. COT positioning — текуща картина (cot_monitor)

### COT Monitor (38 markets) (snapshot: 2026-12-08 00:00:00)
_Percentile = пълна история, N седмици (`hist_weeks`) — несравним между пазари._
| Market | Asset class | Net position | Net % | Percentile (пълна история) | Ист. седмици | Weekly change |
|---|---|---:|---:|---:|---:|---:|
| **soymeal** | Commodities | 150083 | 98.7 | 98.7 | 1070 | 78082 |
| **cotton** | Commodities | 70156 | 87.2 | 87.2 | 1070 | 14774 |
| **rbob** | Commodities | 76910 | 85.6 | 85.6 | 1070 | -9456 |
| **sugar** | Commodities | 135984 | 70.3 | 70.3 | 1070 | -57212 |
| **soybeans** | Commodities | 117361 | 70.1 | 70.1 | 1070 | 13298 |
| **copper** | Commodities | 23961 | 69.9 | 69.9 | 1070 | -10541 |
| **sp500** | US Equities | -228878 | 68.7 | 68.7 | 1070 | 74182 |
| **jpy** | FX | -644 | 68.3 | 68.3 | 1070 | 16211 |
| **bitcoin** | Crypto | -2688 | 66.9 | 66.9 | 453 | -1445 |
| **russell** | US Equities | -30029 | 65.3 | 65.3 | 606 | 14400 |
| **vix** | Volatility | -23489 | 64.3 | 64.3 | 1029 | 11273 |
| **nasdaq** | US Equities | -830 | 55.0 | 55.0 | 1070 | -14797 |
| **aud** | FX | 8728 | 47.0 | 47.0 | 1070 | -42091 |
| **gbpfx** | FX | 7144 | 44.4 | 44.4 | 1070 | -27351 |
| **dxy** | FX | -3780 | 43.7 | 43.7 | 1070 | -6630 |
| **gold** | Commodities | 101971 | 41.1 | 41.1 | 1070 | -12435 |
| **us30y** | Rates | -127194 | 39.5 | 39.5 | 1070 | 22664 |
| **coffee** | Commodities | 1701 | 38.4 | 38.4 | 1070 | -3271 |
| **soyoil** | Commodities | -772 | 34.3 | 34.3 | 1070 | -8505 |
| **brent** | Commodities | 1142 | 30.0 | 30.0 | 253 | -2618 |
| **cattle** | Commodities | 36702 | 29.4 | 29.4 | 1070 | 1822 |
| **heatingoil** | Commodities | 2292 | 28.2 | 28.2 | 1070 | -478 |
| **us2y** | Rates | -1123673 | 20.6 | 20.6 | 1070 | 381531 |
| **eurfx** | FX | -81580 | 20.2 | 20.2 | 1070 | -9904 |
| **chf** | FX | -11754 | 19.8 | 19.8 | 1070 | 4316 |
| **wheat** | Commodities | -79245 | 16.2 | 16.2 | 1070 | 2122 |
| **corn** | Commodities | -127241 | 15.5 | 15.5 | 1070 | -64930 |
| **us5y** | Rates | -2221928 | 10.8 | 10.8 | 1070 | 107154 |
| **cocoa** | Commodities | -16228 | 10.8 | 10.8 | 1070 | 5602 |
| **cad** | FX | -57469 | 10.6 | 10.6 | 1070 | 10736 |
| **platinum** | Commodities | -6768 | 8.3 | 8.3 | 1070 | -7529 |
| **silver** | Commodities | -4839 | 8.1 | 8.1 | 1070 | -7068 |
| **usultra10y** | Rates | -388131 | 5.7 | 5.7 | 560 | -84532 |
| **wti** | Commodities | 44417 | 5.0 | 5.0 | 1070 | -26167 |
| **natgas** | Commodities | -257219 | 0.8 | 0.8 | 1070 | -32893 |
| **hogs** | Commodities | -49280 | 0.5 | 0.5 | 1070 | 1804 |
| **palladium** | Commodities | -16193 | 0.4 | 0.4 | 1070 | -410 |
| **us10y** | Rates | -2617385 | 0.1 | 0.1 | 1070 | -316058 |



---

## 12. Momentum leaders (SP500 + STOXX600)

### SP500 momentum top 20
| Rank | Symbol | Sector | Mom score | 1m | 3m | 6m | 12m | Sharpe | Drawdown |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **MRNA** | Healthcare | 95.8 | 2.6% | 39.7% | 257.3% | 619.5% | 1.50 | -34.2% |
| 2 | **SN** | Consumer Cyclical | 94.2 | 8.7% | 46.0% | 81.7% | 96.5% | 1.69 | -25.7% |
| 3 | **PANW** | Technology | 89.2 | 44.0% | 21.4% | 61.4% | 70.0% | 1.55 | -32.5% |
| 4 | **CRL** | Healthcare | 87.6 | 1.0% | 20.3% | 85.8% | 69.3% | 1.02 | -33.9% |
| 5 | **OKTA** | Technology | 86.9 | 17.6% | 10.3% | 85.4% | 102.1% | 1.14 | -33.1% |
| 6 | **CBOE** | Financial Services | 86.0 | -3.5% | 36.7% | 43.5% | 54.1% | 0.94 | -36.7% |
| 7 | **BIIB** | Healthcare | 85.7 | 18.8% | 36.4% | 50.4% | 43.2% | 1.27 | -14.3% |
| 8 | **HAS** | Consumer Cyclical | 85.7 | -2.0% | 33.6% | 43.1% | 52.6% | 1.10 | -27.3% |
| 9 | **AMGN** | Healthcare | 83.4 | 1.6% | 23.6% | 38.2% | 45.0% | 1.17 | -16.6% |
| 10 | **P** | Technology | 82.7 | 16.9% | 16.5% | 66.7% | 49.0% | 0.71 | -41.4% |
| 11 | **REGN** | Healthcare | 82.2 | 7.5% | 29.7% | 68.6% | 27.0% | 0.81 | -25.9% |
| 12 | **MSI** | Technology | 82.0 | 1.8% | 18.2% | 36.0% | 47.6% | 1.42 | -20.8% |
| 13 | **LH** | Healthcare | 81.9 | 2.1% | 17.9% | 46.9% | 42.5% | 1.37 | -13.4% |
| 14 | **VTRS** | Healthcare | 81.5 | -6.4% | 13.3% | 24.3% | 82.1% | 1.55 | -19.0% |
| 15 | **BDX** | Healthcare | 80.6 | -3.6% | 15.0% | 48.2% | 40.3% | 0.98 | -23.1% |
| 16 | **RVTY** | Healthcare | 79.9 | 4.9% | 6.4% | 59.6% | 50.4% | 1.02 | -30.1% |
| 17 | **DGX** | Healthcare | 78.3 | 2.4% | 8.9% | 36.9% | 44.8% | 1.47 | -11.6% |
| 18 | **TGT** | Consumer Defensive | 78.3 | 1.3% | 2.3% | 28.9% | 70.0% | 1.58 | -12.9% |
| 19 | **CRWD** | Technology | 78.0 | 5.3% | -4.3% | 37.7% | 83.2% | 1.01 | -35.8% |
| 20 | **PTC** | Technology | 77.8 | 0.1% | 46.1% | 68.0% | 12.2% | 0.16 | -37.5% |

### STOXX600 momentum top 20
| Rank | Symbol | Sector | Mom score | 1m | 3m | 6m | 12m | Sharpe | Drawdown |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **ALE.WA** | Consumer Cyclical | 95.2 | 5.0% | 43.1% | 83.5% | 117.3% | 2.62 | -26.1% |
| 2 | **BME.L** | Consumer Cyclical | 94.0 | -3.6% | 46.9% | 85.7% | 109.1% | 1.52 | -19.8% |
| 3 | **GMAB.CO** | Healthcare | 92.8 | 5.8% | 63.9% | 116.9% | 75.8% | 1.28 | -32.3% |
| 4 | **BFT.WA** | Industrials | 90.1 | 10.2% | 31.7% | 43.9% | 86.8% | 2.39 | -17.4% |
| 5 | **ORNBV.HE** | Healthcare | 89.2 | 2.9% | 29.6% | 53.2% | 73.3% | 1.77 | -12.2% |
| 6 | **TECN.SW** | Healthcare | 88.7 | 10.7% | 17.9% | 72.0% | 88.4% | 1.75 | -28.4% |
| 7 | **LPP.WA** | Consumer Cyclical | 87.7 | 9.3% | 42.1% | 73.3% | 47.0% | 1.23 | -24.2% |
| 8 | **DEMANT.CO** | Healthcare | 86.9 | 10.1% | 26.7% | 49.1% | 62.2% | 1.59 | -24.8% |
| 9 | **SOON.SW** | Healthcare | 86.8 | 7.0% | 32.7% | 60.1% | 47.3% | 1.63 | -24.4% |
| 10 | **DSFIR.AS** | Basic Materials | 86.7 | 12.7% | 26.7% | 52.9% | 55.8% | 1.72 | -24.8% |
| 11 | **LOTB.BR** | Consumer Defensive | 86.6 | 6.4% | 23.1% | 33.1% | 79.6% | 2.63 | -11.1% |
| 12 | **BAYN.DE** | Healthcare | 83.5 | -0.4% | 16.3% | 44.9% | 60.4% | 1.14 | -30.6% |
| 13 | **BPT.L** | Financial Services | 83.5 | -1.2% | 27.9% | 63.5% | 42.0% | 0.75 | -24.8% |
| 14 | **KRZ.IR** | Consumer Defensive | 82.0 | 9.4% | 32.2% | 41.8% | 33.2% | 1.46 | -20.2% |
| 15 | **PUIG.MC** | Consumer Defensive | 81.6 | 9.8% | 30.4% | 38.8% | 37.1% | 1.22 | -18.2% |
| 16 | **VPK.AS** | Energy | 80.9 | 4.4% | 19.3% | 25.1% | 54.8% | 2.08 | -12.3% |
| 17 | **RAND.AS** | Industrials | 80.8 | 4.1% | 17.5% | 60.8% | 39.6% | 0.85 | -34.0% |
| 18 | **KESKOB.HE** | Consumer Defensive | 80.6 | 4.4% | 18.6% | 36.7% | 41.5% | 1.78 | -13.3% |
| 19 | **GETI-B.ST** | Healthcare | 80.6 | 2.7% | 20.6% | 47.7% | 35.1% | 1.30 | -20.7% |
| 20 | **OCTV-SDB.ST** | Technology | 80.5 | 4.1% | 20.6% | 38.6% | -% | 1.14 | -20.5% |



---

## 13. Stock Selection — top 15 + bottom 5 (composite score)

### Top 15 (composite score)
| Rank | Ticker | Sector | Composite | Trend | Quality | Value | Risk | 52w ret | P/E | ROE |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | **MRNA** | Health Care | 0.862 | 2.584 | 0.000 | 0.000 | 0.000 | - | - | - |
| 2 | **WBD** | Communication Services | 0.752 | 2.256 | 0.000 | 0.000 | 0.000 | - | - | - |
| 3 | **TGT** | Consumer Staples | 0.747 | 2.239 | 0.000 | 0.000 | 0.000 | - | - | - |
| 4 | **BEN** | Financials | 0.717 | 2.149 | 0.000 | 0.000 | 0.000 | - | - | - |
| 5 | **SWK** | Industrials | 0.714 | 2.142 | 0.000 | 0.000 | 0.000 | - | - | - |
| 6 | **CBOE** | Financials | 0.702 | 2.105 | 0.000 | 0.000 | 0.000 | - | - | - |
| 7 | **SNDK** | Information Technology | 0.663 | 1.988 | 0.000 | 0.000 | 0.000 | - | - | - |
| 8 | **HAS** | Consumer Discretionary | 0.660 | 1.980 | 0.000 | 0.000 | 0.000 | - | - | - |
| 9 | **BBY** | Consumer Discretionary | 0.635 | 1.905 | 0.000 | 0.000 | 0.000 | - | - | - |
| 10 | **HST** | Real Estate | 0.625 | 1.874 | 0.000 | 0.000 | 0.000 | - | - | - |
| 11 | **CPAY** | Financials | 0.621 | 1.863 | 0.000 | 0.000 | 0.000 | - | - | - |
| 12 | **MU** | Information Technology | 0.618 | 1.854 | 0.000 | 0.000 | 0.000 | - | - | - |
| 13 | **EBAY** | Consumer Discretionary | 0.605 | 1.813 | 0.000 | 0.000 | 0.000 | - | - | - |
| 14 | **DELL** | Information Technology | 0.587 | 1.761 | 0.000 | 0.000 | 0.000 | - | - | - |
| 15 | **GWW** | Industrials | 0.584 | 1.751 | 0.000 | 0.000 | 0.000 | - | - | - |

### Bottom 5 (worst composite score)
| Rank | Ticker | Sector | Composite | Trend | Quality | Value | Risk |
|---:|---|---|---:|---:|---:|---:|---:|
| 503 | **FIS** | Financials | -1.015 | -3.045 | 0.000 | 0.000 | 0.000 |
| 502 | **NRG** | Utilities | -1.012 | -3.036 | 0.000 | 0.000 | 0.000 |
| 501 | **COIN** | Financials | -0.928 | -2.785 | 0.000 | 0.000 | 0.000 |
| 500 | **CSGP** | Real Estate | -0.923 | -2.768 | 0.000 | 0.000 | 0.000 |
| 499 | **BSX** | Health Care | -0.892 | -2.676 | 0.000 | 0.000 | 0.000 |



---

## Mета — навигация и употреба

**Този файл е comprehensive raw data dump за downstream AI агенти (parallel-thinking, deep research, custom workflows).** Не е narrative, не е bullet sheet. Структуриран за machine + human парсване.

### Свързани сателитни артефакти

- **Structured briefing:** `briefings/2026-W51.md` — TLDR + 8 sections, ~10KB
- **Narrative briefing:** `briefings/narrative_2026-W51.md` — БГ prose за weekly-story-teller, ~5KB
- **Backtest reports:** `briefings/backtests/backtest_*.md` — пълни forward returns per canonical query
- **Interactive dashboard:** https://tsvetoslavtsachev.github.io/macro-satellite/
- **Raw archives:** `storage/raw/YYYY-MM-DD/` — оригиналните JSON-и от dashboards

### Регенериране

```
cd C:\Projects\macro\macro-satellite
python -m macro_satellite export-week                      # current week
python -m macro_satellite export-week --week 2026-12-14  # anchor date
```

Регенерира се автоматично при weekly-briefing.yml workflow всеки петък 09:00 София.
