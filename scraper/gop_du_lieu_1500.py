# -*- coding: utf-8 -*-
"""
Gộp bộ dữ liệu mở rộng ~1500 sản phẩm (đợt thu thập 19/11/2026).

Đầu vào:
  - data/raw/lazada_tai_nghe_1500.csv            : 444 dòng cũ (đã có chi tiết)
  - data/raw/lazada_listing_moi_1106.json        : 1106 sản phẩm mới đọc từ trang tìm kiếm
                                                   (chuỗi chữ trên thẻ sản phẩm: tên | giá | giảm | đã bán | (số đánh giá) | nơi gửi)
  - data/raw/details_dom/lz1500_chitiet_*.json   : chi tiết đọc từ giao diện trang sản phẩm (lazada_detail_dom.js)
Đầu ra: cập nhật data/raw/lazada_tai_nghe_1500.csv (file gốc lazada_tai_nghe.csv không bị đụng tới).

Chạy lại được nhiều lần: dòng đã có thì không thêm lại; kết quả chi tiết "ok" không bị ghi đè bởi "timeout".
Cách dùng: python gop_du_lieu_1500.py
"""
import csv, glob, json, os, re, sys
from collections import Counter
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from merge_dom_details import parse_dom              # noqa: E402
from lazada_scraper import parse_count, parse_pct    # noqa: E402
import hoan_thien_du_lieu as ht                       # noqa: E402

RAW = os.path.join(HERE, "..", "data", "raw")
CSV = os.path.join(RAW, "lazada_tai_nghe_1500.csv")
LISTING = os.path.join(RAW, "lazada_listing_moi_1106.json")
DETAILS = sorted(glob.glob(os.path.join(RAW, "details_dom", "lz1500_chitiet_b*.json")),
                 key=lambda p: int(re.search(r"_b(\d+)", p).group(1)))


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


def main():
    with open(CSV, encoding="utf-8-sig", newline="") as f:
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

    tmp = CSV + ".tmp"
    with open(tmp, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in cols})
    os.replace(tmp, CSV)

    # 3. cột số chuẩn hóa (giống hoan_thien_du_lieu.py)
    import pandas as pd
    df = pd.read_csv(CSV, encoding="utf-8-sig", dtype={"item_id": str, "sku_id": str, "seller_id": str,
                                                        "shop_id": str, "brand_id": str})
    bh = df["specs_raw"].apply(lambda s: ht.spec(s, "thời gian sử dụng pin", "battery life", "(giờ)"))
    df["battery_hours"] = bh.where(bh.notna(), None)
    df["battery_hours_num"] = df["battery_hours"].apply(ht.first_num)
    df.loc[df["battery_hours_num"] > 500, "battery_hours_num"] = None
    df["bluetooth_version_num"] = df["bluetooth_version"].apply(ht.first_num)
    df.loc[(df["bluetooth_version_num"] < 1) | (df["bluetooth_version_num"] > 6.5), "bluetooth_version_num"] = None
    df["impedance_ohm"] = df["impedance"].apply(ht.first_num)
    df["warranty_months"] = df["warranty"].apply(ht.warranty_months)
    df.to_csv(CSV, index=False, encoding="utf-8-sig")

    print("Thêm mới:", added, "| file chi tiết:", len(DETAILS), "| kết quả đọc:", dict(upd))
    print("Kích thước:", df.shape, "| item_id trùng:", df["item_id"].duplicated().sum())
    print("detail_status:", df["detail_status"].value_counts().to_dict())


if __name__ == "__main__":
    main()
