# -*- coding: utf-8 -*-
"""
gop_du_lieu.py – Gộp, sửa và chuẩn hóa dữ liệu cào được thành bộ thô DATA/raw/lazada_tai_nghe_1500.csv.

Chạy SAU khi đã cào bằng lazada_scraper.py (danh sách) và lazada_detail_dom.js (trang chi tiết):

    python gop_du_lieu.py chi-tiet-dot1 <file_json>   gộp 1 file JSON chi tiết vào lazada_tai_nghe.csv (đợt 1)
    python gop_du_lieu.py hoan-thien-dot1             tính lại số pin, thêm cột số chuẩn hóa, từ điển của đợt 1
    python gop_du_lieu.py gop-dot2                    thêm 1106 sản phẩm đợt 2 vào lazada_tai_nghe_1500.csv
    python gop_du_lieu.py sua-loi                     sửa dữ liệu thiếu của đợt 2, đồng nhất 2 đợt, viết từ điển dữ liệu

DATA/raw/lazada_tai_nghe_1500.csv nộp kèm đã qua đủ 4 bước, nên KHÔNG cần chạy lại để phân tích. Các file trung gian
(lazada_tai_nghe.csv, details_dom/*.json...) không nộp kèm: muốn chạy các lệnh này phải cào lại trước. Các lệnh
GHI ĐÈ file trong DATA/raw/, hãy sao lưu trước.

Vì sao đợt 2 cần sửa: đợt 1 lấy danh sách từ JSON trang tìm kiếm; đợt 2 lấy từ chữ trên thẻ sản phẩm nên thiếu
thương hiệu, LazMall, freeship, tồn kho... Việc sửa chỉ dùng dữ liệu đã có, không truy cập Lazada, và mọi giá trị
suy ra đều ghi trong cột `ghi_chu_sua`.
"""
import argparse
import csv
import glob
import json
import os
import re
import shutil
import sys
from collections import Counter
from datetime import datetime

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lazada_scraper import COLUMNS, find_spec, parse_count, parse_list_item, parse_pct  # noqa: E402

RAW = os.path.join(HERE, "..", "..", "DATA", "raw")
CSV_DOT1 = os.path.join(RAW, "lazada_tai_nghe.csv")          # đợt 1: 444 dòng
CSV_1500 = os.path.join(RAW, "lazada_tai_nghe_1500.csv")     # cả 2 đợt: 1550 dòng
DICT = os.path.join(RAW, "data_dictionary_lazada.csv")
LISTING = os.path.join(RAW, "lazada_listing_moi_1106.json")
DETAILS = sorted(glob.glob(os.path.join(RAW, "details_dom", "lz1500_chitiet_b*.json")),
                 key=lambda p: int(re.search(r"_b(\d+)", p).group(1)))
SAO_LUU = os.path.join(RAW, "details_dom", "lazada_tai_nghe_1500_truoc_sua.csv")


# ==================== 1. Đọc trang chi tiết, gộp đợt 1 ====================
def parse_dom(r, name=""):
    out = {}
    crumbs = r.get("crumbs") or []
    out["category_path"] = " > ".join(crumbs) or None
    out["product_type"] = crumbs[-1] if crumbs else None

    # --- khối người bán: mỗi dòng 1 thông tin ---
    lines = [l.strip() for l in (r.get("seller") or "").split("\n") if l.strip()]
    tags = []
    for l in lines[1:]:
        ll = l.lower()
        if ll in ("chat", "đến gian hàng"):
            continue
        tags.append(l)
        if "đánh giá tích cực" in ll:
            out["positive_seller_rating"] = parse_pct(l)
        elif "đã bán tại cửa hàng" in ll:
            out["store_sold_raw"], out["store_sold_num"] = l, parse_count(l)
        elif "phản hồi" in ll:
            if "%" in l:
                out["chat_response_rate"] = parse_pct(l)
            else:
                out["response_time_raw"] = l
        elif "giao" in ll and "%" in l:
            out["ship_on_time_rate"] = parse_pct(l)
        elif "mua lại" in ll:
            out["repurchase_rate"] = parse_pct(l)
        elif "quay lại" in ll:
            out["returning_customers"] = parse_count(l)
        elif re.match(r"cửa hàng \d+ năm", ll):
            out["shop_age_years"] = int(re.search(r"\d+", ll).group())
        elif "nhà bán hàng mới" in ll or "shop mới" in ll:
            out["is_new_seller"] = 1
    out["seller_tags_raw"] = " | ".join(tags) or None
    if lines and "is_new_seller" not in out:
        out["is_new_seller"] = 0

    # --- đánh giá ---
    # điểm: ưu tiên ô score-average; nếu không có (ít đánh giá) lấy số đầu của khối tóm tắt "4.8\n(442)"
    score = r.get("score")
    if not score:
        mm = re.match(r"\s*(\d(?:[.,]\d)?)\s*\n?\s*\(", r.get("summary") or "")
        score = mm.group(1).replace(",", ".") if mm else None
    try:
        out["rating_avg_detail"] = float(score) if score else None
    except ValueError:
        out["rating_avg_detail"] = None
    m = re.search(r"\((\d+)\)", r.get("title_count") or r.get("summary") or "")
    out["rating_count_detail"] = int(m.group(1)) if m else (0 if r.get("seller") else None)
    tags_txt = r.get("review_tags") or ""
    out["review_tags_raw"] = tags_txt or None
    m = re.search(r"Có hình/video\((\d+)\)", tags_txt)
    out["reviews_with_media"] = int(m.group(1)) if m else 0
    m = re.search(r"Khách đã mua lại\((\d+)\)", tags_txt)
    out["review_tag_repurchase"] = int(m.group(1)) if m else 0

    # --- biến thể: "Màu sắc: | Đen | Trắng || Kích cỡ: | ..." ---
    groups = [g for g in (r.get("sku") or "").split("||") if g.strip()]
    vals, n = [], 1
    for g in groups:
        parts = [p.strip() for p in g.split("|") if p.strip()]
        v = [p for p in parts if not p.endswith(":")]
        # giao diện in giá trị đang chọn trước danh sách -> bỏ trùng, giữ thứ tự
        v = list(dict.fromkeys(v))
        if v:
            vals += v
            n *= len(v)
    out["n_variants"] = n if groups else 1
    out["variant_names"] = " | ".join(vals) or None

    # --- thông số ---
    feats = r.get("specs") or {}
    out["specs_raw"] = json.dumps(feats, ensure_ascii=False) if feats else None
    alltext = " ".join(str(v) for v in feats.values()) + " " + (name or "")
    bt = find_spec(feats, "phiên bản bluetooth", "bluetooth version")
    if not bt:
        mm = re.search(r"(?:bluetooth|bt|ble)\s*v?\s*(\d\.\d)", alltext, re.I)
        bt = mm.group(1) if mm else None
    out["bluetooth_version"] = bt
    # chỉ lấy THỜI LƯỢNG (giờ), tránh nhầm "Dung lượng pin" (mAh)
    out["battery_hours"] = find_spec(feats, "thời gian sử dụng pin", "battery life", "(giờ)")
    wp = find_spec(feats, "chống nước", "kháng nước", "water")
    if not wp:
        mm = re.search(r"\bIP[X\d]\d\b", alltext, re.I)
        wp = mm.group(0).upper() if mm else ("Có" if re.search(r"chống nước|không thấm nước|waterproof", alltext, re.I) else None)
    out["waterproof"] = wp
    out["model"] = find_spec(feats, "model")
    out["connection"] = find_spec(feats, "kết nối", "connect")
    out["driver_type"] = find_spec(feats, "driver")
    out["impedance"] = find_spec(feats, "điện trở", "trở kháng", "impedance")
    out["warranty"] = find_spec(feats, "warranty", "thời gian bảo hành")
    out["warranty_type"] = find_spec(feats, "loại bảo hành")

    # --- dịch vụ / giao hàng ---
    svc = r.get("service") or ""
    out["is_authentic_guarantee"] = int("chính hãng" in svc.lower()) if svc else None
    deliv = r.get("delivery") or ""
    # giao diện mới không luôn hiện COD -> chỉ ghi 1 khi thấy, còn lại để trống (không suy ra 0)
    out["cod_available"] = 1 if re.search(r"khi nhận hàng|\bCOD\b", deliv, re.I) else None
    m = re.search(r"([\d.]+)\s*₫", deliv)
    out["shipping_fee"] = float(m.group(1).replace(".", "")) if m else None
    m = re.search(r"(Đảm bảo nhận[^\n]*|Nhận hàng[^\n]*|\d+\s*-\s*\d+\s*ngày[^\n]*)", deliv)
    out["delivery_time"] = m.group(1).strip() if m else None
    return out


def gop_chi_tiet_dot1(argv):
    ap = argparse.ArgumentParser(prog="gop_du_lieu.py chi-tiet-dot1")
    ap.add_argument("json_file")
    ap.add_argument("--csv", default=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                  "..", "..", "DATA", "raw", "lazada_tai_nghe.csv"))
    a = ap.parse_args(argv)
    res = json.load(open(a.json_file, encoding="utf-8"))
    with open(a.csv, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    cols = list(COLUMNS)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    upd = {}
    for r in rows:
        v = res.get(r["item_id"])
        # không ghi đè dòng đã có chi tiết từ API (có thêm phân bố sao)
        if not v or r.get("detail_status") in ("ok", "ok_redirected"):
            continue
        st = v.get("status", "")
        if st in ("ok", "ok_partial"):
            r.update({k: ("" if x is None else x) for k, x in parse_dom(v, r.get("name", "")).items()})
            r["detail_status"] = "ok_dom" if st == "ok" else "ok_dom_partial"
            r["detail_time"] = now
        elif st in ("app_only", "captcha", "timeout") or st.startswith("err"):
            r["detail_status"] = st if st != "captcha" else r.get("detail_status")
        upd[st] = upd.get(st, 0) + 1
    # ghi lại với bộ cột mở rộng
    tmp = a.csv + ".tmp"
    with open(tmp, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in cols})
    os.replace(tmp, a.csv)
    print("Cập nhật:", upd)
    from collections import Counter
    print("detail_status:", dict(Counter(r["detail_status"] for r in rows)))


# ==================== 2. Chuẩn hóa cột số ====================
def spec(js, *keys):
    if not isinstance(js, str) or not js.strip():
        return None
    try:
        d = json.loads(js)
    except ValueError:
        return None
    for k, v in d.items():
        if any(x in k.lower() for x in keys):
            return v
    return None


def first_num(s):
    m = re.search(r"\d+(?:[.,]\d+)?", str(s)) if s is not None and str(s) != "nan" else None
    return float(m.group().replace(",", ".")) if m else None


def warranty_months(s):
    if s is None or str(s) == "nan":
        return None
    s = str(s).lower()
    n = first_num(s)
    if n is None:
        return 0.0 if "không" in s else None
    if "năm" in s or "year" in s:
        return n * 12
    if "ngày" in s or "day" in s:
        return round(n / 30, 2)
    return n  # mặc định là tháng


def hoan_thien_dot1():
    df = pd.read_csv(CSV_DOT1, encoding="utf-8-sig", dtype={"item_id": str, "sku_id": str, "seller_id": str,
                                                        "shop_id": str, "brand_id": str})
    # 1. battery_hours lấy lại từ specs_raw
    bh = df["specs_raw"].apply(lambda s: spec(s, "thời gian sử dụng pin", "battery life", "(giờ)"))
    df["battery_hours"] = bh.where(bh.notna(), None)
    # 2. cột số chuẩn hóa
    df["battery_hours_num"] = df["battery_hours"].apply(first_num)
    df.loc[df["battery_hours_num"] > 500, "battery_hours_num"] = None   # giá trị vô lý (shop nhập sai)
    df["bluetooth_version_num"] = df["bluetooth_version"].apply(first_num)
    df.loc[(df["bluetooth_version_num"] < 1) | (df["bluetooth_version_num"] > 6.5), "bluetooth_version_num"] = None
    df["impedance_ohm"] = df["impedance"].apply(first_num)
    df["warranty_months"] = df["warranty"].apply(warranty_months)
    df.to_csv(CSV_DOT1, index=False, encoding="utf-8-sig")

    # 3. từ điển dữ liệu
    old = pd.read_csv(DICT, encoding="utf-8-sig") if os.path.exists(DICT) else pd.DataFrame(columns=["cot"])
    desc_old = dict(zip(old.get("cot", []), old.get("mo_ta", [])))
    note_old = dict(zip(old.get("cot", []), old.get("ghi_chu", [])))
    extra_desc = {
        "shop_age_years": "Số năm shop hoạt động (giao diện)",
        "reviews_with_media": "Số đánh giá có hình/video",
        "review_tag_repurchase": "Số đánh giá gắn nhãn 'Khách đã mua lại'",
        "review_tags_raw": "Nhãn đánh giá (chuỗi gốc)",
        "battery_hours_num": "Thời lượng pin (giờ, số)",
        "bluetooth_version_num": "Phiên bản Bluetooth (số)",
        "impedance_ohm": "Trở kháng (ohm, số)",
        "warranty_months": "Thời gian bảo hành (tháng, số)",
    }
    rows = []
    listing_cols = list(df.columns[:26])
    for c in df.columns:
        s = df[c]; nn = s.dropna()
        if s.dtype.kind in "if":
            typ = "bool" if set(nn.unique()) <= {0, 1} and len(nn) else "số"
        else:
            typ = "chữ"
        rows.append({
            "nhom": "A-listing" if c in listing_cols else "B-chi tiet",
            "cot": c,
            "mo_ta": extra_desc.get(c) or desc_old.get(c, ""),
            "kieu": typ if len(nn) else "trống",
            "pct_co": round(s.notna().mean() * 100, 1),
            "vi_du": str(nn.iloc[0])[:40] if len(nn) else "",
            "ghi_chu": note_old.get(c, "") if isinstance(note_old.get(c, ""), str) else "",
        })
    pd.DataFrame(rows).to_csv(DICT, index=False, encoding="utf-8-sig")

    # 4. thống kê
    st = df["detail_status"].value_counts().to_dict()
    ok = sum(v for k, v in st.items() if str(k).startswith("ok"))
    print("Kích thước:", df.shape, "| item_id trùng:", df["item_id"].duplicated().sum())
    print("detail_status:", st, "| có chi tiết:", ok)
    key = ["price", "original_price", "discount_pct", "rating_score", "review_count", "sold_num",
           "location", "is_lazmall", "is_freeship", "product_type", "positive_seller_rating",
           "ship_on_time_rate", "response_time_raw", "store_sold_num", "shop_age_years",
           "rating_avg_detail", "rating_count_detail", "reviews_with_media", "star_5", "n_variants",
           "bluetooth_version_num", "battery_hours_num", "waterproof", "impedance_ohm",
           "warranty_months", "is_authentic_guarantee", "shipping_fee"]
    print((df[key].notna().mean() * 100).round(1).to_string())


# ==================== 3. Gộp đợt 2 ====================
def parse_card(it):
    """Tách chuỗi thẻ sản phẩm thành các cột của trang danh sách."""
    card = it["card"]
    rest = card[len(it["name"]):] if card.startswith(it["name"]) else card
    parts = [p.strip() for p in rest.split(" | ") if p.strip()]
    out = {"price": None, "discount_raw": None, "discount_pct": None, "sold_raw": None,
           "sold_num": None, "review_count": None, "location": None}
    for p in parts:
        if "₫" in p and out["price"] is None:
            out["price"] = float(re.sub(r"[^\d]", "", p) or "nan")
        elif re.search(r"%\s*Off", p):
            out["discount_raw"], out["discount_pct"] = p, parse_pct(p)
        elif "Đã bán" in p:
            out["sold_raw"], out["sold_num"] = p, parse_count(p)
        elif re.fullmatch(r"\(\d+\)", p):
            out["review_count"] = int(p[1:-1])
    last = parts[-1] if parts else ""
    if not re.search(r"₫|% Off|Đã bán|^\(\d+\)$", last) and len(last) < 40 and last != "Mới":
        out["location"] = last
    if out["price"] and out["discount_pct"]:
        out["original_price"] = round(out["price"] / (1 - out["discount_pct"] / 100), -3)
    return out


def gop_dot2():
    with open(CSV_1500, encoding="utf-8-sig", newline="") as f:
        rd = csv.DictReader(f); cols = list(rd.fieldnames); rows = list(rd)
    have = {r["item_id"] for r in rows}

    # 1. thêm sản phẩm mới từ trang danh sách
    lst = json.load(open(LISTING, encoding="utf-8"))
    added = 0
    for it in lst["items"]:
        if str(it["item_id"]) in have:
            continue
        r = {c: "" for c in cols}
        r.update({k: it.get(k, "") for k in ("crawl_time", "search_page", "rank_in_page", "item_id",
                                               "sku_id", "name", "url", "search_query")})
        r.update({k: ("" if v is None else v) for k, v in parse_card(it).items()})
        r["is_lazmall"] = 1 if it.get("lazmall_icon") else ""   # thẻ danh sách không hiện LazMall ổn định -> để trống
        r["detail_status"] = "pending"
        rows.append(r); have.add(str(it["item_id"])); added += 1

    # 2. gộp chi tiết theo thứ tự đợt
    by_id = {r["item_id"]: r for r in rows}
    upd = Counter()
    for path in DETAILS:
        for iid, v in json.load(open(path, encoding="utf-8")).items():
            r = by_id.get(iid)
            if r is None or r.get("detail_status") in ("ok", "ok_redirected"):
                continue          # dòng cũ lấy bằng API -> giữ nguyên
            st = v.get("status", "")
            if st in ("ok", "ok_partial"):
                r.update({k: ("" if x is None else x) for k, x in parse_dom(v, r.get("name", "")).items()})
                lines = [l.strip() for l in (v.get("seller") or "").split("\n") if l.strip()]
                if lines:
                    r["seller_name"] = lines[0]
                specs = v.get("specs") or {}
                b = specs.get("Thương hiệu") or specs.get("Brand")
                if b:
                    r["brand"] = b
                if r.get("rating_avg_detail") not in ("", None) and not r.get("rating_score"):
                    r["rating_score"] = r["rating_avg_detail"]
                r["detail_status"] = "ok_dom" if st == "ok" else "ok_dom_partial"
                r["detail_time"] = datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y-%m-%d %H:%M:%S")
            elif st in ("timeout", "app_only") and not str(r.get("detail_status", "")).startswith("ok"):
                r["detail_status"] = st
            upd[st] += 1

    tmp = CSV_1500 + ".tmp"
    with open(tmp, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in cols})
    os.replace(tmp, CSV_1500)

    # 3. cột số chuẩn hóa (giống đợt 1)
    import pandas as pd
    df = pd.read_csv(CSV_1500, encoding="utf-8-sig", dtype={"item_id": str, "sku_id": str, "seller_id": str,
                                                        "shop_id": str, "brand_id": str})
    bh = df["specs_raw"].apply(lambda s: spec(s, "thời gian sử dụng pin", "battery life", "(giờ)"))
    df["battery_hours"] = bh.where(bh.notna(), None)
    df["battery_hours_num"] = df["battery_hours"].apply(first_num)
    df.loc[df["battery_hours_num"] > 500, "battery_hours_num"] = None
    df["bluetooth_version_num"] = df["bluetooth_version"].apply(first_num)
    df.loc[(df["bluetooth_version_num"] < 1) | (df["bluetooth_version_num"] > 6.5), "bluetooth_version_num"] = None
    df["impedance_ohm"] = df["impedance"].apply(first_num)
    df["warranty_months"] = df["warranty"].apply(warranty_months)
    df.to_csv(CSV_1500, index=False, encoding="utf-8-sig")

    print("Thêm mới:", added, "| file chi tiết:", len(DETAILS), "| kết quả đọc:", dict(upd))
    print("Kích thước:", df.shape, "| item_id trùng:", df["item_id"].duplicated().sum())
    print("detail_status:", df["detail_status"].value_counts().to_dict())


# ==================== 4. Sửa lỗi đợt 2, đồng nhất 2 đợt ====================
THUONG_HIEU_CHUNG_CHUNG = {"no brand", "oem", "tws", "nobard", "generic", "none", "khác", "other", "no", "pro"}


def doc_chi_tiet_tho() -> dict:
    """Gom mọi bản ghi chi tiết thô (cả đợt 1 và đợt 2); ưu tiên bản ghi 'ok' nếu một sản phẩm có nhiều bản."""
    R = {}
    for p in sorted(glob.glob(os.path.join(RAW, "details_dom", "*chitiet*.json"))):
        if "STATUS" in p:
            continue
        try:
            data = json.load(open(p, encoding="utf-8"))
        except Exception:
            continue
        for k, v in data.items():
            if not isinstance(v, dict):
                continue
            if str(v.get("status", "")).startswith("ok") or k not in R:
                R[str(k)] = v
    return R


def bao_hanh_tu_dich_vu(service: str):
    """Tách thời gian bảo hành từ chữ 'Đổi trả và Bảo hành', ví dụ '... · Bảo hành điện tử 3 tháng'.
    Trả về (chuỗi bảo hành, loại bảo hành) hoặc (None, None)."""
    if not service:
        return None, None
    s = service.replace("\xa0", " ")
    if re.search(r"không (áp dụng chính sách )?bảo hành", s, re.I):
        return "Không bảo hành", "Không bảo hành"
    m = re.search(r"·\s*([^·]*?)\s+(\d+\s*(tháng|năm|ngày))\s*$", s, re.I) or \
        re.search(r"([^·\n]*?bảo hành[^·\n]*?)\s+(\d+\s*(tháng|năm|ngày))", s, re.I)
    if m:
        return m.group(2), m.group(1).strip(" ·:") or None
    return None, None


COT_JSON_GHI_DE = ["sku_id", "brand", "brand_id", "category_ids", "seller_name", "seller_id", "shop_id",
                   "is_lazmall", "is_freeship", "is_sponsored", "in_stock", "rating_score"]
COT_JSON_DIEN_THIEU = ["price", "original_price", "discount_raw", "discount_pct", "review_count", "sold_raw",
                       "sold_num", "location"]


def ghep_json_danh_sach(df: pd.DataFrame, ghi_chu: dict) -> int:
    """Ghép dữ liệu JSON trang tìm kiếm (lấy lại 29/11 bằng đúng cách đợt 1) cho các dòng đợt 2.

    Cột định danh / cờ / thương hiệu / điểm sao: lấy theo JSON (ghi đè giá trị suy ra từ thẻ).
    Giá, % giảm, lượt bán, số đánh giá, nơi gửi: giữ giá trị chụp ngày 19/11 (cùng thời điểm với trang chi tiết),
    chỉ điền khi còn trống. Trả về số dòng ghép được."""
    files = sorted(glob.glob(os.path.join(RAW, "details_dom", "lz1500_json_danhsach*.json")))
    if not files:
        return 0
    J = {}
    for p in files:
        J.update(json.load(open(p, encoding="utf-8")))
    n = 0
    for i in df.index[df["dot_thu_thap"] == "2"]:
        it = J.get(df.at[i, "item_id"])
        if not it:
            continue
        r = parse_list_item(it, it.get("_page"), it.get("_rank"))
        for c in COT_JSON_GHI_DE:
            if r.get(c) not in (None, ""):
                df.at[i, c] = str(r[c])
        for c in COT_JSON_DIEN_THIEU:
            if pd.isna(df.at[i, c]) and r.get(c) not in (None, ""):
                df.at[i, c] = str(r[c])
        # bỏ các ghi chú suy ra đã được JSON thay thế
        ghi_chu[i] = [g for g in ghi_chu[i] if not g.startswith(("is_lazmall suy ra", "in_stock/is_freeship",
                                                                  "brand tìm thấy", "brand=No Brand",
                                                                  "rating_score lấy từ"))]
        ghi_chu[i].append("cột danh sách lấy từ JSON trang tìm kiếm 29/11 (cùng cách đợt 1)")
        n += 1
    return n


def sua_loi_dot2():
    df = pd.read_csv(CSV_1500, encoding="utf-8-sig", dtype=str, keep_default_na=False)
    df = df.replace({"": np.nan})
    if not os.path.exists(SAO_LUU):
        shutil.copy(CSV_1500, SAO_LUU)
    dot1 = set(pd.read_csv(CSV_DOT1, encoding="utf-8-sig", dtype={"item_id": str})["item_id"])
    df["dot_thu_thap"] = np.where(df["item_id"].isin(dot1), "1", "2")
    df["co_chi_tiet"] = df["detail_status"].fillna("").str.startswith("ok").astype(int).astype(str)
    # giữ ghi chú của các lần sửa trước (script chạy lại được sau mỗi lần gộp dữ liệu mới)
    cu = df["ghi_chu_sua"] if "ghi_chu_sua" in df.columns else pd.Series("", index=df.index)
    ghi_chu = {i: [x for x in str(cu[i]).split(" | ") if x and x != "nan"] for i in df.index}
    num = lambda c: pd.to_numeric(df[c], errors="coerce")
    dot2 = df["dot_thu_thap"] == "2"
    ct = df["co_chi_tiet"] == "1"
    truoc = df.isna().groupby(df["dot_thu_thap"]).mean() * 100

    R = doc_chi_tiet_tho()
    print(f"Bản ghi chi tiết thô: {len(R)}")

    # 0. JSON trang tìm kiếm cho đợt 2 (nếu đã lấy lại) – ưu tiên hơn mọi giá trị suy ra bên dưới
    n_json = ghep_json_danh_sach(df, ghi_chu)
    print(f"Dòng đợt 2 ghép được JSON trang tìm kiếm: {n_json}")

    # 1. Bảo hành từ phần "Đổi trả và Bảo hành" (mọi dòng có chi tiết, chỉ điền chỗ còn trống)
    n_bh = 0
    for i in df.index[ct & df["warranty"].isna()]:
        v = R.get(df.at[i, "item_id"])
        if not v:
            continue
        bh, loai = bao_hanh_tu_dich_vu(v.get("service") or "")
        if bh:
            df.at[i, "warranty"] = bh
            if pd.isna(df.at[i, "warranty_type"]) and loai:
                df.at[i, "warranty_type"] = loai
            ghi_chu[i].append("warranty từ mục Đổi trả và Bảo hành")
            n_bh += 1
    df["warranty_months"] = df["warranty"].apply(warranty_months)

    # 2. LazMall: ở đợt 1, LazMall trùng khớp 100% với cam kết "100% chính hãng" (181/181) → suy ra cho đợt 2 có chi tiết
    m = dot2 & ct & df["is_lazmall"].isna() & df["is_authentic_guarantee"].notna()
    df.loc[m, "is_lazmall"] = num("is_authentic_guarantee")[m].astype(int).astype(str)
    for i in df.index[m]:
        ghi_chu[i].append("is_lazmall suy ra từ is_authentic_guarantee")

    # 3. Cột hằng số ở đợt 1 (in_stock = 1, is_freeship = 1, is_sponsored = 0 cho cả 444 dòng):
    #    sản phẩm đợt 2 cũng lấy từ trang tìm kiếm cùng thời điểm → điền cùng giá trị, ghi chú rõ (nên bỏ khi làm sạch)
    m_hang = dot2 & (df["in_stock"].isna() | df["is_freeship"].isna() | df["is_sponsored"].isna())
    for c, val in (("in_stock", "1"), ("is_freeship", "1"), ("is_sponsored", "0")):
        m = dot2 & df[c].isna()
        df.loc[m, c] = val
    for i in df.index[m_hang]:
        ghi_chu[i].append("in_stock/is_freeship/is_sponsored điền theo đợt 1 (cột hằng số)")

    # 4. Số đánh giá: trang chi tiết đếm được → dùng số đó; thẻ tìm kiếm không hiện "(n)" khi chưa có đánh giá
    m = df["review_count"].isna() & num("rating_count_detail").notna()
    df.loc[m, "review_count"] = num("rating_count_detail")[m].astype(int).astype(str)
    for i in df.index[m]:
        ghi_chu[i].append("review_count lấy từ trang chi tiết")
    m = dot2 & ~ct & df["review_count"].isna()          # timeout: thẻ không có "(n)" → chưa có đánh giá
    df.loc[m, "review_count"] = "0"
    for i in df.index[m]:
        ghi_chu[i].append("review_count=0 suy ra (thẻ không hiện số đánh giá)")
    m = df["rating_score"].isna() & num("rating_avg_detail").notna()
    df.loc[m, "rating_score"] = df.loc[m, "rating_avg_detail"]
    for i in df.index[m]:
        ghi_chu[i].append("rating_score lấy từ trang chi tiết")

    # 5. Lượt bán: thẻ không hiện "Đã bán" khi chưa bán; chỉ điền 0 khi ĐỒNG THỜI chưa có đánh giá nào
    m = dot2 & df["sold_num"].isna() & (num("review_count").fillna(-1) == 0)
    df.loc[m, "sold_num"] = "0"
    for i in df.index[m]:
        ghi_chu[i].append("sold_num=0 suy ra (không hiện 'Đã bán' và 0 đánh giá)")

    # 6. Thương hiệu: thử tìm tên thương hiệu đã biết (đợt 1 + bảng thông số đợt 2) trong tên sản phẩm
    biet = pd.concat([df.loc[~dot2, "brand"], df.loc[dot2 & df["brand"].notna(), "brand"]]).dropna()
    biet = sorted({b.strip() for b in biet if b.strip().lower() not in THUONG_HIEU_CHUNG_CHUNG and len(b.strip()) >= 3},
                  key=len, reverse=True)
    mau = [(b, re.compile(r"(?<![0-9A-Za-zÀ-ỹ])" + re.escape(b) + r"(?![0-9A-Za-zÀ-ỹ])", re.I)) for b in biet]
    n_th = 0
    for i in df.index[dot2 & df["brand"].isna()]:
        ten = str(df.at[i, "name"])
        b = next((b for b, p in mau if p.search(ten)), None)
        if b:
            df.at[i, "brand"] = b
            ghi_chu[i].append("brand tìm thấy trong tên sản phẩm")
            n_th += 1
        elif df.at[i, "co_chi_tiet"] == "1":     # có trang chi tiết nhưng không khai thương hiệu
            df.at[i, "brand"] = "No Brand"
            ghi_chu[i].append("brand=No Brand (trang chi tiết không khai thương hiệu)")

    # 7. Cột số chuẩn hóa cho toàn bộ (giống đợt 1)
    bh = df["specs_raw"].apply(lambda s: spec(s, "thời gian sử dụng pin", "battery life", "(giờ)"))
    df["battery_hours"] = df["battery_hours"].where(df["battery_hours"].notna(), bh)
    df["battery_hours_num"] = df["battery_hours"].apply(first_num)
    df.loc[pd.to_numeric(df["battery_hours_num"], errors="coerce") > 500, "battery_hours_num"] = np.nan
    df["bluetooth_version_num"] = df["bluetooth_version"].apply(first_num)
    bt = pd.to_numeric(df["bluetooth_version_num"], errors="coerce")
    df.loc[(bt < 1) | (bt > 6.5), "bluetooth_version_num"] = np.nan
    df["impedance_ohm"] = df["impedance"].apply(first_num)
    df["sold_raw"] = df["sold_raw"]          # giữ chuỗi gốc

    # 8. Đồng nhất định dạng giữa 2 đợt + cờ tai nghe / trùng lặp
    dong_nhat(df)

    # 9. Ghi chú + lưu
    df["ghi_chu_sua"] = [" | ".join(dict.fromkeys(ghi_chu[i])) for i in df.index]   # bỏ trùng, giữ thứ tự
    sau = df.isna().groupby(df["dot_thu_thap"]).mean() * 100
    df.to_csv(CSV_1500, index=False, encoding="utf-8-sig")

    cot = ["brand", "is_lazmall", "is_freeship", "in_stock", "rating_score", "review_count", "sold_num",
           "warranty", "warranty_months", "positive_seller_rating", "product_type", "bluetooth_version_num",
           "battery_hours_num", "waterproof", "impedance_ohm", "seller_id", "shop_id", "category_ids"]
    bang = pd.DataFrame({"đợt1_trước": truoc.loc["1", cot], "đợt2_trước": truoc.loc["2", cot],
                         "đợt1_sau": sau.loc["1", cot], "đợt2_sau": sau.loc["2", cot]}).round(1)
    print(f"Đã điền bảo hành cho {n_bh} dòng, thương hiệu từ tên cho {n_th} dòng.")
    print("Tỉ lệ thiếu (%) trước/sau sửa:")
    print(bang.to_string())
    print("Dòng thiếu chi tiết thật sự (cần cào lại):",
          df["detail_status"].value_counts().to_dict(),
          "→ timeout:", int((df["detail_status"] == "timeout").sum()))
    print("Đã ghi:", CSV_1500)
    tu_dien(df)


# ============================================================================
# Đồng nhất định dạng giữa đợt 1 và đợt 2 (chạy lại nhiều lần vẫn cho cùng kết quả)
# ============================================================================
COT_SO_NGUYEN = ["price", "original_price", "review_count", "sold_num", "store_sold_num", "rating_count_detail",
                 "reviews_with_media", "review_tag_repurchase", "returning_customers", "shipping_fee", "n_variants",
                 "n_promotions", "shop_age_years", "search_page", "rank_in_page", "star_1", "star_2", "star_3",
                 "star_4", "star_5", "is_lazmall", "is_freeship", "is_sponsored", "in_stock", "is_new_seller",
                 "is_authentic_guarantee", "cod_available"]
# Mọi sản phẩm đều lấy từ kết quả tìm kiếm "tai nghe ..."; chỉ coi là PHỤ KIỆN khi tên BẮT ĐẦU bằng tên phụ kiện
# (tên tai nghe thường liệt kê "đệm tai mềm", "tặng dây sạc"... như tính năng/quà tặng, không phải phụ kiện).
TU_KHOA_PHU_KIEN = re.compile(r"^\s*(?:[\[【(][^\]】)]*[\]】)]\s*)?(?:miếng đệm|mút tai|đệm tai|vỏ (?:bảo vệ|ốp|case)|ốp (?:bảo vệ|lưng|case)|"
                              r"case tai nghe|dây sạc|cáp sạc|hộp sạc thay thế|nút tai thay thế|giá treo tai nghe)", re.I)
TINH_VN = {"Hà Nội", "Hải Phòng", "Tây Ninh", "Đồng Nai", "Bắc Ninh", "Ninh Bình", "Vĩnh Long", "Đà Nẵng",
           "Bình Dương", "Cần Thơ", "Long An", "Hưng Yên", "Khánh Hòa", "Quảng Ninh", "Thái Nguyên"}


def dong_nhat(df: pd.DataFrame) -> None:
    # Thời gian thu thập: đợt 2 lưu dạng ISO UTC "...Z" → đổi về giờ Việt Nam, cùng định dạng đợt 1
    z = df["crawl_time"].fillna("").str.endswith("Z")
    if z.any():
        t = pd.to_datetime(df.loc[z, "crawl_time"], utc=True).dt.tz_convert("Asia/Ho_Chi_Minh")
        df.loc[z, "crawl_time"] = t.dt.strftime("%Y-%m-%d %H:%M:%S")
    # Số nguyên: bỏ đuôi ".0" (đợt 1 và 2 lưu khác nhau)
    for c in COT_SO_NGUYEN:
        if c in df.columns:
            v = pd.to_numeric(df[c], errors="coerce")
            df[c] = v.map(lambda x: "" if pd.isna(x) else str(int(round(x)))).replace({"": np.nan})
    # Điểm sao: đợt 1 có 3 chữ số lẻ (JSON), đợt 2 có 1 (giao diện) → làm tròn 1 chữ số như Lazada hiển thị
    for c in ("rating_score", "rating_avg_detail"):
        v = pd.to_numeric(df[c], errors="coerce").round(1)
        df[c] = v.map(lambda x: "" if pd.isna(x) else f"{x:.1f}").replace({"": np.nan})
    # Nơi gửi: chuẩn tên + nhóm chung cho 2 đợt (đợt 2 có nhãn chung "Nước ngoài", đợt 1 ghi tên nước)
    df["location"] = df["location"].replace({"Hồ Chí Minh": "Thành phố Hồ Chí Minh"})

    def nhom(x):
        if pd.isna(x):
            return np.nan
        if x == "Thành phố Hồ Chí Minh":
            return "TP.HCM"
        if x == "Hà Nội":
            return "Hà Nội"
        if x in TINH_VN:
            return "Tỉnh khác"
        return "Nước ngoài"
    df["location_nhom"] = df["location"].map(nhom)
    # Thương hiệu: thống nhất cách viết hoa/thường (lấy cách viết xuất hiện nhiều nhất)
    b = df["brand"].dropna().str.strip()
    chuan = b.groupby(b.str.lower()).agg(lambda s: s.value_counts().index[0])
    df["brand"] = df["brand"].map(lambda x: chuan.get(str(x).strip().lower(), x) if pd.notna(x) else x)
    # Cờ tai nghe: theo tên sản phẩm (danh mục do shop tự chọn, có 33 dòng chọn sai nhưng vẫn là tai nghe)
    ten = df["name"].fillna("")
    df["la_tai_nghe"] = (~ten.str.contains(TU_KHOA_PHU_KIEN)).astype(int).astype(str)
    dm = df["category_path"].fillna("")
    df["danh_muc_sai"] = ((dm != "") & ~dm.str.contains("Các loại tai nghe")).astype(int).astype(str)
    # Cờ trùng lặp: cùng tên (chuẩn hóa) + cùng shop → giữ dòng đầu, các dòng sau = 1
    khoa = ten.str.lower().str.replace(r"\s+", " ", regex=True).str.strip() + "||" + df["seller_name"].fillna("").str.strip()
    co_shop = df["seller_name"].notna()
    df["trung_lap"] = (khoa.duplicated(keep="first") & co_shop).astype(int).astype(str)


# ============================================================================
# Từ điển dữ liệu cho bộ 1550 dòng
# ============================================================================
NGUON = {  # nguồn lấy của từng nhóm cột
    "listing": "Trang tìm kiếm (đợt 1: JSON; đợt 2: chữ trên thẻ sản phẩm)",
    "detail": "Trang chi tiết sản phẩm",
    "suy_ra": "Tính/suy ra khi xử lý",
    "meta": "Thông tin quá trình thu thập",
}
KHONG_PHAN_TICH = {"crawl_time", "search_page", "rank_in_page", "item_id", "sku_id", "brand_id", "category_ids",
                   "seller_id", "shop_id", "url", "discount_raw", "sold_raw", "store_sold_raw", "seller_tags_raw",
                   "review_tags_raw", "specs_raw", "detail_status", "detail_time", "ghi_chu_sua", "is_sponsored",
                   "in_stock", "is_freeship", "chat_response_rate", "star_1", "star_2", "star_3", "star_4", "star_5",
                   "n_promotions", "cod_available", "delivery_time", "variant_names", "model", "dot_thu_thap"}
MO_TA_THEM = {
    "search_query": "Từ khóa tìm kiếm đã dùng để tìm ra sản phẩm",
    "dot_thu_thap": "Đợt thu thập: 1 = 444 sản phẩm (13/11), 2 = 1106 sản phẩm mở rộng (19–28/11)",
    "co_chi_tiet": "1 = đã lấy được trang chi tiết, 0 = chỉ có dữ liệu trang tìm kiếm",
    "ghi_chu_sua": "Các giá trị được điền/suy ra khi sửa dữ liệu đợt 2 (minh bạch nguồn)",
    "location_nhom": "Nhóm nơi gửi hàng: TP.HCM / Hà Nội / Tỉnh khác / Nước ngoài",
    "la_tai_nghe": "1 = sản phẩm là tai nghe (theo tên), 0 = phụ kiện/không phải tai nghe",
    "danh_muc_sai": "1 = shop chọn danh mục không thuộc 'Các loại tai nghe'",
    "trung_lap": "1 = trùng tên + shop với một dòng phía trên (nên bỏ khi phân tích)",
    "shop_age_years": "Số năm shop hoạt động (giao diện)",
    "reviews_with_media": "Số đánh giá có hình/video",
    "review_tag_repurchase": "Số đánh giá gắn nhãn 'Khách đã mua lại'",
    "review_tags_raw": "Nhãn đánh giá (chuỗi gốc)",
    "battery_hours_num": "Thời lượng pin (giờ, số)",
    "bluetooth_version_num": "Phiên bản Bluetooth (số)",
    "impedance_ohm": "Trở kháng (ohm, số)",
    "warranty_months": "Thời gian bảo hành (tháng, số; 0 = không bảo hành)",
}


def tu_dien(df: pd.DataFrame) -> None:
    duong_dan = os.path.join(RAW, "data_dictionary_lazada.csv")
    sao_luu = os.path.join(RAW, "details_dom", "data_dictionary_lazada_444.csv")
    cu = pd.read_csv(duong_dan, encoding="utf-8-sig") if os.path.exists(duong_dan) else pd.DataFrame(columns=["cot"])
    if os.path.exists(duong_dan) and not os.path.exists(sao_luu):
        shutil.copy(duong_dan, sao_luu)
    mo_ta_cu = dict(zip(cu.get("cot", []), cu.get("mo_ta", [])))
    cot_listing = list(df.columns[:26])
    cot_detail = set(df.columns[26:df.columns.get_loc("specs_raw") + 1]) | {"shop_age_years", "reviews_with_media",
                                                                              "review_tag_repurchase", "review_tags_raw"}
    rows = []
    for c in df.columns:
        if c in ("crawl_time", "search_page", "rank_in_page", "detail_status", "detail_time", "dot_thu_thap",
                 "co_chi_tiet", "ghi_chu_sua", "search_query"):
            nguon = NGUON["meta"]
        elif c in cot_listing:
            nguon = NGUON["listing"]
        elif c in cot_detail:
            nguon = NGUON["detail"]
        else:
            nguon = NGUON["suy_ra"]
        s = df[c]
        so = pd.to_numeric(s, errors="coerce")
        kieu = "số" if so.notna().sum() >= 0.9 * s.notna().sum() and s.notna().any() else "chữ"
        if kieu == "số" and set(so.dropna().unique()) <= {0, 1}:
            kieu = "0/1"
        mt = MO_TA_THEM.get(c) or mo_ta_cu.get(c, "")
        rows.append({"cot": c, "mo_ta": mt if isinstance(mt, str) else "", "nguon": nguon, "kieu": kieu,
                     "pct_thieu_dot1": round(s[df["dot_thu_thap"] == "1"].isna().mean() * 100, 1),
                     "pct_thieu_dot2": round(s[df["dot_thu_thap"] == "2"].isna().mean() * 100, 1),
                     "pct_thieu_tong": round(s.isna().mean() * 100, 1),
                     "dung_phan_tich": "không" if c in KHONG_PHAN_TICH else "có",
                     "vi_du": str(s.dropna().iloc[0])[:40] if s.notna().any() else ""})
    pd.DataFrame(rows).to_csv(duong_dan, index=False, encoding="utf-8-sig")
    print("Đã ghi từ điển dữ liệu:", duong_dan)


LENH = {"hoan-thien-dot1": hoan_thien_dot1, "gop-dot2": gop_dot2, "sua-loi": sua_loi_dot2}

if __name__ == "__main__":
    lenh = sys.argv[1] if len(sys.argv) > 1 else ""
    if lenh == "chi-tiet-dot1":
        gop_chi_tiet_dot1(sys.argv[2:])
    elif lenh in LENH:
        LENH[lenh]()
    else:
        print(__doc__)
