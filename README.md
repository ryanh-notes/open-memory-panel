# Open Memory Price Panel (1957–2026)

> **The Memory Wall in Numbers (`v1.2.0`, updated Dec 15, 2026)** — An open, reproducible, and audited **713-record** empirical panel spanning 70 years of DRAM, NAND, HBM, and AI accelerator BoM economics.

- **Live Interactive Dashboard (EN / 中文):** https://ryanh-notes.github.io/open-memory-panel/
- **4-Page Research Note (EN PDF):** https://ryanh-notes.github.io/open-memory-panel/The_Memory_Wall_in_Numbers_EN.pdf
- **4-Page Research Note (中文 PDF):** https://ryanh-notes.github.io/open-memory-panel/The_Memory_Wall_in_Numbers_ZH.pdf
- **Raw Audited CSV (713 rows):** https://ryanh-notes.github.io/open-memory-panel/memory-prices.csv
- **Series Companion (Supply-Chain Revenue & CapEx):** [Open Taiwan AI Supply-Chain Pulse (2018–2026)](https://ryanh-notes.github.io/open-taiwan-ai-pulse/) ([GitHub](https://github.com/ryanh-notes/open-taiwan-ai-pulse))
- **Follow Updates on X:** [@ryanh_notes](https://x.com/ryanh_notes)

## Key Empirical Findings (`v1.2.0`)

1. **Era I — Golden Planar Scaling (`1975–2012`, $n=295$):** `−36.07%/yr` DRAM deflation (halving every `1.55 yrs`, $R^2 = 0.9776$).
2. **Era II — The Scaling Slowdown Wall (`2013–2024`, disjoint, $n=109$):** Deflation slowed `3.4x` to `−12.31%/yr` (halving stretched to `5.28 yrs`, $R^2 = 0.7098$).
3. **Era III — AI Memory Wall & Dec 2026 Great Divergence (`2025–2026`):**
   - **Retail DDR5** surged from `$1.84/GB` (`2024-12`) to a `$13.28/GB` peak (`2026-03`) and held **`$12.97/GB`** in Dec 2026 retail benchmarks (`9.94x` Era II Dec '26 log-linear median trend `$1.30/GB`; DRAMeXchange 16GB module spot **`$15.23/GB`**; note bare `DDR5 16Gb` chip spot already pulled back `−10.6%` off late-Oct highs).
   - **Retail DDR4** held **`$8.15/GB`** in Dec 2026 (note Jul '26 Keepa `$8.41` rests on thin `n=2` listings).
   - **NAND's First Crack (Dec 2026):** While consumer 2TB NVMe SSD floors held `$0.1038/GB`, TrendForce `512Gb TLC NAND` wafer spot plunged **`−20.5%` WoW** (`$12.66 → $10.069` per 64GB wafer, Nov 30 → Dec 7) as Q1 2027 NAND contracts turned flat-to-down (`0%` to `−5%` QoQ).
   - **HBM4 Q4 2026 Initial Contract Est.:** TrendForce Q4 2026 initial production contracts (`>$16.40/GB`) imply **`$295/TBps`** at JEDEC 8Gbps base (`−16.2%` off HBM3e peak) or **`$210–$231/TBps`** at Rubin-class 10–11Gbps shipping speeds — showing bandwidth deflation resuming slowly only at top-bin speeds.
   - **AI Accelerator BoM (Epoch AI 4-designer panel, latest available through 2025Q4):** HBM rose from `51.87%` (`$1.68B/qtr`) in `2024Q1` to **`63.42%`** (`$11.00B/qtr`, `6.56x`) in `2025Q4` — **`4.91x`** logic silicon (`12.93%`). HBM + Packaging = **`78.24%`** of component BoM.

---

## Reproducible Audit & Build

- **Data Audit & Website Bundle (zero external dependencies):**
  ```bash
  python3 scripts/audit_and_build.py
  ```
- **Publication Charts & Typst Variables (requires `matplotlib`, `numpy`):**
  ```bash
  python3 scripts/generate_report_assets.py
  ```

---

## Key Audited Caveats

- **DDR3 Substitution Bias:** In `9` of 24 Keepa DRAM months (every month Jan–Jul 2026), `DRAM cheapest (Keepa)` tracked legacy **DDR3** (`$3.45/GB`), masking DDR4/DDR5 inflation.
- **Low-Sample Months:** Jul '26 Keepa DDR4 (`$8.41/GB`) has `n=2` listings (Jun '26: `$5.96`, `n=65`); Jul '26 Keepa NAND (`$0.1050/GB`) has `n=21` (recent median `n=109`). Independent Dec '26 benchmarks corroborate both levels.
- **Source Seams & Channel Lag:** McCallum (`2024-07`) → Keepa (`2024-08`) and Keepa (`2026-07`) → Dec '26 retail/spot trackers are kept in distinct series. Retail/spot prints show wider amplitude than OEM quarterly contracts.
- **Multi-Metric Discipline:** The `713` rows span 4 metrics (`usd_per_gb`, `usd_per_tbps`, `percent_share`, `usd_billion`). Always filter on `metric` before aggregating.

---

## Data Sources, Attribution & Disclaimer

All `713` observations are compiled strictly from publicly available sources attributed row-by-row:
- **John C. McCallum (`jcmit.net` via Internet Archive):** Historical DRAM (`1957–2024`, `n=411`).
- **Keepa:** Retail DRAM & NAND summary observations (`2016–2026`, `n=214`).
- **Epoch AI (https://epoch.ai, CC BY 4.0):** Quarterly AI-accelerator BoM share & spend (`2024Q1–2025Q4`, `n=64`), reshaped to long format.
- **TrendForce / DRAMeXchange / TechPowerUp / SemiAnalysis:** Publicly reported HBM, module spot, and wafer spot benchmarks (`n=14`).
- **Public Retail Trackers (`market_tracker` & `manual` anchors):** Tom's Hardware, PCPartPicker, Notebookcheck, RamRadar, Newegg, DropReference (`n=10`).

*Curated by Ryan H. ([@ryanh_notes](https://x.com/ryanh_notes)). Informational and empirical research purposes only — **not investment advice**.*
