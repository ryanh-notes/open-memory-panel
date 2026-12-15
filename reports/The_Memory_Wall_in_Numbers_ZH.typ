// 数字中的「存储墙」（1957–2026）— 中文机构版深度研究报告 (v1.2.0)
// Compile: ~/.local/bin/typst compile The_Memory_Wall_in_Numbers_ZH.typ The_Memory_Wall_in_Numbers_ZH.pdf
#import "verified_vars.typ": *

#set document(
  title: "数字中的「存储墙」：70年存储通缩律为何在2025–2026年彻底反转？",
  author: "Ryan H. (@ryanh_notes)",
)
#set page(
  paper: "a4",
  margin: (top: 1.45cm, bottom: 1.45cm, left: 1.6cm, right: 1.6cm),
  header: context {
    if counter(page).get().first() > 1 [
      #set text(font: "PingFang SC", size: 7.4pt, fill: rgb("#64748b"))
      数字中的「存储墙」（1957–2026） #h(1fr) Open Memory Price Panel · #v_version
      #v(-4pt)
      #line(length: 100%, stroke: 0.4pt + rgb("#cbd5e1"))
    ]
  },
  footer: context {
    set text(font: "PingFang SC", size: 7.4pt, fill: rgb("#64748b"))
    line(length: 100%, stroke: 0.4pt + rgb("#cbd5e1"))
    v(-3pt)
    [Ryan H. (\@ryanh_notes) · 独立开源数据研究 · 非投资建议 #h(1fr) 第 #counter(page).display("1 / 1", both: true) 页]
  },
)
#set text(font: ("Georgia", "Songti SC"), size: 8.8pt, fill: rgb("#18181b"), lang: "zh")
#set par(justify: true, leading: 0.62em, spacing: 0.80em)

#show heading: set text(font: "PingFang SC", weight: "bold")
#show heading.where(level: 1): it => block(above: 11pt, below: 5pt, sticky: true)[
  #set text(size: 11.6pt, fill: rgb("#3b3b8f"))
  #it
  #v(-5pt)
  #line(length: 100%, stroke: 0.6pt + rgb("#e2e8f0"))
]

#let keybox(title: "核心结论", body) = block(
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

#let warnbox(title: "审计边界提示", body) = block(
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
  #text(font: "PingFang SC", size: 6.9pt, weight: "bold", fill: rgb("#64748b"))[#label]
  #v(1.5pt)
  #text(font: "Georgia", size: 11.2pt, weight: "bold", fill: rgb("#18181b"))[#val]
  #v(1.5pt)
  #text(font: "PingFang SC", size: 6.9pt, fill: rgb("#475569"))[#sub]
]

// ==================== 报头 ====================
#block(width: 100%, below: 6pt)[
  #text(font: "PingFang SC", size: 7.8pt, weight: "bold", fill: rgb("#3b3b8f"), tracking: 0.06em)[
    OPEN MEMORY PRICE PANEL · 独立开源量化基本面研究报告 · #v_version
  ]
  #v(2.5pt)
  #text(font: "PingFang SC", size: 18.2pt, weight: "bold", fill: rgb("#18181b"))[
    数字中的「存储墙」：70 年存储通缩律为何在 2025–2026 年彻底反转？
  ]
  #v(2.5pt)
  #text(size: 9.0pt, fill: rgb("#475569"))[
    基于开源可审计 #v_rows 条实证面板（#v_span，更新至 2026 年 12 月 15 日）的深度拆解——横跨 DRAM、NAND、HBM 与 AI 加速器 BoM。本文全部指标与图表由 Python 零硬编码自动编译。
  ]
  #v(3.5pt)
  #text(font: "PingFang SC", size: 7.8pt, fill: rgb("#64748b"))[
    *作者：* Ryan H. (`@ryanh_notes`) #h(1.2em) *更新：* 2026 年 12 月 15 日 #h(1.2em) *复现管线：* `audit_and_build.py` + `generate_report_assets.py`
  ]
  #v(2.5pt)
  #line(length: 100%, stroke: 1.4pt + rgb("#18181b"))
]

// ==================== KPI 卡片 ====================
#grid(
  columns: (1fr, 1fr, 1fr, 1fr),
  gutter: 7pt,
  kpicard(rgb("#3b3b8f"), "DRAM 价格减半周期", [#v_era1_half 年 → #v_era2_half 年], [第一时代（#v_era1_defl/年）至第二时代放缓 #v_era2_slow_mult（#v_era2_defl/年）]),
  kpicard(rgb("#b91c1c"), "DDR5 2026.12 零售基准", [#v_dec_ddr5_ret/GB], [较第二时代趋势（#v_era2_pred_dec26）高 #v_dec_ddr5_trend；16GB 现货 #v_dec_ddr5_spot]),
  kpicard(rgb("#b5651d"), "HBM4 Q4 首批合约估算", [>#v_dec_hbm4_gb/GB], [8Gbps：#v_dec_hbm4_tb_j8/TBps · Rubin 10–11Gbps：#v_dec_hbm4_rubin_lo–#v_dec_hbm4_rubin_hi]),
  kpicard(rgb("#2f6b3a"), "HBM 占 AI 加速器 BoM", [#v_bom_hbm_l], [较 24Q1（#v_bom_hbm_f）单调攀升；达逻辑芯片支出的 #v_bom_ratio]),
)

#v(3pt)

#keybox(title: "核心论点（结论先行）")[
  过去半个多世纪，计算硬件默认存储自带通缩红利：DRAM 单位成本累计暴跌 *#v_orders_drop 个数量级*（1957 年 #v_first_usd_gb/GB → #v_trough_ym 低点 #v_mc_trough/GB）。通过对 7 个公开源共 #v_rows 条记录的可复现审计，我们发现这一通缩律经历了*两段式断裂*：2012 年后平面微缩速度放缓 #v_era2_slow_mult（第二时代），随后 2025–2026 年 AI 对 HBM 的晶圆挤出将 DRAM 推入通胀反转（第三时代）。至 2026 年 12 月，存储内部剧烈分化：零售 DDR5 坚守 *#v_dec_ddr5_ret/GB*（Era II 趋势的 *#v_dec_ddr5_trend*），但 `512Gb TLC NAND` 晶圆现货单周暴跌 *#v_dec_nand_wow*。与此同时，HBM 占 AI 加速器核心部件 BoM 达 *#v_bom_hbm_l*（逻辑芯片的 *#v_bom_ratio*），与 GPU 龙头的高毛利共同主导 AI 基础设施的价值分配。
]

= 1. 存储经济学的三个时代（1957–2026）

直接用 1957–2024 全样本单一直线回归（$R^2 =$ #v_full_r2，年通缩 #v_full_defl）外推今天的价格，会掩盖早在生成式 AI 爆发前十年就已发生的物理微缩拐点。将 McCallum 历史序列切分为严格*互斥*的制程代际，呈现三个清晰时代：

#figure(
  image("figures/fig1_three_eras.svg", width: 92%),
  caption: [存储经济学的三个时代（1957–2026，对数坐标）。由 `panel_clean.json`（$n =$ #v_rows，互斥分段）直接编译。],
)

*第一时代 — 黄金平面微缩期（1975–2012，$n =$ #v_era1_n）：* 集成电路 DRAM 年均通缩 *#v_era1_defl/年*，每 *#v_era1_half 年* 腰斩（$R^2 =$ #v_era1_r2），周期缺货皆为短暂均值回归。

*第二时代 — 物理微缩放缓墙（2013–2024 互斥区间，$n =$ #v_era2_n）：* 进入 20nm 以下后，高深宽比电容与多重曝光/EUV 使通缩骤降至 *#v_era2_defl/年*，减半周期拉长 *#v_era2_slow_mult* 至 *#v_era2_half 年*（$R^2 =$ #v_era2_r2）。按该对数中位数趋势外推，2026 年 7 月理论均衡价为 *#v_era2_pred_jul26/GB*、12 月为 *#v_era2_pred_dec26/GB*。

*第三时代 — AI 存储墙反转（2025–2026）：* 对照上述保守基线，DDR5 于 2026 年 3 月冲至 *#v_ddr5_peak/GB*（3 月趋势线的 *#v_ddr5_peak_vs_trend*），至 2026 年 12 月仍高居 *#v_dec_ddr5_ret/GB*（12 月趋势线的 *#v_dec_ddr5_trend*）。

= 2. 2026 年 12 月大分化：DRAM 晶圆挤出 vs. NAND 率先破位

AI 加速器传导至通用 DRAM 的核心路径是*晶圆产能挤出*：同等比特容量的 HBM3e 消耗约 2–3 倍于 DDR5 的 DRAM 晶圆，直接抽干传统 DDR4/DDR5 供给。需要严格区分的是，*NAND 闪存拥有物理独立的晶圆产线*：2025–2026 年 NAND 上涨源于原厂主动减产控产叠加 AI 企业级 SSD/QLC 需求，这正是二者在 2026 年 12 月骤然分化的底层原因。

#figure(
  image("figures/fig2_retail_shock_ddr3.svg", width: 98%),
  caption: [Keepa 月度零售价（截至 2026.07）叠加 2026.12 独立零售、模组现货与 NAND 晶圆现货基准。],
)

- *DDR5：* 从 *#v_ddr5_trough/GB*（24.12）冲至 *#v_ddr5_peak/GB*（26.03，*#v_ddr5_peak_mult*），2026.12 零售基准仍坚守 *#v_dec_ddr5_ret/GB*（16GB 模组现货 *#v_dec_ddr5_spot/GB*）。*平衡提示：* `DDR5 16Gb` 裸片现货已从 10 月末高点回调 `−10.6%`，但零售与 OEM 合约通常滞后 1–2 个季度。
- *DDR4：* 从 *#v_ddr4_sep25/GB*（25.09）升至 *#v_ddr4_jun26/GB*（26.06，`n=`#v_ddr4_jun26_n），12 月零售均价维持 *#v_dec_ddr4_ret/GB*（注：7 月 Keepa `$8.41` 仅剩 `n=`#v_ddr4_latest_n 低样本）。
- *NAND（12 月率先出现裂缝）：* 2TB NVMe SSD 零售底价在 12 月守住 *#v_dec_nand_ret/GB*（印证 7 月 *#v_nand_latest/GB*），但*上游 `512Gb TLC` 晶圆现货单周暴跌 #v_dec_nand_wow*（*#v_dec_nand_w1* → *#v_dec_nand_w2/GB*，11.30 → 12.07，TrendForce），且 2027Q1 合约预期转为持平至下跌（`0%` 至 `−5%` QoQ）。企业级 TLC 晶圆现货高于零售底价，源于零售端含 QLC 占比与库存滞后。

#warnbox(title: "审计发现 — DDR3 替代偏差与零售/合约口径差异")[
  24 个月中有 *#v_ddr3_switch_n 个月*（含 26.01–07）`DRAM cheapest` 自动切至老旧 *DDR3*（*#v_ddr3_jul26/GB*），掩盖了 DDR4/DDR5 真实涨幅。同时零售/现货振幅远大于决定原厂利润的 OEM 季度合约价，分析时切忌混用。
]

= 3. HBM 代际定价：为什么 HBM4 的速度口径至关重要

同时追踪 *HBM \$/GB* 与 *HBM \$/TBps* 可见：2021–2025 年间容量（`$6 → $18/GB`，*#v_hbm_gb_mult*）与带宽单价（*#v_hbm_tb_first → #v_hbm_tb_peak/TBps*，*#v_hbm_tb_pct*）双双走高。但评估 HBM4 时必须对齐速度口径：

#figure(
  image("figures/fig3_hbm_inversion.svg", width: 97%),
  caption: [HBM 代际容量单价（\$/GB）与带宽单价（\$/TBps），并列展示 HBM4 的 JEDEC 8Gbps 与 Rubin 级 10–11Gbps 速度口径。],
)

- *按 JEDEC 8Gbps 基础规格（2.0 TB/s）：* TrendForce Q4 '26 HBM4 首批合约估算（*>#v_dec_hbm4_gb/GB*，36GB 12-Hi 堆栈约 `$550–$600`）折算为 *#v_dec_hbm4_tb_j8/TBps*——较峰值回落 *#v_dec_hbm4_vs_peak*，但仍较 2021 年贵 `+41%`。
- *按 Rubin 级 10–11Gbps 实际出货速率（2.56–2.82 TB/s）：* 同一堆栈折算为 *#v_dec_hbm4_rubin_lo–#v_dec_hbm4_rubin_hi/TBps*，已基本回到 2021 年 `$209/TBps` 水平。换言之，*HBM 带宽通缩仅在顶级高速档位才刚开始缓慢重启。*

= 4. 存储吞噬 AI 加速器 BoM（以及价值分配的真实边界）

Epoch AI 覆盖四大设计商（Nvidia、AMD、Google、Amazon）的产量加权 BoM 面板（最新公开至 2025Q4）显示，季度核心部件支出扩张 *#v_bom_tot_mult*（*#v_bom_tot_f → #v_bom_tot_l*）：

#figure(
  image("figures/fig4_bom_takeover.svg", width: 97%),
  caption: [四大设计商 AI 加速器核心部件 BoM 占比（%）与季度支出（\$B）（Epoch AI，2024Q1–2025Q4）。],
)

- *BoM 单调迁移：* HBM 占比由 *#v_bom_hbm_f* 升至 *#v_bom_hbm_l*（单季 *#v_bom_hbm_spend_l*，*#v_bom_hbm_spend_mult* 扩张主要受放量叠加涨价驱动），已是逻辑芯片（*#v_bom_log_l*，*#v_bom_log_spend_l*）的 *#v_bom_ratio*；HBM + 先进封装（*#v_bom_pkg_l*）合计占 *#v_bom_hbm_pkg_l*。
- *价值分配辨析：* 部件 BoM 仅占 AI 加速器整卡售价约 15–20%；Nvidia 在 HBM 涨价潮中仍守住 73–75% 毛利率，证明定价权仍高度集中于 GPU 龙头。但在*物理供应链内部*，边际成本与产能瓶颈已被 HBM 与 CoWoS 封装牢牢主导。

= 5. 可复现审计协议与五大方法论边界

本文全部基准由 `python3 scripts/audit_and_build.py` 自动校验（*#v_rows* 行、`0` 重复主键、`0` 非正值；Epoch AI BoM 占比和最大误差 *#v_bom_sum_err*，金额对账误差 *#v_bom_recon_err*）：

#block(breakable: false, width: 100%)[
  #table(
    columns: (24%, 76%),
    inset: 5pt,
    stroke: 0.5pt + rgb("#cbd5e1"),
    fill: (_, y) => if y == 0 { rgb("#f1f5f9") } else { none },
    table.header([*审计边界项*], [*实证细节与防误用规范*]),
    [1. DDR3 篮子切换], [24 个月中有 #v_ddr3_switch_n 个月（26.01–07）`DRAM cheapest` 切至 DDR3（#v_ddr3_jul26/GB），必须按代际分层。],
    [2. 数据源口径接缝], [McCallum 止于 24.07（#v_seam_mc/GB）vs Keepa 24.08（#v_seam_k1 → #v_seam_k2）。26.12 基准与 Keepa 分列不同序列。],
    [3. 低样本月份提示], [Keepa 26.07 DDR4（#v_ddr4_latest/GB）样本仅 `n=`#v_ddr4_latest_n（26.06：#v_ddr4_jun26，`n=`#v_ddr4_jun26_n）；26.07 NAND 样本 `n=`#v_nand_latest_n（中位数 `n=`#v_nand_med_n）。],
    [4. 零售/现货 vs 合约], [零售追踪与晶圆现货波动大于 OEM 季度合约价；Epoch AI BoM 最新公开季度止于 2025Q4。],
    [5. 预测值与多量纲], [被替代的 Q3 '26 HBM4 预测行（#v_hbm_gb_proj/GB、#v_hbm_tb_proj/TBps）标记为 `projected` 并排除出实测柱；#v_rows 行含 4 类 `metric`，聚合前必先过滤。],
  )
]

= 6. 2027 年可证伪观察锚（什么情况下该论点失效？）

未来四个季度（2027Q1–2027Q4），若出现以下三项中的任意两项，则「结构性存储紧缺」论点被证伪：
1. *HBM4 实际出货带宽单价跌破 `$180/TBps`：* 12-Hi 良率成熟推动高速档位带宽成本显著低于 2021 年 `$209` 基线。
2. *零售 DDR5 连续两季回落至 `$3.50/GB` 以下：* 说明新建 DRAM 产能落地或云厂商 CapEx 降温终结晶圆挤出。
3. *HBM 占 BoM 见顶于 `65%` 下方：* CXL 内存池化、SRAM 推理芯片或 KV-Cache 算法压缩实现实质绕行。

#v(4pt)
#block(
  fill: rgb("#f8fafc"),
  stroke: 0.5pt + rgb("#cbd5e1"),
  inset: 7.5pt,
  radius: 3pt,
  width: 100%,
)[
  #set text(size: 7.7pt, fill: rgb("#475569"))
  *免责与开源声明：* 本报告仅供公开实证研究参考，*不构成任何投资建议*或证券买卖推荐。100% 基于公开数据源（J.C. McCallum via IA、Keepa、Epoch AI、TrendForce/DRAMeXchange、SemiAnalysis、公开零售追踪），不含任何前雇主保密资料。本地复现：`python3 scripts/audit_and_build.py && python3 scripts/generate_report_assets.py`。
]
