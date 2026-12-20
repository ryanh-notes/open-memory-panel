# Automated Data Audit Report — Open Memory Price Panel (1957–2026)

- **Dataset Version:** `v2.0.0`
- **Content SHA-256 Fingerprint:** `efec35ced924` (`efec35ced924f68c56d0bd41c445f600059fe917e19a2f4ad01d498d2700b6dc`)
- **Total Verified Rows:** `714` (`1957-01-01` to `2026-12-14`)
- **Assertions Passed:** `True` (0 duplicate keys, 0 non-positive values, BoM share max sum error `0.01%`, spend-vs-share max recon error `0.0048%`)

## 1. Reproducible Headline Benchmarks

| Benchmark | Verified Value | Basis / Provenance |
| :--- | :--- | :--- |
| 70-Year Deflation Span (1957 → trough) | `11.51` orders of magnitude (`$411,041,792,000` → `$1.28/GB`) | McCallum historical DRAM (`n=411`) |
| Era I — Golden Planar Scaling (1975–2012) | `36.07% / yr` (halving every `1.55 yrs`, $R^2 = 0.9776$) | OLS on $\ln(\text{USD/GB})$, `n=295` |
| Era II — Scaling Slowdown Wall (2013–2024, disjoint) | `12.31% / yr` (halving slowed to `5.28 yrs`, $R^2 = 0.7098$) | OLS on $\ln(\text{USD/GB})$, `n=109` |
| Era III — DDR5 Retail Shock (trough → peak → Jul '26) | `$1.84` (2024-12-01) → `$13.28` (2026-03-01, `7.23x`; `9.22x` Mar '26 trend) → `$11.41` (2026-07-01) | `8.27x` above Era II Jul '26 median trend (`$1.38/GB`) |
| Era III — DDR4 Retail Shock (Sep 2025 → Jul 2026) | `$2.12` → `$8.41/GB` (`3.97x`; **note Jul '26 `n=2` low sample**) | Keepa retail series (`Jun '26`: `$5.96`, `n=65`) |
| NAND SSD Retail Shock (2025 trough → Jul 2026) | `$0.0446` (2025-07-01) → `$0.1050/GB` (`2.35x`) | Keepa (`n=21` caveat in Jul 2026) |
| HBM $/GB Inversion (2021 → Mar 2025 peak) | `$6.0` → `$18.0/GB` (`3.0x`) | Manual / SemiAnalysis / TrendForce |
| HBM $/TBps Bandwidth Cost (2021 → Mar 2025 peak) | `$209` → `$352` per TB/s (`+68.4%`) | Derived from $/GB and JEDEC/Rambus shipping bandwidth |
| AI Accelerator HBM Cost Share (2024-01-01 → 2025-10-01) | `51.87%` (`$1.68B/qtr`) → `63.42%` (`$11.00B/qtr`, `6.56x`) | Epoch AI 4-designer BoM panel |
| HBM-to-Logic Cost Ratio (2025-10-01) | `4.906x` (HBM `63.42%` vs Logic `12.93%`; HBM+Pkg = `78.24%`) | Epoch AI 4-designer BoM panel |
| Dec 2026 Update — DDR5 Retail & Module Spot | Retail `$12.97/GB` (`9.94x` Era II Dec '26 trend `$1.30`); 16GB module spot `$15.23/GB` | Tom's Hardware / PCPartPicker / DRAMeXchange |
| Dec 2026 Update — NAND First Crack (Wafer Spot Crash) | 512Gb TLC wafer spot plunged `-20.46%` WoW (`$0.19781` → `$0.15733/GB`) and `-6.9%` on Dec 14 (`$0.14648/GB`, **`-25.95%`** 2-wk); retail SSD `$0.1038/GB` | TrendForce / TechPowerUp / US retail floor |
| Dec 2026 Update — HBM4 Q4 Initial Contract Ramp | Est. `>$16.40/GB`; `$295/TBps` at JEDEC 8Gbps base (`-16.2%` vs peak) or **`$210–$231/TBps`** at Rubin-class 10–11Gbps | TrendForce Q4 2026 (`>$2.05/Gb`) |

## 2. Methodological Caveats & Audited Edge Cases

1. **Cheapest-DRAM Basket Switching (DDR3 Substitution Bias):**
   In `9` of 24 Keepa DRAM months (including every month from Jan–Jul 2026), `DRAM cheapest (Keepa)` tracks legacy **DDR3** (`$3.45/GB` in `2026-07-01`) rather than modern DDR4 (`$8.41/GB`) or DDR5 (`$11.41/GB`). Naive use of a single 'cheapest RAM' index therefore severely understates current-generation DRAM inflation.
2. **McCallum-to-Keepa Source Seam (Jul → Aug 2024):**
   McCallum ends `2024-07-01` at `$1.53/GB` (curated retail kit); Keepa begins `2024-08-01` at `$0.90/GB` (cheapest observed listing), reverting to `$1.62/GB` in `2024-09-01`. Do not interpret the one-month Aug 2024 dip as a structural price crash.
3. **Low-Sample Months in Keepa DRAM & NAND:**
   Keepa DRAM low-sample flags (`< 25%` of series median): `2026-07-01 DDR4 (Keepa)` (`n=2` vs median `30`, `$8.41/GB`). Recent (2024–2026) Keepa NAND median sample count is `109`; flagged recent low-sample months: `2026-07-01` (`n=21`, `$0.1050/GB`) (plus `31` early 2016–2019 ramp months with `n < 15`).
4. **Projected / Forward Data Points Explicitly Tagged:**
   The following rows are tagged `data_status = projected` and rendered with dashed/hollow styling rather than mixed with realized prints: `2026-09-01 HBM $/GB` (`16.5 USD/GB`), `2026-09-01 HBM $/TBps` (`297.0 USD per TB/s`).
5. **Multi-Metric Schema Discipline:**
   The 714 rows span 4 distinct metrics (`usd_per_gb`: 644, `usd_per_tbps`: 6, `percent_share`: 32, `usd_billion`: 32). Downstream queries MUST filter on `metric` before aggregating.

## 3. Fidelity Scorecard (Deterministic Schema & Accounting Contracts)

| Contract Gate | Status | Audited Value |
| :--- | :---: | :--- |
| Primary-Key Uniqueness `(date, category, series, metric)` | `PASS` | `0` duplicates across `714` rows |
| Strictly Positive Finite Values | `PASS` | `0` non-positive rows |
| Multi-Metric Domain Integrity | `PASS` | `4` allowed metrics (`usd_per_gb`, `usd_per_tbps`, `percent_share`, `usd_billion`) |
| Epoch AI BoM Share Sum-to-100% Error | `PASS` | max abs err `0.01%` (`< 0.05%` gate) |
| Epoch AI Spend-vs-Share Reconciliation | `PASS` | max recon err `0.0048%` (`< 0.15%` gate) |
| Deterministic Zero-Diff Fingerprint | `PASS` | `fp=efec35ced924` (zero wall-clock timestamps) |
