# -*- coding: utf-8 -*-
"""
ve_diagram_phuong_phap_hoc_thuat.py – Hình 2: khung đánh giá mô hình (chỉ quy trình, không có kết quả).

    python -X utf8 tools/ve_diagram_phuong_phap_hoc_thuat.py

Số fold, số lần lặp, số cấu hình đọc từ tools/tuning_va_so_sanh_r2_paper.py; cỡ tập đọc từ bảng đặc trưng.
Vẽ đúng khổ in 7,16 inch. Xuất paper/hinh/fig_02_methodology_framework_{vi,en}.{pdf,svg,png}
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Rectangle

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))
import academic_style as acs  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
HOC = {"facecolor": "#E3EFF7", "hatch": None}
CHAM = {"facecolor": "#FFFFFF", "hatch": "////"}      # phần chấm điểm: phân biệt bằng hatch, không chỉ bằng màu


def doc_so() -> dict:
    a = pd.read_csv(GOC / "data/data_model/lazada_tai_nghe_abt.csv", low_memory=False)
    ma = (GOC / "tools/tuning_va_so_sanh_r2_paper.py").read_text(encoding="utf-8")
    lap, kn, kt, ch = map(int, re.search(r"^SO_LAP, K_NGOAI, K_TRONG, SO_CAU_HINH = (\d+), (\d+), (\d+), (\d+)", ma, re.M).groups())
    s = {"n": len(a), "shop": a.seller_name.nunique(), "lap": lap, "kn": kn, "kt": kt, "ch": ch}
    for c in ("tap", "tap_shop"):
        s[c] = (int((a[c] == "train").sum()), int((a[c] == "test").sum()))
    assert not set(a[a.tap_shop == "train"].seller_name) & set(a[a.tap_shop == "test"].seller_name)
    return s


def chu(s: dict, lang: str) -> dict:
    vi = {
        "abt": ["**Bảng phân tích", f"{s['n']} tin, {s['shop']} shop"],
        "a": "(a) Đánh giá chính: nested CV theo shop", "b": "(b) Đánh giá phụ: hai tập giữ lại",
        "ngoai": f"Vòng ngoài: {s['kn']} fold theo shop, lặp {s['lap']} lần", "trong": f"Vòng trong: {s['kt']} fold theo shop",
        "hoc": "học", "cham": "chấm", "kiem": "kiểm",
        "chon": ["**Chọn siêu tham số", f"{s['ch']} cấu hình mỗi mô hình,", "theo R² trung bình vòng trong"],
        "lai": ["**Huấn luyện lại", "trên toàn bộ phần học vòng ngoài"], "diem": ["**Chấm điểm", "trên fold ngoài"],
        "tap": "Chia ngẫu nhiên (shop có thể trùng)", "tap_shop": "Chia theo shop (shop không trùng)",
        "chon2": ["**Chọn siêu tham số", "vòng trong như (a),", "riêng trong từng tập học"],
        "lai2": ["**Huấn luyện lại, chấm điểm", "trên tập giữ lại tương ứng"],
        "ra": "Chỉ số ngoài mẫu: R², RMSE, MAE trên thang log10(giá)",
    }
    en = {
        "abt": ["**Analysis table", f"{s['n']} listings, {s['shop']} shops"],
        "a": "(a) Primary: shop-grouped nested CV", "b": "(b) Secondary: two hold-out splits",
        "ngoai": f"Outer loop: {s['kn']} shop-grouped folds, {s['lap']} repeats", "trong": f"Inner loop: {s['kt']} shop-grouped folds",
        "hoc": "train", "cham": "test", "kiem": "valid.",
        "chon": ["**Select hyperparameters", f"{s['ch']} configurations per model,", "by mean inner-fold R²"],
        "lai": ["**Refit", "on the full outer training part"], "diem": ["**Score", "on outer fold"],
        "tap": "Random split (shops may overlap)", "tap_shop": "Shop-grouped split (no shared shop)",
        "chon2": ["**Select hyperparameters", "inner loop as in (a),", "within each training set"],
        "lai2": ["**Refit, then score", "on the matching hold-out set"],
        "ra": "Out-of-sample metrics: R², RMSE, MAE on the log10(price) scale",
    }
    return {"vi": vi, "en": en}[lang]


def o(ax, x, y, w, h, chu_o, kieu):
    ax.add_patch(Rectangle((x, y), w, h, edgecolor=acs.OKABE_ITO["blue"], linewidth=0.9, zorder=3, **kieu))
    if chu_o:
        t = acs.diagram_text(ax, x + w / 2, y + h / 2, chu_o, 7.5)
        if kieu["hatch"]:
            t[0].set_bbox({"facecolor": "white", "edgecolor": "none", "pad": 1.2})


def ve(s: dict, lang: str) -> None:
    T = chu(s, lang)
    W, H = acs.DOUBLE_COL_WIDTH, 4.62
    fig, ax = acs.diagram_canvas(W, H)
    N, A, X = acs.diagram_node, acs.diagram_arrow, acs.diagram_text
    # hai khung
    ax0, ax1, bx0, bx1 = 0.06, 4.16, 4.36, 7.10
    y_tren, y_duoi = H - 0.90, 0.62
    for x0, x1 in ((ax0, ax1), (bx0, bx1)):
        ax.add_patch(Rectangle((x0, y_duoi), x1 - x0, y_tren - y_duoi, facecolor="none", edgecolor="#8A8A8A", linewidth=0.8, zorder=1))
    ca, cb = (ax0 + ax1) / 2, (bx0 + bx1) / 2
    k = N(ax, "store", (ca + cb) / 2, H - 0.32, 1.9, 0.52, T["abt"])
    A(ax, k["left"], (ca, k["left"][1]), (ca, y_tren)); A(ax, k["right"], (cb, k["right"][1]), (cb, y_tren))
    X(ax, ax0 + 0.08, y_tren - 0.15, "**" + T["a"], 8.5, ha="left")
    X(ax, bx0 + 0.08, y_tren - 0.15, "**" + T["b"], 8.5, ha="left")

    # (a) vòng ngoài, vòng trong
    x0, r = ax0 + 0.14, (ax1 - ax0 - 0.28) / s["kn"]
    yo, h = y_tren - 0.78, 0.25
    X(ax, x0, yo + h + 0.12, T["ngoai"], 8, ha="left")
    for i in range(s["kn"]):
        cuoi = i == s["kn"] - 1
        o(ax, x0 + i * r, yo, r, h, T["cham"] if cuoi else T["hoc"], CHAM if cuoi else HOC)
    xh = x0 + (s["kn"] - 1) * r                       # mép phải của phần học vòng ngoài
    yi, xi1 = yo - 0.72, x0 + 2.55
    for (xa, xb) in ((x0, x0), (xh, xi1)):            # hai đường nối "phóng to" phần học
        ax.plot([xa, xb], [yo, yi + h], color="#8A8A8A", lw=0.8, ls=(0, (3, 2)), zorder=2)
    X(ax, x0 + 0.08, yi + h + 0.12, T["trong"], 8, ha="left")
    ri = (xi1 - x0) / s["kt"]
    for i in range(s["kt"]):
        cuoi = i == s["kt"] - 1
        o(ax, x0 + i * ri, yi, ri, h, T["kiem"] if cuoi else T["hoc"], CHAM if cuoi else HOC)
    cx, cw = (x0 + xi1) / 2, xi1 - x0
    y1 = yi - 0.55
    c = N(ax, "process", cx, y1, cw, 0.58, T["chon"])
    A(ax, (cx, yi), c["top"])
    y2 = y1 - 0.72
    l = N(ax, "process", cx, y2, cw, 0.42, T["lai"])
    A(ax, c["bottom"], l["top"])
    xc = xh + r / 2
    d = N(ax, "process", xc - 0.06, y2, 1.0, 0.42, T["diem"])
    A(ax, l["right"], d["left"]); A(ax, (xc - 0.06, yo), d["top"])

    # (b) hai cách giữ lại
    bx, bw = bx0 + 0.14, bx1 - bx0 - 0.36
    for ten, yy in (("tap", yo), ("tap_shop", yi)):
        n1, n2 = s[ten]
        w1 = bw * n1 / (n1 + n2)
        X(ax, bx, yy + h + 0.12, T[ten], 8, ha="left")
        o(ax, bx, yy, w1, h, f"{T['hoc']} {n1}", HOC)
        o(ax, bx + w1, yy, bw - w1, h, f"{n2}", CHAM)
    c2 = N(ax, "process", bx + bw / 2, y1, bw, 0.58, T["chon2"])
    xn = bx1 - 0.06                                   # cả hai cách chia cùng đi vào bước chọn siêu tham số
    A(ax, (bx + bw, yo + h / 2), (xn, yo + h / 2), (xn, y1), c2["right"])
    A(ax, (bx + bw, yi + h / 2), (xn, yi + h / 2), head=False)
    l2 = N(ax, "process", bx + bw / 2, y2, bw, 0.42, T["lai2"])
    A(ax, c2["bottom"], l2["top"])

    # đầu ra chung
    ra = N(ax, "data", W / 2, 0.20, 6.2, 0.29, T["ra"])
    A(ax, d["bottom"], (d["bottom"][0], ra["top"][1])); A(ax, l2["bottom"], (l2["bottom"][0], ra["top"][1]))

    nho = acs.check_diagram(fig)
    p = GOC / "paper" / "hinh" / f"fig_02_methodology_framework_{lang}"
    acs.save_academic_figure(fig, p, dpi=600, tight=False)
    print(f"{p.name}: {W} × {H} inch, chữ nhỏ nhất {nho} pt; đáy khối cuối {l2['bottom'][1]:.2f}, đáy khung {y_duoi}")
    plt.close(fig)


if __name__ == "__main__":
    acs.apply_academic_rcparams(base_fontsize=8, font="Arial")
    plt.rcParams["hatch.linewidth"] = 0.8
    so = doc_so()
    print(so)
    for ngon_ngu in ("vi", "en"):
        ve(so, ngon_ngu)
