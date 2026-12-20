# Open Memory Price Panel (1957–2026)

[![Live Dashboard](https://img.shields.io/badge/Live_Dashboard-Interactive_EN%2F%E4%B8%AD%E6%96%87-1d4ed8?style=flat-square)](https://ryanh-notes.github.io/open-memory-panel/)
[![Dataset](https://img.shields.io/badge/Audited_Data-v2.0.0_%C2%B7_714_Rows-0f766e?style=flat-square)](https://ryanh-notes.github.io/open-memory-panel/memory-prices.csv)
[![Follow on X](https://img.shields.io/badge/X-Follow_%40ryanh__notes-111827?style=flat-square&logo=x&logoColor=white)](https://x.com/ryanh_notes)

> **The Memory Wall in Numbers (`v2.0.0`, updated Dec 2026)** — An open, reproducible, and audited **714-record** empirical panel (`1957-01-01` to `2026-12-14`) spanning 70 years of DRAM, NAND, HBM, and AI accelerator BoM economics.

[![Open Memory Price Panel Preview](./site/og_preview.png)](https://ryanh-notes.github.io/open-memory-panel/)

- **Live Interactive Dashboard (EN / 中文):** https://ryanh-notes.github.io/open-memory-panel/
- **4-Page Research Note (EN PDF):** https://ryanh-notes.github.io/open-memory-panel/The_Memory_Wall_in_Numbers_EN.pdf
- **3-Page Research Note (中文 PDF):** https://ryanh-notes.github.io/open-memory-panel/The_Memory_Wall_in_Numbers_ZH.pdf
- **Raw Audited CSV (`714` rows):** https://ryanh-notes.github.io/open-memory-panel/memory-prices.csv
- **Monthly Audited Updates on X:** [@ryanh_notes](https://x.com/ryanh_notes)

### Open AI Economy Data Series (4 Open, Audited Dashboards)

| Pillar | Live Dashboard | GitHub Repo | Core Scope |
| :--- | :--- | :--- | :--- |
| **1/4 Price Side (This Repo)** | [Memory Price Panel ↗](https://ryanh-notes.github.io/open-memory-panel/) | [`open-memory-panel`](https://github.com/ryanh-notes/open-memory-panel) | 70-yr DRAM/NAND/HBM prices (`714` rows) & AI accelerator BoM |
| **2/4 Hardware Revenue** | [Taiwan AI Supply-Chain Pulse ↗](https://ryanh-notes.github.io/open-taiwan-ai-pulse/) | [`open-taiwan-ai-pulse`](https://github.com/ryanh-notes/open-taiwan-ai-pulse) | 29 Taiwan AI leaders (`3,206` monthly rows, IFRS dedup, PIT vs. RW) |
| **3/4 Physical Power & Grid** | [US AI Power & Grid Wall ↗](https://ryanh-notes.github.io/open-ai-power-grid-panel/) | [`open-ai-power-grid-panel`](https://github.com/ryanh-notes/open-ai-power-grid-panel) | DOE/EIA state load DiD (`10,251` rows), `288.5 GW` queue & 22 SEC filers |
| **4/4 Capital Cycle & ROI** | [AI CapEx, Leases & ROI Wall ↗](https://ryanh-notes.github.io/open-ai-capex-roi-panel/) | [`open-ai-capex-roi-panel`](https://github.com/ryanh-notes/open-ai-capex-roi-panel) | 6 Compute Buyers (`-$22.2B` All-In FCF) vs. 7 Suppliers (`+$269.9B` FCF) |

## Key Empirical Findings (`v2.0.0`)

1. **Era I — Golden Planar Scaling (`1975–2012`, $n=295$):** `−36.07%/yr` DRAM deflation (halving every `1.55 yrs`, $R^2 = 0.9776$).
2. **Era II — The Scaling Slowdown Wall (`2013–2024`, disjoint, $n=109$):** Deflation slowed `3.4x` to `−12.31%/yr` (halving stretched to `5.28 yrs`, $R^2 = 0.7098$).
3. **Era III — AI Memory Wall & Dec 2026 Great Divergence (`2025–2026`):**
   - **Retail DDR5** surged from `$1.84/GB` (`2024-12`) to a `$13.28/GB` peak (`2026-03`) and held **`$12.97/GB`** in Dec 2026 retail benchmarks (`9.94x` Era II Dec '26 log-linear median trend `$1.30/GB`; DRAMeXchange 16GB module spot **`$15.23/GB`**; note bare `DDR5 16Gb` chip spot already pulled back `−10.6%` off late-Oct highs).
   - **Retail DDR4** held **`$8.15/GB`** in Dec 2026 (note Jul '26 Keepa `$8.41` rests on thin `n=2` listings).
   - **NAND's First Crack (Dec 2026):** While consumer 2TB NVMe SSD floors held `$0.1038/GB`, TrendForce `512Gb TLC NAND` wafer spot plunged **`−20.5%` WoW** on Dec 7 (`$12.66 → $10.069`) and another **`−6.89%` WoW** on Dec 14 to **`$9.375`** (**`−25.95%` in two weeks**) as Q1 2027 NAND contracts turned flat-to-down (`0%` to `−5%` QoQ).
   - **HBM4 Q4 2026 Initial Contract Est.:** TrendForce Q4 2026 initial production contracts (`>$16.40/GB`) imply **`$295/TBps`** at JEDEC 8Gbps base (`−16.2%` off HBM3e peak) or **`$210–$231/TBps`** at Rubin-class 10–11Gbps shipping speeds — showing bandwidth deflation resuming slowly only at top-bin speeds.
   - **AI Accelerator BoM (Epoch AI 4-designer panel, latest available through 2025Q4):** HBM rose from `51.87%` (`$1.68B/qtr`) in `2024Q1` to **`63.42%`** (`$11.00B/qtr`, `6.56x`) in `2025Q4` — **`4.91x`** logic silicon (`12.93%`). HBM + Packaging = **`78.24%`** of component BoM.

---

## Zero-Clone Query via DuckDB / Parquet

All tables and Frictionless metadata (`datapackage.json`) are published statically on GitHub Pages so DuckDB can query them over HTTP range requests with zero repo clone:

```sql
SELECT date, series, metric, value, unit
FROM read_parquet('https://ryanh-notes.github.io/open-memory-panel/data/memory_prices.parquet')
ORDER BY date DESC
LIMIT 10;
```

Or in Python (`pip install duckdb`):

```python
import duckdb
df = duckdb.sql("SELECT * FROM read_parquet('https://ryanh-notes.github.io/open-memory-panel/data/memory_prices.parquet')").df()
```

---

## Reproducible Audit & Build

- **Data Audit, Frictionless `datapackage.json` & Website Bundle (zero external dependencies; exports `.parquet` when `pyarrow` is installed):**
  ```bash
  python3 scripts/audit_and_build.py
  pytest -v tests/test_pipeline.py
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
- **Multi-Metric Discipline:** The `714` rows span 4 metrics (`usd_per_gb`, `usd_per_tbps`, `percent_share`, `usd_billion`). Always filter on `metric` before aggregating.

---

## Verification Contracts & Cross-Repo Interop

Every push and scheduled Monday CI run verifies deterministic zero-diff idempotency (zero wall-clock timestamps, content-hashed SHA-256 fingerprint), Frictionless `datapackage.json` parity, and typed Apache Parquet schema/nullability/domain contracts (`pytest -v tests/test_pipeline.py`), emitting a machine-audited Fidelity Scorecard in [`AUDIT_REPORT.md`](./AUDIT_REPORT.md).

Because all four pillars publish static Parquet tables on GitHub Pages, you can join memory spot/retail prints directly against Taiwan monthly revenue or U.S. SEC filings in a single zero-clone DuckDB query:

```sql
SELECT m.date, m.series, m.value AS usd_per_gb
FROM read_parquet('https://ryanh-notes.github.io/open-memory-panel/data/memory_prices.parquet') m
WHERE m.metric = 'usd_per_gb' AND m.date >= DATE '2026-11-01'
ORDER BY m.date DESC, m.series;
```

---

## Data Sources, Attribution & Disclaimer

All `714` observations are compiled strictly from publicly available sources attributed row-by-row:
- **John C. McCallum (`jcmit.net` via Internet Archive):** Historical DRAM (`1957–2024`, `n=411`).
- **Keepa:** Retail DRAM & NAND summary observations (`2016–2026`, `n=214`).
- **Epoch AI (https://epoch.ai, CC BY 4.0):** Quarterly AI-accelerator BoM share & spend (`2024Q1–2025Q4`, `n=64`), reshaped to long format.
- **TrendForce / DRAMeXchange / TechPowerUp / SemiAnalysis:** Publicly reported HBM, module spot, and wafer spot benchmarks (`n=15`).
- **Public Retail Trackers (`market_tracker` & `manual` anchors):** Tom's Hardware, PCPartPicker, Notebookcheck, RamRadar, Newegg, DropReference (`n=10`).

*Curated by Ryan H. ([@ryanh_notes](https://x.com/ryanh_notes)). Informational and empirical research purposes only — **not investment advice**.*
