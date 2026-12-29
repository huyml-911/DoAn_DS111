# -*- coding: utf-8 -*-
"""
ve_hinh_r2_paper.py – Hình 3 (so sánh R²) và Hình 4 (đường cong nhạy siêu tham số) cho bài báo.

Chạy sau tools/tuning_va_so_sanh_r2_paper.py (chỉ đọc CSV trong paper/bang, không học mô hình):
    python -X utf8 tools/ve_hinh_r2_paper.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))
from academic_style import DOUBLE_COL_WIDTH, OKABE_ITO, apply_academic_rcparams, save_academic_figure  # noqa: E402

BANG, HINH = GOC / "paper" / "bang", GOC / "paper" / "hinh"

CHU = {
    "vi": {"M0": "M0: trung bình", "M1": "M1: chỉ nhóm thương hiệu", "DT": "Cây quyết định",
           "x": "R² trên log10(giá), thang chung", "chinh": "Nested CV theo shop, 25 fold: trung bình và KTC 95%", "fold": "Từng fold ngoài",
           "rand": "CV ngẫu nhiên trên tap-train", "tap": "Tập giữ lại ngẫu nhiên (n = 300)", "shop": "Tập giữ lại theo shop (n = 307)",
           "train": "R² trên phần học", "cv": "R² CV theo shop", "chon": "Giá trị được chọn nhiều nhất", "y": "R² (log10 giá)",
           "alpha": "Ridge: alpha (log)", "C": "SVR-RBF: C (log)", "gamma": "SVR-RBF: gamma (log)", "max_depth": "Cây quyết định: độ sâu tối đa",
           "min_samples_leaf": "Random Forest: số mẫu tối thiểu mỗi lá", "n_estimators": "Gradient Boosting: số cây", "lr": "tốc độ học"},
    "en": {"M0": "M0: mean only", "M1": "M1: brand group only", "DT": "Decision Tree",
           "x": "R² on log10(price), common scale", "chinh": "Shop-grouped nested CV, 25 folds: mean and 95% CI", "fold": "Individual outer fold",
           "rand": "Random CV within tap-train", "tap": "Random hold-out (n = 300)", "shop": "Shop-disjoint hold-out (n = 307)",
           "train": "R² on training part", "cv": "Shop-grouped CV R²", "chon": "Most frequently selected value", "y": "R² (log10 price)",
           "alpha": "Ridge: alpha (log)", "C": "SVR-RBF: C (log)", "gamma": "SVR-RBF: gamma (log)", "max_depth": "Decision tree: maximum depth",
           "min_samples_leaf": "Random Forest: min. samples per leaf", "n_estimators": "Gradient Boosting: number of trees", "lr": "learning rate"},
}


def so(v, nn, le=2):
    s = f"{v:.{le}f}".replace("-", "−")
    return s.replace(".", ",") if nn == "vi" else s


def hinh_3(nn, bo_bien="M2c_21", duoi=""):
    """bo_bien = M2c_21 (21 biến) hoặc bo_ship_20 (bỏ phi_ship_chan)."""
    t = CHU[nn]
    b = pd.read_csv(BANG / f"bang_so_sanh_mo_hinh_r2{duoi}.csv").sort_values("r2_long_cv").reset_index(drop=True)
    f = pd.read_csv(BANG / "bang_so_sanh_tung_fold.csv")
    f = f[(f.giao_thuc == "long_cv") & (f.bo_bien == bo_bien) & (f.cau_hinh == "tuned")]
    fig, ax = plt.subplots(figsize=(DOUBLE_COL_WIDTH, 6.6))
    y = np.arange(len(b))
    for k in y[::2]:
        ax.axhspan(k - .5, k + .5, color="#F5F5F5", lw=0, zorder=0)
    for k, ma in enumerate(b.ma):
        g = f[f.ma == ma]
        ax.scatter(g.r2, np.full(len(g), k + .41), s=13, marker="|", color=OKABE_ITO["blue"], alpha=.55, lw=.9, zorder=2,
                   label=t["fold"] if k == 0 else None)
    ax.errorbar(b.r2_long_cv, y + .23, xerr=[b.r2_long_cv - b.ktc95_duoi, b.ktc95_tren - b.r2_long_cv], fmt="o", ms=5.5, capsize=2.5, lw=1.3,
                color=OKABE_ITO["blue"], mec="white", mew=.5, zorder=4, label=t["chinh"])
    for cot, lech, mk, mau, ten in [("r2_cv_ngau_nhien", 0.02, "D", "orange", "rand"), ("r2_tap", -.16, "^", "bluish_green", "tap"),
                                    ("r2_tap_shop", -.35, "s", "vermilion", "shop")]:
        ax.scatter(b[cot], y + lech, s=24, marker=mk, color=OKABE_ITO[mau], edgecolor="#222222", lw=.5, zorder=3, label=t[ten])
    lo = min(f.r2.min(), b.ktc95_duoi.min(), b.r2_tap_shop.min())
    lo = np.floor((lo - .02) * 10) / 10
    ax.set_xlim(lo, 1.0)
    for k, r in b.iterrows():
        ax.text(.985, k + .02, so(r.r2_long_cv, nn, 3), ha="right", va="center", fontsize=8, color=OKABE_ITO["blue"], fontweight="bold")
    ax.axvline(0, color="#222222", lw=.9, zorder=1)
    ax.axvline(b.loc[b.ma == "OLS", "r2_long_cv"].iloc[0], color=OKABE_ITO["blue"], lw=.9, ls="--", zorder=1)
    ax.set_yticks(y, [t.get(m, n) for m, n in zip(b.ma, b.mo_hinh)])
    ax.set_ylim(-.55, len(b) - .45)
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: so(v, nn, 1)))
    ax.set_xlabel(t["x"])
    h, l = ax.get_legend_handles_labels()
    tt = [l.index(t[k]) for k in ["chinh", "fold", "rand", "tap", "shop"]]
    fig.legend([h[i] for i in tt], [l[i] for i in tt], loc="lower center", ncol=2, frameon=False, fontsize=7.8, bbox_to_anchor=(.5, 0))
    fig.tight_layout(rect=(0, .085, 1, 1))
    save_academic_figure(fig, HINH / f"fig_03_unified_r2_comparison{duoi}_{nn}", tight=False)
    plt.close(fig)


def hinh_4(nn, duoi=""):
    """duoi = "" (21 biến) hoặc "_bo_phi_ship" (20 biến)."""
    t = CHU[nn]
    d = pd.read_csv(BANG / f"bang_tuning_duong_cong{duoi}.csv", keep_default_na=False)
    d = d.astype({c: float for c in ["gia_tri", "r2_train", "sd_train", "r2_cv", "sd_cv", "gia_tri_chon"]})
    o = [("Ridge", "alpha"), ("SVR", "C"), ("SVR", "gamma"), ("DT", "max_depth"), ("RF", "min_samples_leaf"), ("GB", "n_estimators")]
    fig, axs = plt.subplots(2, 3, figsize=(DOUBLE_COL_WIDTH, 4.9), sharey=True)
    for k, (ax, (ma, tham)) in enumerate(zip(axs.flat, o)):
        b = d[(d.ma == ma) & (d.tham_so == tham)]
        if tham == "n_estimators":
            for (nhom, g), mau, mk in zip(b.groupby("nhom"), ["blue", "vermilion", "reddish_purple"], ["o", "s", "^"]):
                g = g.sort_values("gia_tri")
                lr = float(nhom.split("=")[1])
                ax.plot(g.gia_tri, g.r2_train, ls="--", lw=1, color=OKABE_ITO[mau])
                ax.plot(g.gia_tri, g.r2_cv, marker=mk, ms=3.2, lw=1.2, color=OKABE_ITO[mau], label=f"{t['lr']} {so(lr, nn)}")
                if lr == .05:
                    ax.fill_between(g.gia_tri, g.r2_cv - g.sd_cv, g.r2_cv + g.sd_cv, color=OKABE_ITO[mau], alpha=.15, lw=0)
            ax.legend(fontsize=7.5, loc="lower right", handlelength=1.6, borderpad=.3, labelspacing=.25)
        else:
            b = b.sort_values("gia_tri")
            ax.plot(b.gia_tri, b.r2_train, ls="--", lw=1.1, color="#555555")
            ax.fill_between(b.gia_tri, b.r2_train - b.sd_train, b.r2_train + b.sd_train, color="#555555", alpha=.15, lw=0)
            ax.plot(b.gia_tri, b.r2_cv, marker="o", ms=3.2, lw=1.3, color=OKABE_ITO["blue"])
            ax.fill_between(b.gia_tri, b.r2_cv - b.sd_cv, b.r2_cv + b.sd_cv, color=OKABE_ITO["blue"], alpha=.18, lw=0)
        ax.axvline(b.gia_tri_chon.iloc[0], color="#222222", lw=1, ls=":")
        if tham in ("alpha", "C", "gamma"):
            ax.set_xscale("log")
            ax.set_xticks([1e-2, 1, 1e2, 1e4] if tham == "alpha" else [.01, .1, 1, 10, 100] if tham == "C" else [1e-4, 1e-3, 1e-2, .1, 1])
            ax.minorticks_off()
            ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: (f"{v:.4f}".rstrip("0").rstrip(".") if v < 1 else f"{v:.0f}").replace(".", "," if nn == "vi" else ".")))
        ax.set_xlabel(t[tham], fontsize=7.8)
        ax.tick_params(labelsize=7.6)
        ax.text(0, 1.02, f"({'abcdef'[k]})", transform=ax.transAxes, va="bottom", fontsize=8.5, fontweight="bold")
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: so(v, nn, 1)))
    lo = min((d.r2_cv - d.sd_cv).min(), (d.r2_train - d.sd_train).min())
    axs[0, 0].set_ylim(np.floor((lo - .01) * 10) / 10, 1.08)
    axs[0, 0].set_yticks(np.arange(axs[0, 0].get_ylim()[0], 1.01, .2).round(1))
    for a in axs[:, 0]:
        a.set_ylabel(t["y"], fontsize=8.5)
    dau = [plt.Line2D([], [], ls="--", lw=1.1, color="#555555"), plt.Line2D([], [], marker="o", ms=3.2, lw=1.3, color=OKABE_ITO["blue"]),
           plt.Line2D([], [], ls=":", lw=1, color="#222222")]
    fig.legend(dau, [t["train"], t["cv"], t["chon"]], loc="lower center", ncol=3, frameon=False, fontsize=8)
    fig.tight_layout(rect=(0, .05, 1, 1), w_pad=.8)
    save_academic_figure(fig, HINH / f"fig_04_hyperparameter_tuning_curves{duoi}_{nn}", tight=False)
    plt.close(fig)


if __name__ == "__main__":
    apply_academic_rcparams(9, font="Arial")
    for nn in ("vi", "en"):
        hinh_3(nn)
        hinh_3(nn, "bo_ship_20", "_bo_phi_ship")
        hinh_4(nn)
        hinh_4(nn, "_bo_phi_ship")
    print("Đã ghi hình 3 và hình 4 vào", HINH)
