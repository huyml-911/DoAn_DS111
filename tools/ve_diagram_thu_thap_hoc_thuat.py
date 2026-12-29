# -*- coding: utf-8 -*-
"""
ve_diagram_thu_thap_hoc_thuat.py – Hình 1: (a) thu thập và (b) sàng lọc dữ liệu.

    python -X utf8 tools/ve_diagram_thu_thap_hoc_thuat.py

Mọi con số trong hình được đếm lại từ data/ mỗi lần chạy (hàm dem_so), không gõ tay.
Vẽ đúng khổ in 7,16 inch. Xuất paper/hinh/fig_01_data_collection_pipeline_{vi,en}.{pdf,svg,png}
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))
import academic_style as acs  # noqa: E402
import dac_trung as dt  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")


def dem_so() -> dict:
    """Đếm lại phễu dữ liệu. Các assert giữ cho hình không lệch dữ liệu."""
    tho = pd.read_csv(GOC / "data/raw/lazada_tai_nghe_1500.csv", low_memory=False)
    sach = pd.read_csv(GOC / "data/clean/lazada_tai_nghe_clean.csv", low_memory=False)
    abt = pd.read_csv(GOC / "data/data_model/lazada_tai_nghe_abt.csv", low_memory=False)
    ds2 = json.load(open(GOC / "data/raw/lazada_listing_moi_1106.json", encoding="utf-8"))
    hang_cho = json.load(open(GOC / "data/raw/details_dom/hang_cho_cao_lai_2811.json", encoding="utf-8"))["item_id"]
    d1, d2 = tho[tho.dot_thu_thap == 1], tho[tho.dot_thu_thap == 2]
    ct = tho[tho.co_chi_tiet == 1]
    b1 = ct[ct.product_type != "Linh kiện thay thế"]
    b2 = b1[b1.trung_lap == 0]
    bi_bo_cuoi = b2[~b2.item_id.isin(sach.item_id)]
    s = {
        "tho": tho.shape, "sach": sach.shape, "abt": abt.shape, "dac_trung": len(dt.DAC_TRUNG),
        "shop": sach.seller_name.nunique(),
        "dot1": len(d1), "dot2": len(d2), "tk1": d1.search_query.nunique(), "tk2": d2.search_query.nunique(),
        "trang1": d1.search_page.nunique(), "trang2": len(ds2["log"]),
        "cho": len(hang_cho), "lay_lai": int((tho[tho.item_id.astype(str).isin(hang_cho)].co_chi_tiet == 1).sum()),
        "json": int(d2.ghi_chu_sua.fillna("").str.contains("lấy từ JSON trang tìm kiếm").sum()),
        "timeout": int((tho.detail_status == "timeout").sum()), "app": int((tho.detail_status == "app_only").sum()),
        "n1": len(ct), "n2": len(b1), "n3": len(b2), "gia_max": float(bi_bo_cuoi.price.iloc[0]),
    }
    assert len(bi_bo_cuoi) == 1 and s["n3"] - 1 == len(sach) == len(abt)
    assert s["dot2"] == ds2["so_dong"] == len(ds2["items"]) and tho.item_id.is_unique
    assert s["timeout"] + s["app"] == len(tho) - len(ct)
    assert float(bi_bo_cuoi.sold_num.iloc[0]) == 0 and float(bi_bo_cuoi.rating_count_detail.fillna(0).iloc[0]) == 0
    return s


def chu(s: dict, lang: str) -> dict:
    vi = {
        "a": "(a) Thu thập", "b": "(b) Sàng lọc",
        "nguon": "Trang kết quả tìm kiếm, Lazada Việt Nam",
        "d1": ["**Đợt 1: lấy danh sách tin", f"13/11/2026, {s['tk1']} từ khóa, {s['trang1']} trang"],
        "d2": ["**Đợt 2: lấy danh sách tin", f"19/11/2026, {s['tk2']} từ khóa, {s['trang2']} trang"],
        "n1": f"{s['dot1']} tin", "n2": f"{s['dot2']} tin chưa có ở đợt 1",
        "ct": "Đọc trang chi tiết của từng tin, tuần tự, có quãng nghỉ ngẫu nhiên",
        "cap": "CAPTCHA?", "co": "có", "khong": "không",
        "dung": "Dừng phiên, lưu tiến độ", "sau": "tiếp tục ở phiên sau",
        "bs": ["**Bổ sung đợt 2 (28–29/11/2026)", f"đọc lại {s['cho']} trang quá hạn, lấy được {s['lay_lai']};",
               f"lấy lại danh sách, khớp {s['json']} tin"],
        "tho": ["**Dữ liệu thô", f"{s['tho'][0]} tin × {s['tho'][1]} cột"],
        "l1": [f"**Loại {s['timeout'] + s['app']}: không có trang chi tiết", f"{s['timeout']} quá thời gian chờ, {s['app']} chỉ xem trên ứng dụng"],
        "l2": [f"**Loại {s['n1'] - s['n2']}: không phải tai nghe", "linh kiện thay thế"],
        "l3": [f"**Loại {s['n2'] - s['n3']}: tin trùng", "trùng tên và shop, giữ tin đầu tiên"],
        "l4": ["**Loại 1: giá cực đoan", f"{s['gia_max'] / 1e6:.1f} triệu đồng, chưa có lượt bán, đánh giá".replace(".", ",", 1)],
        "c": "còn {} tin",
        "sach": ["**Tập sạch", f"{s['sach'][0]} tin × {s['sach'][1]} cột, {s['shop']} shop"],
        "abt": ["**Bảng phân tích", f"{s['abt'][0]} tin × {s['abt'][1]} cột, {s['dac_trung']} đặc trưng"],
    }
    en = {
        "a": "(a) Collection", "b": "(b) Screening",
        "nguon": "Search result pages, Lazada Vietnam",
        "d1": ["**Wave 1: listing retrieval", f"13 Nov 2026, {s['tk1']} query, {s['trang1']} pages"],
        "d2": ["**Wave 2: listing retrieval", f"19 Nov 2026, {s['tk2']} queries, {s['trang2']} pages"],
        "n1": f"{s['dot1']} listings", "n2": f"{s['dot2']} listings not in wave 1",
        "ct": "Read each product page sequentially, with random pauses",
        "cap": "CAPTCHA?", "co": "yes", "khong": "no",
        "dung": "Stop session, save progress", "sau": "resume in a later session",
        "bs": ["**Wave 2 gap filling (28–29 Nov 2026)", f"{s['cho']} timed-out pages reread, {s['lay_lai']} recovered;",
               f"listing re-retrieved, {s['json']} matched"],
        "tho": ["**Raw data", f"{s['tho'][0]} listings × {s['tho'][1]} columns"],
        "l1": [f"**{s['timeout'] + s['app']} excluded: no product page", f"{s['timeout']} timed out, {s['app']} viewable in the app only"],
        "l2": [f"**{s['n1'] - s['n2']} excluded: not a headphone", "replacement part"],
        "l3": [f"**{s['n2'] - s['n3']} excluded: duplicates", "same title and shop, first one kept"],
        "l4": ["**1 excluded: extreme price", f"VND {s['gia_max'] / 1e6:.1f} million, no sales, no reviews"],
        "c": "{} listings",
        "sach": ["**Clean data", f"{s['sach'][0]} × {s['sach'][1]} columns, {s['shop']} shops"],
        "abt": ["**Analysis table", f"{s['abt'][0]} × {s['abt'][1]} columns, {s['dac_trung']} features"],
    }
    return {"vi": vi, "en": en}[lang]


def ve(s: dict, lang: str) -> None:
    T = chu(s, lang)
    W, H = acs.DOUBLE_COL_WIDTH, 7.38
    fig, ax = acs.diagram_canvas(W, H)
    N, A = acs.diagram_node, acs.diagram_arrow
    L, R, w = 1.95, 5.35, 2.75                 # tâm cột trái, cột phải, bề rộng khối
    M = (L + R) / 2

    # (a) Thu thập
    y = H - 0.27
    acs.diagram_text(ax, 0.08, H - 0.14, "**" + T["a"], 9, ha="left")
    ng = N(ax, "data", M, y, 3.0, 0.30, T["nguon"])
    yd = y - 0.66
    k1, k2 = N(ax, "process", L, yd, w, 0.42, T["d1"]), N(ax, "process", R, yd, w, 0.42, T["d2"])
    re = (ng["bottom"][1] + k1["top"][1]) / 2
    A(ax, ng["bottom"], (M, re), (L, re), k1["top"])
    A(ax, ng["bottom"], (M, re), (R, re), k2["top"])
    yn = yd - 0.54
    n1, n2 = N(ax, "data", L, yn, w * 0.8, 0.27, T["n1"]), N(ax, "data", R, yn, w * 0.8, 0.27, T["n2"])
    A(ax, k1["bottom"], n1["top"]); A(ax, k2["bottom"], n2["top"])
    yc = yn - 0.47
    ct = N(ax, "process", M, yc, R - L + w, 0.29, T["ct"])
    tren = yc + 0.145
    A(ax, n1["bottom"], (L, tren)); A(ax, n2["bottom"], (R, tren))
    yq = yc - 0.62
    q = N(ax, "decision", L, yq, 1.45, 0.50, T["cap"])
    A(ax, (L, yc - 0.145), q["top"])
    dg = N(ax, "process", R, yq, 1.9, 0.29, T["dung"])
    A(ax, q["right"], dg["left"])
    A(ax, dg["top"], (R, yc - 0.145))
    acs.diagram_text(ax, (q["right"][0] + dg["left"][0]) / 2, yq + 0.09, T["co"], 7.5)
    acs.diagram_text(ax, R + 0.07, (dg["top"][1] + yc - 0.145) / 2, T["sau"], 7.5, ha="left")
    yb = yq - 0.76
    bs = N(ax, "process", L, yb, w, 0.55, T["bs"])
    A(ax, q["bottom"], bs["top"])
    acs.diagram_text(ax, L + 0.07, (q["bottom"][1] + bs["top"][1]) / 2, T["khong"], 7.5, ha="left")
    yt = yb - 0.70
    th = N(ax, "store", L, yt, w * 0.8, 0.50, T["tho"])
    A(ax, bs["bottom"], th["top"])

    # (b) Sàng lọc: trục chính bên trái, tin bị loại bên phải
    acs.diagram_text(ax, 0.08, yt - 0.42, "**" + T["b"], 9, ha="left")
    truoc, y = th, yt - 0.25
    con = [s["n1"], s["n2"], s["n3"], None]
    for i, n in enumerate(con):
        giua = y - 0.21
        if n is None:
            k = N(ax, "store", L, y - 0.50 - 0.25, w * 0.8, 0.50, T["sach"])
        else:
            k = N(ax, "data", L, y - 0.42 - 0.125, w * 0.62, 0.25, T["c"].format(n))
        A(ax, truoc["bottom"], k["top"])
        lo = N(ax, "exclusion", R, giua, w, 0.38, T[f"l{i + 1}"])
        A(ax, (L, giua), lo["left"])
        truoc, y = k, k["bottom"][1]
    b = N(ax, "store", R, k["left"][1], w * 0.88, 0.50, T["abt"])
    A(ax, k["right"], b["left"])

    nho = acs.check_diagram(fig)
    ra = GOC / "paper" / "hinh" / f"fig_01_data_collection_pipeline_{lang}"
    acs.save_academic_figure(fig, ra, dpi=600, tight=False)
    print(f"{ra.name}: {W} × {H} inch, chữ nhỏ nhất {nho} pt, mép dưới còn {y:.2f} inch")
    plt.close(fig)


if __name__ == "__main__":
    acs.apply_academic_rcparams(base_fontsize=8, font="Arial")
    so = dem_so()
    print(so)
    for ngon_ngu in ("vi", "en"):
        ve(so, ngon_ngu)
