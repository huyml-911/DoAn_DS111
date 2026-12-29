# -*- coding: utf-8 -*-
"""
kiem_chung_chuan_mau_paper.py – Đo bảng màu Okabe–Ito và minh họa vì sao cần mã hóa kép.

    python -X utf8 tools/kiem_chung_chuan_mau_paper.py

Xuất:
  - paper/bang/bang_kiem_dinh_he_mau_paper.csv (Y, L*, tương phản WCAG, màu mô phỏng, màu gần nhất khi in xám)
  - paper/hinh/fig_00_color_palette_grayscale_check.{pdf,svg,png}
Số trong khung (b), (c) đọc từ Model/so_sanh_3_mo_hinh.csv (kết quả đồ án môn học).
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Rectangle

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))
import academic_style as acs  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

MAU = ["blue", "vermilion", "bluish_green", "orange", "reddish_purple", "sky_blue", "neutral_gray", "charcoal"]
TEN = {"blue": "Xanh lam", "vermilion": "Đỏ cam", "bluish_green": "Lục lam", "orange": "Cam",
       "reddish_purple": "Tím hồng", "sky_blue": "Xanh da trời", "neutral_gray": "Xám", "charcoal": "Đen than"}


def do_mau() -> pd.DataFrame:
    L = {k: acs.lightness_lab(acs.OKABE_ITO[k]) for k in MAU}
    dong = []
    for k in MAU:
        hx = acs.OKABE_ITO[k]
        gan = min((j for j in MAU if j != k), key=lambda j: abs(L[j] - L[k]))
        dong.append({
            "ten_mau": k, "ten_tieng_viet": TEN[k], "hex_srgb": hx,
            "rgb_255": str(tuple(int(v) for v in (acs.hex_to_rgb01(hx) * 255).round())),
            "do_sang_Y_BT709": round(acs.relative_luminance(hx), 4), "do_sang_L_sao": round(L[k], 1),
            "tuong_phan_WCAG_nen_trang": round(acs.wcag_contrast_ratio(hx), 2),
            "mo_phong_deuteranopia": acs.simulate_cvd_hex(hx, "deuteranopia"),
            "mo_phong_protanopia": acs.simulate_cvd_hex(hx, "protanopia"),
            "in_xam": acs.simulate_cvd_hex(hx, "grayscale"),
            "mau_gan_nhat_khi_in_xam": gan, "chenh_L_sao_voi_mau_gan_nhat": round(abs(L[gan] - L[k]), 1),
        })
    return pd.DataFrame(dong)


def cot(ax, kq, hatch, tieu_de):
    """Biểu đồ cột hai chuỗi, đã đổi sang thang xám như khi in đen trắng."""
    x = np.arange(len(kq))
    for i, (c, mau, ht) in enumerate([("CV ngẫu nhiên", "neutral_gray", ""), ("CV theo shop", "vermilion", "////")]):
        xam = acs.simulate_cvd_hex(acs.OKABE_ITO[mau], "grayscale")
        ax.bar(x + (i - 0.5) * 0.38, kq[c], 0.38, facecolor="white" if hatch and ht else xam, edgecolor=xam if hatch and ht else "#222222",
               linewidth=0.8, hatch=ht if hatch else "", label=c)
    ax.set_xticks(x, ["Tuyến\ntính", "Cây quyết\nđịnh", "Gradient\nBoosting"], fontsize=7.5)
    ax.set_ylim(0, 1.0)
    ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8], ["0", "0,2", "0,4", "0,6", "0,8"], fontsize=7.5)
    ax.set_ylabel("R²", fontsize=8, labelpad=2)
    ax.grid(axis="y", linewidth=0.8)
    ax.grid(axis="x", visible=False)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=7.5, ncol=2, loc="upper center", frameon=False, handlelength=1.6, columnspacing=1.0, borderaxespad=0.1)
    ax.set_title(tieu_de, fontsize=8.5, fontweight="bold", loc="left", x=-0.16, pad=5)


def main() -> None:
    acs.apply_academic_rcparams(base_fontsize=8, font="Arial")
    plt.rcParams["hatch.linewidth"] = 0.9
    b = do_mau()
    ra = GOC / "paper" / "bang" / "bang_kiem_dinh_he_mau_paper.csv"
    ra.parent.mkdir(parents=True, exist_ok=True)
    b.to_csv(ra, index=False, encoding="utf-8-sig")
    print(b.to_string(index=False))
    kq = pd.read_csv(GOC / "Model" / "so_sanh_3_mo_hinh.csv", index_col=0)[["CV ngẫu nhiên", "CV theo shop"]]
    print(kq)

    W, H = acs.DOUBLE_COL_WIDTH, 3.9
    fig, ax = acs.diagram_canvas(W, H)
    acs.diagram_text(ax, 0.06, H - 0.14, "**(a) Tám màu dùng trong bài và ba phép mô phỏng", 8.5, ha="left")
    xs, w, h, buoc = [1.12, 1.80, 2.48, 3.16], 0.62, 0.27, 0.365
    for x, t in zip(xs, (["Gốc"], ["Mù màu", "lục"], ["Mù màu", "đỏ"], ["In xám", "(L*)"])):
        acs.diagram_text(ax, x + w / 2, H - 0.47, t, 7.5)
    for i, r in enumerate(b.itertuples()):
        y = H - 1.0 - i * buoc
        acs.diagram_text(ax, 0.06, y + h / 2, ["**" + r.ten_tieng_viet, r.hex_srgb], 7.5, ha="left", spacing=1.15)
        for x, m in zip(xs, (r.hex_srgb, r.mo_phong_deuteranopia, r.mo_phong_protanopia, r.in_xam)):
            ax.add_patch(Rectangle((x, y), w, h, facecolor=m, edgecolor="#222222", linewidth=0.8))
        tuong_phan = "#FFFFFF" if acs.wcag_contrast_ratio(r.in_xam) >= 4.5 else "#000000"
        acs.diagram_text(ax, xs[3] + w / 2, y + h / 2, f"{r.do_sang_L_sao:.0f}", 7.5, color=tuong_phan)
    x0, cw = 4.52, 2.58
    cot(fig.add_axes((x0 / W, 2.36 / H, cw / W, 1.26 / H)), kq, False, "(b) In xám, chỉ phân biệt bằng màu")
    cot(fig.add_axes((x0 / W, 0.38 / H, cw / W, 1.26 / H)), kq, True, "(c) In xám, thêm hatch")
    nho = acs.check_diagram(fig)
    acs.save_academic_figure(fig, GOC / "paper" / "hinh" / "fig_00_color_palette_grayscale_check", dpi=600, tight=False)
    print("Cỡ chữ nhỏ nhất:", nho, "pt")
    plt.close(fig)


if __name__ == "__main__":
    main()
