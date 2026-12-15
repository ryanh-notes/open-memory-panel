// The Memory Wall in Numbers (1957–2026) — Institutional Research Note (EN, v1.2.0)
// Compile: ~/.local/bin/typst compile The_Memory_Wall_in_Numbers_EN.typ The_Memory_Wall_in_Numbers_EN.pdf
#import "verified_vars.typ": *

#set document(
  title: "The Memory Wall in Numbers (1957–2026)",
  author: "Ryan H. (@ryanh_notes)",
)
#set page(
  paper: "a4",
  margin: (top: 1.45cm, bottom: 1.45cm, left: 1.6cm, right: 1.6cm),
  header: context {
    if counter(page).get().first() > 1 [
      #set text(font: "PingFang SC", size: 7.4pt, fill: rgb("#64748b"))
      The Memory Wall in Numbers (1957–2026) #h(1fr) Open Memory Price Panel · #v_version
      #v(-4pt)
      #line(length: 100%, stroke: 0.4pt + rgb("#cbd5e1"))
    ]
  },
  footer: context {
    set text(font: "PingFang SC", size: 7.4pt, fill: rgb("#64748b"))
    line(length: 100%, stroke: 0.4pt + rgb("#cbd5e1"))
    v(-3pt)
    [Ryan H. (\@ryanh_notes) · Independent Open-Data Research · Not Investment Advice #h(1fr) Page #counter(page).display("1 / 1", both: true)]
  },
)
#set text(font: ("Georgia", "Songti SC"), size: 8.75pt, fill: rgb("#18181b"), lang: "en")
#set par(justify: true, leading: 0.55em, spacing: 0.72em)

#show heading: set text(font: "PingFang SC", weight: "bold")
#show heading.where(level: 1): it => block(above: 11pt, below: 5pt, sticky: true)[
  #set text(size: 11.8pt, fill: rgb("#3b3b8f"))
  #it
  #v(-5pt)
  #line(length: 100%, stroke: 0.6pt + rgb("#e2e8f0"))
]

#let keybox(title: "Key Takeaway", body) = block(
  breakable: false,
  fill: rgb("#f3f8f4"),
  stroke: (left: 3.5pt + rgb("#2f6b3a")),
  inset: (x: 9pt, y: 6.5pt),
  radius: 3pt,
  width: 100%,
)[
  #text(font: "PingFang SC", size: 8.3pt, weight: "bold", fill: rgb("#2f6b3a"))[#title]
  #v(2pt)
  #set text(size: 8.45pt)
  #body
]

#let warnbox(title: "Audit Caveat", body) = block(
  breakable: false,
  fill: rgb("#fbf5ee"),
  stroke: (left: 3.5pt + rgb("#b5651d")),
  inset: (x: 9pt, y: 6.5pt),
  radius: 3pt,
  width: 100%,
)[
  #text(font: "PingFang SC", size: 8.3pt, weight: "bold", fill: rgb("#b5651d"))[#title]
  #v(2pt)
  #set text(size: 8.45pt)
  #body
]

#let kpicard(accent, label, val, sub) = block(
  fill: rgb("#fafaf9"),
  stroke: (top: 2.5pt + accent, rest: 0.5pt + rgb("#e2e8f0")),
  inset: (x: 7pt, y: 5.5pt),
  radius: 3pt,
  width: 100%,
  height: 64pt,
)[
  #text(font: "PingFang SC", size: 6.7pt, weight: "bold", fill: rgb("#64748b"))[#upper(label)]
  #v(1.5pt)
  #text(font: "Georgia", size: 11.2pt, weight: "bold", fill: rgb("#18181b"))[#val]
  #v(1.5pt)
  #text(font: "PingFang SC", size: 6.9pt, fill: rgb("#475569"))[#sub]
]

// ==================== MASTHEAD ====================
#block(width: 100%, below: 6pt)[
  #text(font: "PingFang SC", size: 7.8pt, weight: "bold", fill: rgb("#3b3b8f"), tracking: 0.08em)[
    OPEN MEMORY PRICE PANEL · INDEPENDENT QUANTAMENTAL RESEARCH NOTE · #v_version
  ]
  #v(2.5pt)
  #text(font: "Georgia", size: 18.5pt, weight: "bold", fill: rgb("#18181b"))[
    The Memory Wall in Numbers: Why 70 Years of Memory Deflation Broke in 2025–2026
  ]
  #v(2.5pt)
  #text(size: 9.0pt, fill: rgb("#475569"))[
    Empirical evidence from an open, audited #{v_rows}-record panel (#v_span, updated Dec 15, 2026) spanning DRAM, NAND, HBM, and AI accelerator BoM economics. All KPIs and figures compile directly from raw public CSVs via Python.
  ]
  #v(3.5pt)
  #text(font: "PingFang SC", size: 7.8pt, fill: rgb("#64748b"))[
    *Author:* Ryan H. (`@ryanh_notes`) #h(1.2em) *Updated:* Dec 15, 2026 #h(1.2em) *Pipeline:* `audit_and_build.py` + `generate_report_assets.py`
  ]
  #v(2.5pt)
  #line(length: 100%, stroke: 1.4pt + rgb("#18181b"))
]

// ==================== KPI STRIP ====================
#grid(
  columns: (1fr, 1fr, 1fr, 1fr),
  gutter: 7pt,
  kpicard(rgb("#3b3b8f"), "DRAM Halving Time", [#v_era1_half y → #v_era2_half y], [Era I (#v_era1_defl/yr) slowed #v_era2_slow_mult in Era II (#v_era2_defl/yr)]),
  kpicard(rgb("#b91c1c"), "DDR5 Dec '26 Retail", [#v_dec_ddr5_ret/GB], [#v_dec_ddr5_trend Era II trend (#v_era2_pred_dec26); 16GB spot #v_dec_ddr5_spot/GB]),
  kpicard(rgb("#b5651d"), "HBM4 Q4 '26 Contract", [>#v_dec_hbm4_gb/GB], [8Gbps: #v_dec_hbm4_tb_j8/TBps · Rubin 10–11Gbps: #v_dec_hbm4_rubin_lo–#v_dec_hbm4_rubin_hi]),
  kpicard(rgb("#2f6b3a"), "HBM Share of AI BoM", [#v_bom_hbm_l], [Up from #v_bom_hbm_f (24Q1); #v_bom_ratio Logic silicon spend]),
)

#v(3pt)

#keybox(title: "Executive Thesis — Conclusion First")[
  For decades, computing treated memory as automatic deflation: DRAM fell *#v_orders_drop orders of magnitude* from #v_first_usd_gb/GB (1957) to #v_mc_trough/GB (#v_trough_ym). Auditing #v_rows public observations across seven sources shows this regime broke in *two distinct stages*: physical planar scaling slowed #v_era2_slow_mult after 2012 (Era II), and AI accelerator HBM demand cannibalized DRAM wafers in 2025–2026 (Era III). In Dec 2026, a sharp split opened: retail DDR5 holds *#v_dec_ddr5_ret/GB* (*#v_dec_ddr5_trend* Era II trend), while raw `512Gb TLC NAND` wafer spot plunged *#v_dec_nand_wow* in one week. Meanwhile, HBM reached *#v_bom_hbm_l* of AI accelerator component BoM (*#v_bom_ratio* logic silicon), sharing AI infrastructure value capture alongside GPU vendors' gross margins.
]

= 1. Three Eras of Memory Economics (1957–2026)

Comparing 2026 memory prices against a single 70-year log-linear straight line ($R^2 =$ #v_full_r2, #v_full_defl/yr across 1957–2024 McCallum DRAM) hides a physical break that arrived a decade before generative AI. Splitting the McCallum series into strictly *disjoint* lithography regimes reveals three eras:

#figure(
  image("figures/fig1_three_eras.svg", width: 92%),
  caption: [Three Eras of Memory Economics (1957–2026). Compiled from `panel_clean.json` ($n =$ #v_rows, disjoint Era I/II splits).],
)

*Era I — Golden Planar Scaling (1975–2012, $n =$ #v_era1_n):* Following the shift from core memory to IC DRAM, unit cost fell *#v_era1_defl/yr*, halving every *#v_era1_half years* ($R^2 =$ #v_era1_r2). Shortages were brief blips around a steep downward line.

*Era II — The Scaling Slowdown Wall (2013–2024, disjoint, $n =$ #v_era2_n):* Below 20nm, high-aspect-ratio capacitors, multi-patterning, and EUV cut annual deflation to *#v_era2_defl/yr*, stretching halving time *#v_era2_slow_mult* to *#v_era2_half years* ($R^2 =$ #v_era2_r2). Extrapolating this log-linear median trendline implies equilibrium retail DRAM of *#v_era2_pred_jul26/GB* in Jul 2026 and *#v_era2_pred_dec26/GB* in Dec 2026.

*Era III — The AI Memory Wall Inversion (2025–2026):* Against that slowed baseline, retail DDR5 hit a Mar 2026 peak of *#v_ddr5_peak/GB* (*#v_ddr5_peak_vs_trend* Mar '26 trend) and held *#v_dec_ddr5_ret/GB* in Dec 2026 (*#v_dec_ddr5_trend* Dec '26 trend).

= 2. Dec 2026 Divergence: DRAM Wafer Burn vs. NAND's First Crack

The transmission mechanism from AI accelerators to commodity DRAM is *wafer-capacity cannibalization*: HBM3e consumes roughly 2x–3x more DRAM wafer starts per bit than DDR5 due to TSV overhead, 1024-bit I/O, and 8–12-Hi stack yield loss, pulling cleanroom capacity away from DDR4 and DDR5. *NAND flash runs in separate fabs*: its 2025–2026 rally stemmed instead from supplier capex/utilization cuts colliding with AI enterprise-SSD and QLC demand — which explains why DRAM and NAND just decoupled sharply in December 2026.

#figure(
  image("figures/fig2_retail_shock_ddr3.svg", width: 98%),
  caption: [Monthly Keepa retail USD/GB (through Jul '26) plus independent Dec '26 retail, module spot, and NAND wafer spot benchmarks.],
)

- *DDR5:* Rose from *#v_ddr5_trough/GB* (Dec '24) to *#v_ddr5_peak/GB* (Mar '26, *#v_ddr5_peak_mult*), holding *#v_dec_ddr5_ret/GB* in Dec '26 retail trackers (DRAMeXchange 16GB module spot *#v_dec_ddr5_spot/GB*). *Nuance:* bare `DDR5 16Gb` chip spot already pulled back `−10.6%` off late-Oct highs on year-end trader destocking, though retail and OEM contracts lag by 1–2 quarters.
- *DDR4:* Surged from *#v_ddr4_sep25/GB* (Sep '25) to *#v_ddr4_jun26/GB* (Jun '26, `n=`#v_ddr4_jun26_n) and held *#v_dec_ddr4_ret/GB* in Dec '26 retail averages as legacy EOL exits pinched supply (note Jul '26 Keepa `$8.41` rests on thin `n=`#v_ddr4_latest_n listings).
- *NAND — First Crack in Dec '26:* Consumer 2TB NVMe SSD floors held *#v_dec_nand_ret/GB* in Dec '26 (confirming Jul '26 Keepa *#v_nand_latest/GB*), *yet raw `512Gb TLC` wafer spot plunged #v_dec_nand_wow in one week* (*#v_dec_nand_w1* → *#v_dec_nand_w2/GB*, Nov 30 → Dec 7, TrendForce) as TrendForce Q1 '27 NAND contract forecasts turned flat-to-down (`0%` to `−5%` QoQ). Raw enterprise TLC wafer spot sits above retail 2TB SSD floors due to QLC mix and lagged retail clearance inventory.

#warnbox(title: "Audit Catch — DDR3 Substitution Bias & Retail vs. Contract Lag")[
  In *#v_ddr3_switch_n of 24* Keepa DRAM months (every month Jan–Jul '26), `DRAM cheapest (Keepa)` defaulted to legacy *DDR3* (*#v_ddr3_jul26/GB*), masking mainstream DDR4/DDR5 inflation. Equally important: retail/spot prints exhibit wider amplitude than OEM quarterly contracts that drive supplier earnings — always separate channels.
]

= 3. HBM Pricing Across Generations: Why Speed Basis Matters on HBM4

Testing both *HBM \$/GB* and *HBM \$/TBps* reveals a critical nuance: through 2021–2025, *both* capacity (`$6 → $18/GB`, *#v_hbm_gb_mult*) and bandwidth cost (*#v_hbm_tb_first → #v_hbm_tb_peak/TBps*, *#v_hbm_tb_pct*) rose sharply as TSV stacking and CoWoS bottlenecks escalated. However, comparing HBM4 fairly requires matching speed standards:

#figure(
  image("figures/fig3_hbm_inversion.svg", width: 97%),
  caption: [HBM capacity (\$/GB) and bandwidth (\$/TBps) pricing across generations, explicitly comparing HBM4 JEDEC 8Gbps vs. Rubin 10–11Gbps speeds.],
)

- *At JEDEC 8Gbps base speed (2.0 TB/s per stack):* TrendForce Q4 '26 HBM4 initial contract estimates (*>#v_dec_hbm4_gb/GB*, ~`$550–$600` per 36GB 12-Hi stack) imply *#v_dec_hbm4_tb_j8/TBps* — down *#v_dec_hbm4_vs_peak* from HBM3e's peak, yet still `+41%` above 2021.
- *At Rubin-class 10–11Gbps shipping speeds (2.56–2.82 TB/s per stack):* The exact same stack implies *#v_dec_hbm4_rubin_lo–#v_dec_hbm4_rubin_hi/TBps* — essentially returning to 2021's `$209/TBps` baseline. Thus, *bandwidth deflation is resuming, slowly, and only at top-bin shipping speeds.*

= 4. Memory Ate the AI Accelerator BoM (And What It Means for Value Capture)

In Epoch AI's production-volume-weighted accelerator BoM panel across Nvidia, AMD, Google, and Amazon (latest available quarterly series: 2024Q1–2025Q4), quarterly component spend expanded *#v_bom_tot_mult* (*#v_bom_tot_f → #v_bom_tot_l*):

#figure(
  image("figures/fig4_bom_takeover.svg", width: 97%),
  caption: [AI Accelerator component BoM share (%) and quarterly spend (\$B) across Nvidia, AMD, Google, and Amazon (Epoch AI, 2024Q1–2025Q4).],
)

- *Monotonic BoM shift:* HBM climbed from *#v_bom_hbm_f* to *#v_bom_hbm_l* (*#v_bom_hbm_spend_l/qtr*, up *#v_bom_hbm_spend_mult* largely on unit volume plus higher \$/GB), reaching *#v_bom_ratio* logic silicon (*#v_bom_log_l*, *#v_bom_log_spend_l/qtr*). HBM + Advanced Packaging (*#v_bom_pkg_l*) = *#v_bom_hbm_pkg_l* of component BoM.
- *Value-capture nuance:* Component BoM represents only ~15–20% of an AI accelerator's selling price. Nvidia sustaining mid-70% gross margins throughout the HBM ramp proves pricing power still sits heavily with the GPU designer — yet within the *physical hardware supply chain*, marginal cost and capacity constraints are dominated by HBM and TSMC CoWoS packaging rather than pure logic die shrinks.

= 5. Reproducible Audit Protocol & Five Methodological Guardrails

Every benchmark above is verified by `python3 scripts/audit_and_build.py` (*#v_rows* rows, `0` duplicate keys, `0` non-positive values; Epoch AI BoM share sum max error *#v_bom_sum_err*, spend recon error *#v_bom_recon_err*):

#block(breakable: false, width: 100%)[
  #table(
    columns: (24%, 76%),
    inset: 5pt,
    stroke: 0.5pt + rgb("#cbd5e1"),
    fill: (_, y) => if y == 0 { rgb("#f1f5f9") } else { none },
    table.header([*Audited Edge Case*], [*Empirical Detail & Analytical Guardrail*]),
    [1. DDR3 Basket Switch], [In #v_ddr3_switch_n of 24 Keepa months (Jan–Jul '26), `DRAM cheapest` tracked DDR3 (#v_ddr3_jul26/GB). Always stratify by DDR generation.],
    [2. Source Seams], [McCallum ends Jul '24 (#v_seam_mc/GB) vs Keepa Aug '24 (#v_seam_k1 → #v_seam_k2 Sep '24). Dec '26 retail/spot benchmarks are kept in distinct series from Keepa.],
    [3. Low-Sample Prints], [Keepa Jul '26 DDR4 (#v_ddr4_latest/GB) has `n=`#v_ddr4_latest_n (Jun '26: #v_ddr4_jun26, `n=`#v_ddr4_jun26_n); Jul '26 NAND (#v_nand_latest/GB) has `n=`#v_nand_latest_n (median `n=`#v_nand_med_n). Dec '26 trackers corroborate both.],
    [4. Retail/Spot vs Contract], [Keepa/retail trackers and wafer spot show wider amplitude than OEM quarterly contracts. Epoch AI BoM stops at 25Q4 (latest public release).],
    [5. Projected & Multi-Metric], [Superseded Q3 '26 HBM4 rows (#v_hbm_gb_proj/GB, #v_hbm_tb_proj/TBps) remain tagged `projected` and excluded from active bars. Filter on `metric` (`4` units across #v_rows rows) before aggregating.],
  )
]

= 6. Falsifiable Signposts for 2027 (What Would Break This Thesis?)

Three observable conditions across 2027Q1–2027Q4 would refute structural memory scarcity and confirm reversion to classic deflation:
1. *HBM4 Shipping Bandwidth Deflation (`$/TBps < $180`):* Mature 12-Hi HBM4 yields pushing *shipping-speed* bandwidth cost decisively below `$180/TBps` (under 2021's `$209` baseline).
2. *Retail DDR5 Mean-Reversion (`< $3.50/GB` for two quarters):* Indicating greenfield DRAM wafers or cooling CapEx ended wafer burn.
3. *HBM BoM Share Peaks Below `65%`:* Via CXL memory pooling, SRAM-heavy inference chips, or algorithmic KV-cache compression.

#v(4pt)
#block(
  fill: rgb("#f8fafc"),
  stroke: 0.5pt + rgb("#cbd5e1"),
  inset: 7.5pt,
  radius: 3pt,
  width: 100%,
)[
  #set text(size: 7.7pt, fill: rgb("#475569"))
  *Disclaimer & Open-Data Provenance:* Provided strictly for informational and empirical research purposes; *not investment advice* or a recommendation to buy/sell any security. Compiled 100% from public sources (J.C. McCallum via IA, Keepa, Epoch AI, TrendForce/DRAMeXchange, SemiAnalysis, public retail trackers); zero confidential employer data. Reproduce locally: `python3 scripts/audit_and_build.py && python3 scripts/generate_report_assets.py`.
]
