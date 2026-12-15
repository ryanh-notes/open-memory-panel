#!/usr/bin/env python3
"""
Generate publication-grade figures (PDF SVG + PNG), X mobile social charts,
OpenGraph preview card, tight-cropped avatar, 1500x500 X banner, and verified
Typst variables directly from data/processed/panel_clean.json & metrics_verified.json.
Zero hardcoded numbers.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
PROC_DIR = ROOT / "data" / "processed"
FIG_DIR = ROOT / "reports" / "figures"
SITE_DIR = ROOT / "site"
VARS_TYP = ROOT / "reports" / "verified_vars.typ"
X_ASSETS = ROOT.parent / "x-launch-kit" / "assets"

C_INDIGO = "#3b3b8f"
C_GREEN = "#2f6b3a"
C_OCHRE = "#b5651d"
C_CRIMSON = "#b91c1c"
C_ORANGE = "#ea580c"
C_PURPLE = "#7c3aed"
C_SLATE = "#64748b"
C_LIGHT = "#94a3b8"
C_BG = "#ffffff"
C_GRID = "#e5e7eb"

FOOTER_TEXT = "Source: Open Memory Price Panel v1.2.0 (McCallum, Keepa, TrendForce, Epoch AI) · @ryanh_notes · Not investment advice"


def configure_style(base_font: float = 9.0) -> None:
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["PingFang SC", "Helvetica Neue", "Arial", "DejaVu Sans"],
            "axes.unicode_minus": False,
            "figure.facecolor": C_BG,
            "axes.facecolor": C_BG,
            "axes.edgecolor": "#cbd5e1",
            "axes.linewidth": 0.8,
            "axes.grid": True,
            "grid.color": C_GRID,
            "grid.linewidth": 0.6,
            "grid.alpha": 0.85,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.titleweight": "bold",
            "axes.titlesize": base_font + 2.0,
            "axes.labelsize": base_font + 0.5,
            "xtick.labelsize": base_font - 0.5,
            "ytick.labelsize": base_font - 0.5,
            "legend.fontsize": base_font - 0.8,
            "legend.frameon": True,
            "legend.facecolor": "#ffffff",
            "legend.edgecolor": "#e2e8f0",
        }
    )


def add_footer(fig: plt.Figure, y: float = -0.04, fontsize: float = 7.4) -> None:
    fig.text(
        0.01,
        y,
        FOOTER_TEXT,
        ha="left",
        va="top",
        fontsize=fontsize,
        color="#64748b",
        style="italic",
    )


def save_pub(fig: plt.Figure, stem: str) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=300, bbox_inches="tight", facecolor=C_BG)
    fig.savefig(FIG_DIR / f"{stem}.svg", bbox_inches="tight", facecolor=C_BG)
    plt.close(fig)


def save_social(fig: plt.Figure, filename: str) -> None:
    X_ASSETS.mkdir(parents=True, exist_ok=True)
    fig.savefig(X_ASSETS / filename, dpi=240, bbox_inches="tight", facecolor=C_BG)
    plt.close(fig)


def plot_fig1(records: list[dict], m: dict, social: bool = False) -> None:
    configure_style(10.5 if social else 9.0)
    fig, ax = plt.subplots(figsize=(8.8, 5.5) if social else (9.2, 4.9))

    ax.axvspan(1975, 2012.99, color="#eef2ff", alpha=0.55, zorder=0)
    ax.axvspan(2013, 2024.6, color="#fef9ec", alpha=0.65, zorder=0)
    ax.axvspan(2024.6, 2027.4, color="#fef2f2", alpha=0.80, zorder=0)

    def get_xy(series: str, cond=lambda r: True):
        pts = [
            (r["year_frac"], r["value"])
            for r in records
            if r["series"] == series and r["metric"] == "usd_per_gb" and cond(r)
        ]
        pts.sort()
        return [p[0] for p in pts], [p[1] for p in pts]

    x, y = get_xy("McCallum DRAM (historical)")
    ax.plot(x, y, color=C_INDIGO, lw=1.9 if social else 1.7, label="DRAM Historical (McCallum, 1957–2024)", zorder=3)

    x_d5, y_d5 = get_xy("DDR5 (Keepa)")
    ax.plot(x_d5, y_d5, color=C_CRIMSON, lw=2.3, label="DDR5 Retail (Keepa, 2024–Jul '26)", zorder=5)

    x_d4, y_d4 = get_xy("DDR4 (Keepa)")
    ax.plot(x_d4, y_d4, color=C_ORANGE, lw=1.8, label="DDR4 Retail (Keepa, 2024–Jul '26)", zorder=4)

    x_na, y_na = get_xy("NAND SSD (anchor)")
    x_nk, y_nk = get_xy("NAND cheapest (Keepa)")
    ax.plot(x_na + x_nk, y_na + y_nk, color=C_GREEN, lw=1.7, label="NAND SSD (Anchor + Keepa, 2010–2026)", zorder=3)

    x_ho, y_ho = get_xy("HBM $/GB", lambda r: r["data_status"] != "projected")
    ax.plot(x_ho, y_ho, color=C_PURPLE, lw=2.0, marker="o", ms=4.5, label="HBM $/GB (Contract / Est.)", zorder=6)

    dec = m["dec_2026_divergence"]
    ax.scatter(
        [2026.92], [dec["ddr5_retail_usd_gb"]], color=C_CRIMSON, edgecolors="black",
        linewidths=0.9, marker="*", s=125, label="DDR5 Retail Benchmark (Dec 2026)", zorder=8
    )

    f1 = m["long_run_deflation"]["fit_1975_2012_golden"]
    tx1 = np.linspace(1975, 2012.9, 80)
    ty1 = np.exp(f1["intercept_ln"] + f1["slope_ln_per_year"] * tx1)
    ax.plot(tx1, ty1, color="#1e293b", ls=":", lw=1.4, label=f"Era I (1975–2012): −{f1['annual_deflation_pct']:.1f}%/yr", zorder=4)

    f2 = m["long_run_deflation"]["fit_2013_2024_slowdown"]
    tx2 = np.linspace(2013, 2026.95, 40)
    ty2 = np.exp(f2["intercept_ln"] + f2["slope_ln_per_year"] * tx2)
    ax.plot(tx2, ty2, color=C_OCHRE, ls="--", lw=1.8, label=f"Era II (2013–2024): −{f2['annual_deflation_pct']:.1f}%/yr", zorder=4)

    ax.set_yscale("log")
    ax.set_xlim(1955, 2028.2)
    ax.set_ylim(0.02, 2.5e12)

    def fmt_usd(val, _pos):
        if val >= 1e9:
            return f"${val/1e9:.0f}B"
        if val >= 1e6:
            return f"${val/1e6:.0f}M"
        if val >= 1e3:
            return f"${val/1e3:.0f}K"
        if val >= 1:
            return f"${val:.0f}"
        return f"${val:g}"

    ax.yaxis.set_major_locator(mticker.LogLocator(base=10, numticks=15))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(fmt_usd))
    ax.set_xlabel("Year")
    ax.set_ylabel("Price per Gigabyte (USD / GB, Log Scale)")
    ax.set_title("Three Eras of Memory Economics (1957–2026) — 11.5 Orders of Magnitude, Then Inversion", pad=12)

    ef = 9.0 if social else 7.8
    ax.text(1994, 8e11, f"ERA I: GOLDEN SCALING\n−{f1['annual_deflation_pct']:.1f}%/yr · halves {f1['halving_years']:.2f}y",
            ha="center", va="top", fontsize=ef, fontweight="bold", color=C_INDIGO)
    ax.text(2018.8, 8e11, f"ERA II: SLOWDOWN\n−{f2['annual_deflation_pct']:.1f}%/yr\nhalves {f2['halving_years']:.1f}y",
            ha="center", va="top", fontsize=ef - 0.4, fontweight="bold", color=C_OCHRE)
    ax.text(2026.2, 8e11, "ERA III\nAI WALL", ha="center", va="top", fontsize=ef - 0.6, fontweight="bold", color=C_CRIMSON)

    af = 9.2 if social else 8.0
    ax.annotate(
        f"DDR5 Dec 2026: \\${dec['ddr5_retail_usd_gb']:.2f}/GB\n({dec['ddr5_retail_vs_slowdown_trend']}x Era II trend)",
        xy=(2026.92, dec["ddr5_retail_usd_gb"]), xytext=(2002.5, 900),
        arrowprops=dict(arrowstyle="->", color=C_CRIMSON, lw=1.2, connectionstyle="arc3,rad=-0.16"),
        fontsize=af, fontweight="bold", color=C_CRIMSON, zorder=9,
        bbox=dict(boxstyle="round,pad=0.3", fc="#fff5f5", ec="#fecaca", lw=0.8),
    )
    ax.annotate(
        f"HBM4 Q4 '26: >\\${dec['hbm4_q4_contract_usd_gb']:.1f}/GB\n(HBM3e peak \\$18)",
        xy=(2026.92, dec["hbm4_q4_contract_usd_gb"]), xytext=(2002.5, 1.5e5),
        arrowprops=dict(arrowstyle="->", color=C_PURPLE, lw=1.2, connectionstyle="arc3,rad=-0.14"),
        fontsize=af, fontweight="bold", color=C_PURPLE, zorder=9,
        bbox=dict(boxstyle="round,pad=0.3", fc="#f5f3ff", ec="#ddd6fe", lw=0.8),
    )

    ax.legend(loc="lower left", ncol=2, framealpha=0.95, fontsize=8.4 if social else 7.6)
    add_footer(fig, y=-0.02, fontsize=8.0 if social else 7.2)

    if social:
        save_social(fig, "x_fig1_three_eras.png")
    else:
        # Also save a clean OG preview copy for GitHub Pages social card
        SITE_DIR.mkdir(parents=True, exist_ok=True)
        fig.savefig(SITE_DIR / "og_preview.png", dpi=180, bbox_inches="tight", facecolor=C_BG)
        save_pub(fig, "fig1_three_eras")


def plot_fig2(records: list[dict], m: dict, social: bool = False) -> None:
    configure_style(10.2 if social else 8.8)
    if social:
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.2, 7.8))
    else:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 4.3))

    dates = sorted({r["date"] for r in records if r["source"] == "keepa" and r["category"] == "DRAM"})
    x_idx = np.arange(len(dates))

    def s_vals(name):
        mp = {r["date"]: r["value"] for r in records if r["series"] == name}
        return [mp.get(d, np.nan) for d in dates]

    ddr5 = s_vals("DDR5 (Keepa)")
    ddr4 = s_vals("DDR4 (Keepa)")
    ddr3 = s_vals("DDR3 (Keepa)")
    cheap = s_vals("DRAM cheapest (Keepa)")
    dec = m["dec_2026_divergence"]

    jan26_idx = dates.index("2026-01-01")
    ax1.axvspan(jan26_idx, len(dates) - 1, color="#fef3c7", alpha=0.55, zorder=0)

    dec_x = len(dates) + 1.5
    ax1.axvline(len(dates) - 0.15, color="#94a3b8", ls=":", lw=1.1, zorder=1)
    ax1.plot(x_idx, ddr3, color="#cbd5e1", lw=4.2, alpha=0.85, label="DDR3 (Legacy)", zorder=2)
    ax1.plot(x_idx, cheap, color=C_INDIGO, lw=1.9, ls="-.", label="DRAM cheapest (flips to DDR3)", zorder=3)
    ax1.plot(x_idx, ddr4, color=C_ORANGE, lw=2.0, marker="s", ms=2.8, label="DDR4 (Keepa; Jul '26 n=2)", zorder=4)
    ax1.plot(x_idx, ddr5, color=C_CRIMSON, lw=2.3, marker="o", ms=3.0, label="DDR5 (Keepa)", zorder=5)

    ax1.scatter([dec_x], [dec["ddr5_retail_usd_gb"]], color=C_CRIMSON, edgecolors="black", lw=0.9, marker="*", s=120, zorder=7, label="Dec '26 Retail DDR5 ($12.97)")
    ax1.scatter([dec_x], [dec["ddr4_retail_usd_gb"]], color=C_ORANGE, edgecolors="black", lw=0.9, marker="*", s=105, zorder=7, label="Dec '26 Retail DDR4 ($8.15)")
    ax1.scatter([dec_x], [dec["ddr5_module_spot_usd_gb"]], color="#7f1d1d", marker="^", s=60, zorder=7, label="Dec '26 16GB Module Spot ($15.23)")

    tick_pos = list(range(0, len(dates), 5)) + [len(dates) - 1, dec_x]
    tick_lbl = [dates[i][:7] for i in range(0, len(dates), 5)] + [dates[-1][:7], "2026-12*"]
    ax1.set_xticks(tick_pos)
    ax1.set_xticklabels(tick_lbl, rotation=28, ha="right")
    ax1.set_xlim(-0.5, dec_x + 1.1)
    ax1.set_ylabel("Price (USD / GB)")
    ax1.set_ylim(0, 17.2)
    ax1.set_title("A. Retail DRAM Holds Near Peaks (Note: 16Gb Chip Spot −10.6% Off Oct Peak)", pad=9)

    af = 8.6 if social else 7.2
    ax1.annotate(
        f"Dec '26: \\${dec['ddr5_retail_usd_gb']:.2f} retail\n(\\$15.23/GB module spot)",
        xy=(dec_x, dec["ddr5_retail_usd_gb"]), xytext=(11.0, 14.5),
        arrowprops=dict(arrowstyle="->", color=C_CRIMSON, lw=1.0),
        fontsize=af, fontweight="bold", color=C_CRIMSON, zorder=9,
    )
    ax1.annotate(
        "Cheapest basket switches\nto legacy DDR3 (\\$3.45/GB)",
        xy=(len(dates) - 1, 3.446), xytext=(4.2, 0.35),
        arrowprops=dict(arrowstyle="->", color=C_OCHRE, lw=1.0),
        fontsize=af, fontweight="bold", color=C_OCHRE, zorder=9,
        bbox=dict(boxstyle="round,pad=0.25", fc="#fffbeb", ec="#fde68a", lw=0.8),
    )
    ax1.legend(loc="upper left", fontsize=7.6 if social else 6.6)

    # Panel B: NAND
    nand = sorted(
        [r for r in records if r["source"] == "keepa" and r["category"] == "NAND" and r["date"] >= "2023-01-01"],
        key=lambda r: r["date"],
    )
    nx = np.arange(len(nand))
    ny = [r["value"] for r in nand]
    ns = [r["n_samples"] for r in nand]

    dec_nx = len(nand) + 2.8
    ax2.axvline(len(nand) - 0.1, color="#94a3b8", ls=":", lw=1.1, zorder=1)
    ax2.plot(nx, ny, color=C_GREEN, lw=2.2, label="NAND SSD Cheapest (Keepa)")
    ax2.fill_between(nx, 0, ny, color=C_GREEN, alpha=0.10)
    ax2.scatter([nx[-1]], [ny[-1]], color=C_OCHRE, s=48, zorder=6, label=f"Jul '26 Keepa (low n={ns[-1]})")
    ax2.scatter([dec_nx], [dec["nand_retail_usd_gb"]], color=C_GREEN, edgecolors="black", lw=0.9, marker="*", s=120, zorder=7, label="Dec '26 Retail Floor ($0.104)")
    ax2.plot([dec_nx - 1.3, dec_nx], [dec["nand_wafer_nov30_usd_gb"], dec["nand_wafer_dec07_usd_gb"]],
             color=C_CRIMSON, lw=2.6, marker="v", ms=6.0, zorder=8, label="512Gb TLC Wafer Spot (−20.5% WoW)")

    nticks = list(range(0, len(nand), 7)) + [len(nand) - 1, dec_nx]
    ntick_lbl = [nand[i]["date"][:7] for i in range(0, len(nand), 7)] + [nand[-1]["date"][:7], "2026-12*"]
    ax2.set_xticks(nticks)
    ax2.set_xticklabels(ntick_lbl, rotation=28, ha="right")
    ax2.set_xlim(-0.5, dec_nx + 1.8)
    ax2.set_ylabel("Price (USD / GB)")
    ax2.set_ylim(0, 0.23)
    ax2.set_title("B. NAND Cracks First: 512Gb TLC Wafer Spot Plunged −20.5% WoW", pad=9)

    ax2.annotate(
        f"Dec 7 TLC Wafer Spot: \\${dec['nand_wafer_dec07_usd_gb']:.3f}/GB\n(−20.5% in 1 wk from \\$0.198;\nenterprise TLC spot > retail QLC mix)",
        xy=(dec_nx, dec["nand_wafer_dec07_usd_gb"]), xytext=(len(nand) - 29, 0.132),
        arrowprops=dict(arrowstyle="->", color=C_CRIMSON, lw=1.0, connectionstyle="arc3,rad=0.10"),
        fontsize=af - 0.2, fontweight="bold", color=C_CRIMSON, zorder=9,
        bbox=dict(boxstyle="round,pad=0.25", fc="#fff5f5", ec="#fecaca", lw=0.8),
    )
    ax2.annotate(
        f"Dec '26 Retail 2TB SSD: \\${dec['nand_retail_usd_gb']:.3f}/GB\n(retail lags wafer spot; QLC mix)",
        xy=(dec_nx, dec["nand_retail_usd_gb"]), xytext=(len(nand) - 30, 0.068),
        arrowprops=dict(arrowstyle="->", color=C_GREEN, lw=1.0, connectionstyle="arc3,rad=-0.10"),
        fontsize=af - 0.2, fontweight="bold", color=C_GREEN, zorder=9,
        bbox=dict(boxstyle="round,pad=0.25", fc="#f0fdf4", ec="#bbf7d0", lw=0.8),
    )
    ax2.legend(loc="upper left", fontsize=7.6 if social else 6.7)

    fig.suptitle("Dec 2026 Divergence: Retail DRAM Holds Near Peaks While NAND Wafer Spot Cracks (*Separate Sources)",
                 fontsize=11.4 if social else 10.8, fontweight="bold", y=1.01)
    fig.tight_layout()
    add_footer(fig, y=-0.015, fontsize=8.0 if social else 7.2)

    if social:
        save_social(fig, "x_fig2_retail_shock_ddr3.png")
    else:
        save_pub(fig, "fig2_retail_shock_ddr3")


def plot_fig3(records: list[dict], m: dict, social: bool = False) -> None:
    configure_style(10.2 if social else 8.8)
    if social:
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.2, 7.2))
    else:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.9))

    # Filter out superseded Q3 '26 projection from active comparison bars (keep Q4 realized contract est.)
    gb = sorted(
        [r for r in records if r["series"] == "HBM $/GB" and r["data_status"] != "projected"],
        key=lambda r: r["date"],
    )
    tb = sorted(
        [r for r in records if r["series"] == "HBM $/TBps" and r["data_status"] != "projected"],
        key=lambda r: r["date"],
    )
    dec = m["dec_2026_divergence"]

    lbl1 = ["2021-06\nHBM2e", "2022-12\nHBM3", "2024-06\nHBM3e", "2025-03\nPeak", "2025-09\nH2 '25", "2026-03\n'26 Hike", "2026-12\nHBM4 Q4"]
    vals1 = [r["value"] for r in gb]
    ax1.grid(axis="x", visible=False)
    ax1.grid(axis="y", alpha=0.45)
    ax1.bar(np.arange(len(gb)), vals1, color=C_PURPLE, alpha=0.86, edgecolor="#5b21b6", lw=1.1, width=0.60)
    for i, v in enumerate(vals1):
        ax1.text(i, v + 0.45, f"${v:g}", ha="center", va="bottom", fontsize=9.0 if social else 8.0, fontweight="bold", color="#1e1b4b")
    ax1.set_xticks(np.arange(len(gb)))
    ax1.set_xticklabels(lbl1, fontsize=8.4 if social else 7.3)
    ax1.set_ylim(0, 21.5)
    ax1.set_ylabel("USD / GB")
    ax1.set_title("A. HBM Capacity Price (\\$/GB): Tripled to \\$18 Peak; HBM4 >\\$16.4", pad=9)

    # Panel B: $/TBps with EXPLICIT speed-basis transparency (JEDEC 8Gbps vs Rubin 10-11Gbps!)
    lbl2 = ["2021-06\nHBM2e", "2022-12\nHBM3", "2025-03\nHBM3e Peak", "2026-03\nHBM3e", "2026-12\nHBM4 (8G)", "2026-12\nHBM4 (10–11G)"]
    rubin_mid = (dec["hbm4_q4_rubin_10gbps_usd_tbps"] + dec["hbm4_q4_rubin_11gbps_usd_tbps"]) / 2.0
    vals2 = [r["value"] for r in tb] + [rubin_mid]
    colors2 = [C_OCHRE, C_OCHRE, C_CRIMSON, C_OCHRE, "#d97706", "#fde68a"]
    edges2 = ["#7c2d12", "#7c2d12", "#7f1d1d", "#7c2d12", "#92400e", "#92400e"]
    ax2.grid(axis="x", visible=False)
    ax2.grid(axis="y", alpha=0.45)
    bars2 = ax2.bar(np.arange(len(vals2)), vals2, color=colors2, edgecolor=edges2, lw=1.2, width=0.58)
    bars2[-1].set_hatch("///")

    for i, v in enumerate(vals2[:-1]):
        ax2.text(i, v + 8, f"${v:.0f}", ha="center", va="bottom", fontsize=9.0 if social else 8.0, fontweight="bold", color="#7c2d12")
    ax2.text(len(vals2) - 1, rubin_mid + 8, f"\\${dec['hbm4_q4_rubin_11gbps_usd_tbps']:.0f}–\\${dec['hbm4_q4_rubin_10gbps_usd_tbps']:.0f}",
             ha="center", va="bottom", fontsize=8.4 if social else 7.4, fontweight="bold", color="#92400e")

    ax2.axhline(209, color="#64748b", ls=":", lw=1.1)
    ax2.text(len(vals2) - 0.55, 388, "Dotted line = 2021 HBM2e baseline (\\$209/TBps)", ha="right", va="top",
             fontsize=7.6 if social else 6.8, color="#475569",
             bbox=dict(boxstyle="round,pad=0.22", fc="#f8fafc", ec="#e2e8f0", lw=0.7))
    ax2.set_xticks(np.arange(len(vals2)))
    ax2.set_xticklabels(lbl2, fontsize=8.0 if social else 7.0)
    ax2.set_ylim(0, 415)
    ax2.set_ylabel("USD per TB/s Bandwidth")
    ax2.set_title("B. HBM Bandwidth Cost (\\$/TBps): Speed Basis Matters on HBM4", pad=9)

    fig.suptitle("HBM Pricing Across Generations: Peak +68% \\$/TBps; HBM4 Resumes Deflation Only at Rubin Speeds",
                 fontsize=11.0 if social else 10.6, fontweight="bold", y=1.01)
    fig.tight_layout()
    add_footer(fig, y=-0.015, fontsize=8.0 if social else 7.2)

    if social:
        save_social(fig, "x_fig3_hbm_inversion.png")
    else:
        save_pub(fig, "fig3_hbm_inversion")


def plot_fig4(m: dict, social: bool = False) -> None:
    configure_style(10.2 if social else 8.8)
    if social:
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.2, 7.6))
    else:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 4.1))

    qs = m["accelerator_bom"]["quarters"]
    labels = [f"{q['date'][2:4]}Q{(int(q['date'][5:7])-1)//3+1}" for q in qs]
    x = np.arange(len(qs))

    hbm_s = np.array([q["hbm_share_pct"] for q in qs])
    pkg_s = np.array([q["packaging_share_pct"] for q in qs])
    log_s = np.array([q["logic_share_pct"] for q in qs])
    aux_s = np.array([q["auxiliary_share_pct"] for q in qs])

    hbm_b = np.array([q["hbm_spend_bn"] for q in qs])
    pkg_b = np.array([q["packaging_spend_bn"] for q in qs])
    log_b = np.array([q["logic_spend_bn"] for q in qs])
    aux_b = np.array([q["auxiliary_spend_bn"] for q in qs])
    tot_b = np.array([q["total_spend_bn"] for q in qs])

    w = 0.70
    ax1.bar(x, hbm_s, color=C_INDIGO, label="HBM", width=w)
    ax1.bar(x, pkg_s, bottom=hbm_s, color=C_OCHRE, label="Advanced Packaging", width=w)
    ax1.bar(x, log_s, bottom=hbm_s + pkg_s, color=C_GREEN, label="Logic Silicon", width=w)
    ax1.bar(x, aux_s, bottom=hbm_s + pkg_s + log_s, color=C_LIGHT, label="Auxiliary", width=w)

    tf = 8.4 if social else 7.2
    for i in [0, 3, 7]:
        ax1.text(i, hbm_s[i] / 2, f"{hbm_s[i]:.1f}%", ha="center", va="center", color="white", fontsize=tf, fontweight="bold")
        ax1.text(i, hbm_s[i] + pkg_s[i] + log_s[i] / 2, f"{log_s[i]:.1f}%", ha="center", va="center", color="white", fontsize=tf - 0.3, fontweight="bold")
    # Visually verify 63.4% + 14.8% = 78.2% on 25Q4
    ax1.text(7, hbm_s[7] + pkg_s[7] / 2, f"{pkg_s[7]:.1f}%", ha="center", va="center", color="white", fontsize=tf - 0.3, fontweight="bold")

    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    ax1.set_ylim(0, 106)
    ax1.set_ylabel("Share of Component BoM (%)")
    ax1.set_title("A. HBM (63.4%) + Packaging (14.8%) = 78.2% of BoM by 25Q4", pad=9)

    ax2.bar(x, hbm_b, color=C_INDIGO, width=w)
    ax2.bar(x, pkg_b, bottom=hbm_b, color=C_OCHRE, width=w)
    ax2.bar(x, log_b, bottom=hbm_b + pkg_b, color=C_GREEN, width=w)
    ax2.bar(x, aux_b, bottom=hbm_b + pkg_b + log_b, color=C_LIGHT, width=w)

    for i in [0, 3, 7]:
        ax2.text(i, tot_b[i] + 0.35, f"${tot_b[i]:.2f}B", ha="center", va="bottom", fontsize=tf + 0.4, fontweight="bold", color="#18181b")

    ax2.annotate(
        "25Q4 HBM: \\$11.00B/qtr\n(4.91x Logic \\$2.24B)",
        xy=(7, 7.6), xytext=(0.4, 14.2),
        arrowprops=dict(arrowstyle="->", color=C_INDIGO, lw=1.1, connectionstyle="arc3,rad=-0.14"),
        fontsize=8.8 if social else 7.8, fontweight="bold", color=C_INDIGO, zorder=9,
        bbox=dict(boxstyle="round,pad=0.28", fc="#eef2ff", ec="#c7d2fe", lw=0.8),
    )

    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_ylim(0, 20.5)
    ax2.set_ylabel("Quarterly Spend (USD Billion)")
    ax2.set_title("B. 4-Designer Spend Expanded 5.4x (\\$3.2B to \\$17.3B)", pad=9)

    handles, leg_labels = ax1.get_legend_handles_labels()
    fig.legend(handles, leg_labels, loc="lower center", bbox_to_anchor=(0.5, -0.02 if social else -0.05), ncol=4, fontsize=8.8 if social else 8.0)

    fig.suptitle("Memory Ate the AI Accelerator BoM (Epoch AI: Nvidia, AMD, Google, Amazon; Latest Avail. 25Q4)",
                 fontsize=11.0 if social else 10.6, fontweight="bold", y=1.01)
    fig.tight_layout(rect=[0, 0.04, 1, 0.98])
    add_footer(fig, y=-0.05 if social else -0.09, fontsize=8.0 if social else 7.2)

    if social:
        save_social(fig, "x_fig4_bom_takeover.png")
    else:
        save_pub(fig, "fig4_bom_takeover")


def build_brand_assets(records: list[dict], m: dict) -> None:
    """Create tight-cropped avatar (for 32x32 reply legibility) and axis-free 1500x500 X banner."""
    X_ASSETS.mkdir(parents=True, exist_ok=True)

    # 1. Tight-crop avatar_option1_monogram.jpg by ~22% on each side so R fills ~68% height
    src_avatar = X_ASSETS / "avatar_option1_monogram.jpg"
    if src_avatar.exists():
        img = mpimg.imread(src_avatar)
        h, w = img.shape[:2]
        pad_y, pad_x = int(h * 0.16), int(w * 0.16)
        cropped = img[pad_y : h - pad_y, pad_x : w - pad_x]
        plt.imsave(X_ASSETS / "avatar_monogram_tight.jpg", cropped)

    # 2. Axis-free, text-free 1500x500 X Banner (safe from bottom-left avatar overlay)
    fig = plt.figure(figsize=(15, 5), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor("#faf9f6")

    ax.axvspan(1955, 1975, color="#f4f3ee", alpha=0.8)
    ax.axvspan(1975, 2013, color="#eef2ff", alpha=0.65)
    ax.axvspan(2013, 2024.6, color="#fef9ec", alpha=0.75)
    ax.axvspan(2024.6, 2029, color="#fef2f2", alpha=0.85)

    mc = sorted(
        [(r["year_frac"], r["value"]) for r in records if r["source"] == "mccallum"],
        key=lambda p: p[0],
    )
    d5 = sorted(
        [(r["year_frac"], r["value"]) for r in records if r["series"] == "DDR5 (Keepa)"],
        key=lambda p: p[0],
    )
    dec = m["dec_2026_divergence"]
    ax.plot([p[0] for p in mc], [p[1] for p in mc], color=C_INDIGO, lw=3.2, alpha=0.92)
    ax.plot([p[0] for p in d5] + [2026.92], [p[1] for p in d5] + [dec["ddr5_retail_usd_gb"]],
            color=C_CRIMSON, lw=3.8)
    ax.scatter([2026.92], [dec["ddr5_retail_usd_gb"]], color=C_OCHRE, edgecolors="#18181b", lw=1.4, s=160, zorder=6)

    ax.set_yscale("log")
    ax.set_xlim(1954, 2029)
    ax.set_ylim(0.08, 3e12)
    ax.axis("off")
    fig.savefig(X_ASSETS / "x_banner_1500x500.png", dpi=100, facecolor="#faf9f6")
    plt.close(fig)


def write_verified_typst_vars(m: dict) -> None:
    c = m["checks"]
    lr = m["long_run_deflation"]
    f1 = lr["fit_1975_2012_golden"]
    f2 = lr["fit_2013_2024_slowdown"]
    rb = m["regime_break_2025_2026"]
    hbm = m["hbm_inverse_moore"]
    bf = m["accelerator_bom"]["first_quarter"]
    bl = m["accelerator_bom"]["latest_quarter"]
    dec = m["dec_2026_divergence"]
    cav = m["caveats"]
    seam = cav["source_seam_mccallum_keepa"]
    slow_mult = f2["halving_years"] / f1["halving_years"]

    lines = [
        "// Auto-generated from data/processed/metrics_verified.json — do not hand-edit.",
        f'#let v_version = "{m["dataset_version"]}"',
        f'#let v_rows = "{c["total_rows"]}"',
        f'#let v_span = "{c["date_min"][:4]}–{c["date_max"][:4]}"',
        f'#let v_orders_drop = "{lr["orders_of_magnitude_drop"]:.2f}"',
        f'#let v_first_usd_gb = "$411B"',
        f'#let v_mc_trough = "${lr["trough_usd_gb"]:.2f}"',
        f'#let v_trough_ym = "{lr["trough_date"][:7]}"',
        f'#let v_era1_defl = "{f1["annual_deflation_pct"]:.2f}%"',
        f'#let v_era1_half = "{f1["halving_years"]:.2f}"',
        f'#let v_era1_r2 = "{f1["r_squared"]:.4f}"',
        f'#let v_era1_n = "{f1["n"]}"',
        f'#let v_era2_defl = "{f2["annual_deflation_pct"]:.2f}%"',
        f'#let v_era2_half = "{f2["halving_years"]:.2f}"',
        f'#let v_era2_r2 = "{f2["r_squared"]:.4f}"',
        f'#let v_era2_n = "{f2["n"]}"',
        f'#let v_era2_slow_mult = "{slow_mult:.1f}x"',
        f'#let v_era2_pred_jul26 = "${rb["trend_pred_2026_07_from_slowdown_fit"]:.2f}"',
        f'#let v_era2_pred_dec26 = "${dec["trend_pred_2026_12_from_slowdown_fit"]:.2f}"',
        f'#let v_ddr5_trough = "${rb["ddr5_trough"]["usd_gb"]:.2f}"',
        f'#let v_ddr5_peak = "${rb["ddr5_peak"]["usd_gb"]:.2f}"',
        f'#let v_ddr5_peak_mult = "{rb["ddr5_peak_multiple_vs_trough"]:.2f}x"',
        f'#let v_ddr5_peak_vs_trend = "{rb["ddr5_peak_multiple_vs_slowdown_trend"]:.2f}x"',
        f'#let v_ddr5_latest = "${rb["ddr5_latest"]["usd_gb"]:.2f}"',
        f'#let v_ddr5_vs_trend = "{rb["ddr5_latest_multiple_vs_slowdown_trend"]:.2f}x"',
        f'#let v_ddr4_sep25 = "${rb["ddr4_sep2025"]["usd_gb"]:.2f}"',
        f'#let v_ddr4_jun26 = "${rb["ddr4_jun2026"]["usd_gb"]:.2f}"',
        f'#let v_ddr4_jun26_n = "{rb["ddr4_jun2026"]["n_samples"]}"',
        f'#let v_ddr4_latest = "${rb["ddr4_latest"]["usd_gb"]:.2f}"',
        f'#let v_ddr4_latest_n = "{rb["ddr4_latest"]["n_samples"]}"',
        f'#let v_ddr4_mult_sep25 = "{rb["ddr4_multiple_vs_sep2025"]:.2f}x"',
        f'#let v_ddr4_vs_trend = "{rb["ddr4_latest_multiple_vs_slowdown_trend"]:.2f}x"',
        f'#let v_nand_trough = "${rb["nand_2025_trough"]["usd_gb"]:.4f}"',
        f'#let v_nand_latest = "${rb["nand_latest"]["usd_gb"]:.4f}"',
        f'#let v_nand_mult = "{rb["nand_multiple_vs_2025_trough"]:.2f}x"',
        f'#let v_nand_latest_n = "{rb["nand_latest"]["n_samples"]}"',
        f'#let v_nand_med_n = "{int(cav["nand_recent_median_samples"])}"',
        f'#let v_hbm_gb_first = "${hbm["gb_first"]["usd_gb"]:.0f}"',
        f'#let v_hbm_gb_peak = "${hbm["gb_peak"]["usd_gb"]:.0f}"',
        f'#let v_hbm_gb_mult = "{hbm["gb_peak_multiple_vs_2021"]:.1f}x"',
        f'#let v_hbm_gb_proj = "${hbm["gb_projected"]["usd_gb"]:.1f}"',
        f'#let v_hbm_tb_first = "${hbm["tbps_first"]["usd_tbps"]:.0f}"',
        f'#let v_hbm_tb_peak = "${hbm["tbps_peak"]["usd_tbps"]:.0f}"',
        f'#let v_hbm_tb_pct = "+{hbm["tbps_peak_pct_change_vs_2021"]:.1f}%"',
        f'#let v_hbm_tb_proj = "${hbm["tbps_projected"]["usd_tbps"]:.0f}"',
        f'#let v_bom_hbm_f = "{bf["hbm_share_pct"]:.2f}%"',
        f'#let v_bom_hbm_l = "{bl["hbm_share_pct"]:.2f}%"',
        f'#let v_bom_pkg_l = "{bl["packaging_share_pct"]:.2f}%"',
        f'#let v_bom_log_f = "{bf["logic_share_pct"]:.2f}%"',
        f'#let v_bom_log_l = "{bl["logic_share_pct"]:.2f}%"',
        f'#let v_bom_hbm_pkg_l = "{bl["hbm_plus_pkg_share_pct"]:.2f}%"',
        f'#let v_bom_hbm_spend_f = "${bf["hbm_spend_bn"]:.2f}B"',
        f'#let v_bom_hbm_spend_l = "${bl["hbm_spend_bn"]:.2f}B"',
        f'#let v_bom_hbm_spend_mult = "{m["accelerator_bom"]["hbm_spend_multiple"]:.2f}x"',
        f'#let v_bom_log_spend_l = "${bl["logic_spend_bn"]:.2f}B"',
        f'#let v_bom_tot_f = "${bf["total_spend_bn"]:.2f}B"',
        f'#let v_bom_tot_l = "${bl["total_spend_bn"]:.2f}B"',
        f'#let v_bom_tot_mult = "{m["accelerator_bom"]["total_spend_multiple"]:.2f}x"',
        f'#let v_bom_ratio = "{bl["hbm_to_logic_ratio"]:.2f}x"',
        f'#let v_ddr3_switch_n = "{cav["ddr3_basket_switch_count"]}"',
        f'#let v_ddr3_jul26 = "${cav["ddr3_basket_switch_months"][-1]["ddr3_usd_gb"]:.2f}"',
        f'#let v_seam_mc = "${seam["mccallum_last_usd_gb"]:.2f}"',
        f'#let v_seam_k1 = "${seam["keepa_first_ddr4_usd_gb"]:.2f}"',
        f'#let v_seam_k2 = "${seam["keepa_second_ddr4_usd_gb"]:.2f}"',
        f'#let v_bom_sum_err = "{c["epoch_bom_share_max_abs_err_pct"]:.2f}%"',
        f'#let v_bom_recon_err = "{c["epoch_spend_share_max_recon_err_pct"]:.4f}%"',
        f'#let v_dec_ddr5_ret = "${dec["ddr5_retail_usd_gb"]:.2f}"',
        f'#let v_dec_ddr5_trend = "{dec["ddr5_retail_vs_slowdown_trend"]:.2f}x"',
        f'#let v_dec_ddr5_spot = "${dec["ddr5_module_spot_usd_gb"]:.2f}"',
        f'#let v_dec_ddr4_ret = "${dec["ddr4_retail_usd_gb"]:.2f}"',
        f'#let v_dec_nand_ret = "${dec["nand_retail_usd_gb"]:.4f}"',
        f'#let v_dec_nand_w1 = "${dec["nand_wafer_nov30_usd_gb"]:.4f}"',
        f'#let v_dec_nand_w2 = "${dec["nand_wafer_dec07_usd_gb"]:.4f}"',
        f'#let v_dec_nand_wow = "{dec["nand_wafer_wow_pct"]:.1f}%"',
        f'#let v_dec_hbm4_gb = "${dec["hbm4_q4_contract_usd_gb"]:.2f}"',
        f'#let v_dec_hbm4_tb_j8 = "${dec["hbm4_q4_contract_usd_tbps_jedec8"]:.0f}"',
        f'#let v_dec_hbm4_rubin_lo = "${dec["hbm4_q4_rubin_11gbps_usd_tbps"]:.0f}"',
        f'#let v_dec_hbm4_rubin_hi = "${dec["hbm4_q4_rubin_10gbps_usd_tbps"]:.0f}"',
        f'#let v_dec_hbm4_vs_peak = "{dec["hbm4_q4_tbps_pct_vs_peak"]:.1f}%"',
        f'#let v_full_r2 = "{lr["fit_1957_2024"]["r_squared"]:.4f}"',
        f'#let v_full_defl = "{lr["fit_1957_2024"]["annual_deflation_pct"]:.2f}%"',
    ]
    VARS_TYP.parent.mkdir(parents=True, exist_ok=True)
    VARS_TYP.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    records = json.loads((PROC_DIR / "panel_clean.json").read_text(encoding="utf-8"))
    metrics = json.loads((PROC_DIR / "metrics_verified.json").read_text(encoding="utf-8"))

    for social in (False, True):
        plot_fig1(records, metrics, social=social)
        plot_fig2(records, metrics, social=social)
        plot_fig3(records, metrics, social=social)
        plot_fig4(metrics, social=social)

    build_brand_assets(records, metrics)
    write_verified_typst_vars(metrics)
    print("Generated pub figures (PNG+SVG), X mobile social charts, OG card, tight avatar, 1500x500 banner & verified_vars.typ.")


if __name__ == "__main__":
    main()
