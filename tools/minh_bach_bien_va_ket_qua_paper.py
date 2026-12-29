# -*- coding: utf-8 -*-
"""
minh_bach_bien_va_ket_qua_paper.py – Minh bạch biến đưa vào mô hình OLS M2c và kết quả của nó.

Chạy ở thư mục gốc repo:
    python -X utf8 tools/minh_bach_bien_va_ket_qua_paper.py                  # bảng + hình (đọc lại CSV độ quan trọng đã có)
    python -X utf8 tools/minh_bach_bien_va_ket_qua_paper.py --do-quan-trong  # tính lại cả permutation importance (chậm hơn)

Đầu ra: paper/bang/bang_dong_chay_bien_80_66_28_21.csv, bang_giai_thich_*.csv, bang_minh_bach_*.csv,
        paper/hinh/fig_05_*, fig_06_*.
Hai bộ biến: tên file có hậu tố _bo_phi_ship là bộ 20 biến (KẾT QUẢ CHÍNH của paper, nhóm trưởng chốt 29/12/2026);
không hậu tố là 21 biến M2c của đồ án, giữ để đối chiếu. Quy ước này giống hình 3 và các bảng bang_so_sanh_*.
Script chỉ ĐỌC data/, Model/, models/; không ghi nhật ký thí nghiệm. Các số đã công bố được tái lập bằng assert
trước khi tính bất cứ thứ gì mới; nếu lệch thì script dừng.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import sparse, stats

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))
import academic_style as st  # noqa: E402
import dac_trung as dt  # noqa: E402
from mo_hinh_gia import BienSo, HoiQuyTuyenTinh, HopDen, KhoCongThuc, MauCongThuc  # noqa: E402

BANG, HINH = GOC / "paper" / "bang", GOC / "paper" / "hinh"
BO_SHIP, DUOI_20 = ("phi_ship_chan",), "_bo_phi_ship"            # bộ 20 biến = M2c bỏ phí vận chuyển
SO_LAN_SHOP, SO_FOLD, SO_BOOT, SO_LUONG = 10, 5, 1999, 2


def ghi(d: pd.DataFrame, ten: str) -> None:
    BANG.mkdir(parents=True, exist_ok=True)
    d.to_csv(BANG / f"{ten}.csv", index=False, encoding="utf-8-sig", float_format="%.6g")
    print(f"  ghi {ten}.csv {d.shape}")


# =====================================================================================================
# 0. Dữ liệu, công thức, ma trận thiết kế
# =====================================================================================================
THO = pd.read_csv(GOC / "data/raw/lazada_tai_nghe_1500.csv", low_memory=False)
SACH = pd.read_csv(GOC / "data/clean/lazada_tai_nghe_clean.csv")
ABT = pd.read_csv(GOC / "data/data_model/lazada_tai_nghe_abt.csv")
KHO = KhoCongThuc.tai(str(GOC / "models/kho_cong_thuc.json"))
CT = KHO.lay("M2c_gon_chan_ship")
CT_M2 = KHO.lay("M2_day_du")
BIEN = [b.ten for b in CT.danh_sach_bien]
BIEN_TV = [b.ten for b in CT.danh_sach_bien if b.loai == "so" and b.xu_ly_thieu == "trung_vi"]
BIEN_CO = [b.ten for b in CT.danh_sach_bien if b.loai == "so" and b.xu_ly_thieu != "trung_vi"]
BIEN_PL = {b.ten: b.muc_tham_chieu for b in CT.danh_sach_bien if b.loai == "phan_loai"}
# Tên ngắn "biến = mức", đúng thứ tự patsy (phân loại trước, rồi biến số; mức xếp theo thứ tự chữ)
COT_TK = [f"{b} = {m}" for b, tc in BIEN_PL.items() for m in sorted(ABT[b].unique()) if m != tc] + BIEN_TV + BIEN_CO


def ten_ngan(t: str) -> str:
    k = re.match(r"C\((\w+), Treatment\(.*?\)\)\[T\.(.*)\]$", t.strip())
    return f"{k.group(1)} = {k.group(2)}" if k else t.strip()


def thiet_ke(df: pd.DataFrame, trung_vi: dict, bo: tuple = ()) -> pd.DataFrame:
    """29 cột (không có hệ số chặn), thứ tự như patsy. bo = tên biến gốc bị bỏ."""
    cot = {}
    for t in COT_TK:
        b, _, m = t.partition(" = ")
        if b in bo:
            continue
        cot[t] = (df[b] == m).astype(float) if m else df[b].fillna(trung_vi.get(b, np.nan)).astype(float)
    return pd.DataFrame(cot, index=df.index)


def hoc_trung_vi(df: pd.DataFrame) -> dict:
    return {c: float(df[c].median()) for c in BIEN_TV}


def ols_du_doan(a: pd.DataFrame, b: pd.DataFrame, bo: tuple = (), them=None) -> np.ndarray:
    """Khớp OLS trên a (trung vị học từ a), dự đoán log10 giá cho b. them = hàm(df) → các cột bổ sung."""
    tv = hoc_trung_vi(a)

    def mt(d):
        X = [np.ones(len(d)), thiet_ke(d, tv, bo).values]
        if them is not None:
            X.append(them(d))
        return np.column_stack(X)
    he_so = np.linalg.lstsq(mt(a), a.log_price.values, rcond=None)[0]
    return mt(b) @ he_so


def r2(y, p) -> float:
    y, p = np.asarray(y, float), np.asarray(p, float)
    return float(1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum())


def sai_pct(phan_du) -> np.ndarray:
    """max(thật/dự đoán, dự đoán/thật) − 1, đơn vị % (cùng định nghĩa mo_hinh_gia.chi_so)."""
    return (10 ** np.abs(np.asarray(phan_du, float)) - 1) * 100


def fold_shop(shop: pd.Series, lan: int) -> np.ndarray:
    """Xếp cả shop vào 5 fold, đúng cách của MoHinhGia.cross_validation (tất định, không phụ thuộc phiên bản sklearn)."""
    ds = np.sort(shop.unique())
    f = np.random.RandomState(lan).permutation(len(ds)) % SO_FOLD
    return shop.map(dict(zip(ds, f))).values


def cv_shop(df: pd.DataFrame, **kw) -> np.ndarray:
    """R² trung bình 5 fold của từng lần lặp (cùng định nghĩa với số 0,573 đã công bố)."""
    d = df.reset_index(drop=True)
    out = []
    for lan in range(SO_LAN_SHOP):
        f = fold_shop(d.seller_name, lan)
        out.append(np.mean([r2(d.log_price[f == i], ols_du_doan(d[f != i], d[f == i], **kw)) for i in range(SO_FOLD)]))
    return np.array(out)


def pct(b):
    return (10 ** np.asarray(b, float) - 1) * 100


# =====================================================================================================
# 1. Ước lượng: HC3, cụm theo shop (CR1, t với G−1 bậc tự do), wild cluster bootstrap
# =====================================================================================================
def wild_cluster_p(X: np.ndarray, y: np.ndarray, cum: np.ndarray, so_boot: int = SO_BOOT, seed: int = 42) -> np.ndarray:
    """p-value hai phía của wild cluster restricted bootstrap (trọng số Rademacher, áp H0: beta_j = 0 cho từng j).
    X có cột hằng ở vị trí 0; trả về p cho các cột 1..k."""
    rng = np.random.default_rng(seed)
    ma, g = np.unique(cum, return_inverse=True)
    S = sparse.csr_matrix((np.ones(len(g)), (g, np.arange(len(g)))), shape=(len(ma), len(g)))
    Pinv = np.linalg.pinv(X)
    b = Pinv @ y
    e = y - X @ b
    W = rng.choice([-1.0, 1.0], size=(len(ma), so_boot))[g]
    ps = []
    for j in range(1, X.shape[1]):
        a = Pinv[j]
        t0 = abs(b[j]) / np.sqrt(((S @ (a * e)) ** 2).sum())
        Xr = np.delete(X, j, axis=1)
        ur = y - Xr @ np.linalg.lstsq(Xr, y, rcond=None)[0]
        E = ur[:, None] * W
        bs = Pinv @ E
        es = E - X @ bs
        tb = np.abs(bs[j]) / np.sqrt((np.asarray(S @ (a[:, None] * es)) ** 2).sum(axis=0))
        ps.append((1 + (tb >= t0).sum()) / (so_boot + 1))
    return np.array(ps)


def uoc_luong(df: pd.DataFrame, bo: tuple = (), boot: bool = False):
    """OLS M2c trên df. Trả về (bảng hệ số, kết quả statsmodels). Cột hằng số trong df bị bỏ (hệ số không xác định)."""
    import statsmodels.api as sm
    d = df.reset_index(drop=True)
    X = thiet_ke(d, hoc_trung_vi(d), bo)
    X = X.loc[:, X.nunique() > 1]
    kq = sm.OLS(d.log_price, sm.add_constant(X)).fit()
    ma = pd.factorize(d.seller_name)[0]
    hc3 = kq.get_robustcov_results("HC3")
    cl = kq.get_robustcov_results("cluster", groups=ma, use_t=True)
    out = pd.DataFrame({"beta": kq.params})
    for ten, r in (("hc3", hc3), ("cum", cl)):
        ci = np.asarray(r.conf_int())
        out[f"se_{ten}"], out[f"p_{ten}"] = np.asarray(r.bse), np.asarray(r.pvalues)
        out[f"b_duoi_{ten}"], out[f"b_tren_{ten}"] = ci[:, 0], ci[:, 1]
        out[f"pct_duoi_{ten}"], out[f"pct_tren_{ten}"] = pct(ci[:, 0]), pct(ci[:, 1])
    out.insert(1, "pct", pct(out.beta))
    if boot:
        out["p_wild"] = np.r_[np.nan, wild_cluster_p(sm.add_constant(X).values, d.log_price.values, d.seller_name.values)]
    return out, kq


def f_chung(kq, cot_cua_bien: list[str], groups=None) -> float:
    """p của F-test chung cho mọi hệ số của một biến, HC3 hoặc cụm theo shop."""
    ten = list(kq.params.index)
    R = np.zeros((len(cot_cua_bien), len(ten)))
    for i, c in enumerate(cot_cua_bien):
        R[i, ten.index(c)] = 1
    r = kq.get_robustcov_results("HC3") if groups is None else kq.get_robustcov_results("cluster", groups=groups, use_t=True)
    return float(r.f_test(R).pvalue)


# =====================================================================================================
# 2. Tái lập số đã công bố (dừng nếu lệch)
# =====================================================================================================
TAP = {c: (ABT[ABT[c] == "train"].reset_index(drop=True), ABT[ABT[c] == "test"].reset_index(drop=True)) for c in dt.COT_CHIA}


def tai_lap() -> pd.DataFrame:
    hang = []

    def kt(ten, moi, cu, so_le):
        khop = round(moi, so_le) == cu
        hang.append({"chi_so": ten, "gia_tri_tinh_lai": moi, "gia_tri_da_cong_bo": cu, "khop": khop})
        assert khop, f"KHÔNG tái lập được {ten}: {moi} so với {cu}"
    tr, te = TAP["tap"]
    m = HoiQuyTuyenTinh(CT).huan_luyen(tr)                       # đường tính gốc của nhóm (patsy + statsmodels)
    bh = m.bang_he_so("HC3")
    bh.index = [ten_ngan(i) for i in bh.index]
    assert list(bh.index) == ["Intercept"] + COT_TK and len(bh) == 30
    kt("Thương hiệu lớn, % thay đổi giá", bh.pct_thay_doi_gia["brand_group = Thương hiệu lớn"], 131.4, 1)
    kt("Mượn tên hãng lớn, % thay đổi giá", bh.pct_thay_doi_gia["name_mentions_big_brand"], 116.3, 1)
    kt("Bảo hành từ 12 tháng, % thay đổi giá", bh.pct_thay_doi_gia["warranty_group = ≥ 12 tháng"], 57.3, 1)
    kt("VIF lớn nhất", m.vif().vif.max(), 2.44, 2)
    kt("Số hệ số chặn + dốc", len(bh), 30, 0)
    for cot, (r, ss) in {"tap": (0.562, 45.7), "tap_shop": (0.478, 61.3)}.items():
        a, b = TAP[cot]
        kq = HoiQuyTuyenTinh(CT).huan_luyen(a).danh_gia(b, None, k_fold=0, ghi_nhat_ky=False)
        kt(f"R² log10 test {cot}", kq["r2_log"], r, 3)
        kt(f"Sai số trung vị % test {cot}", kq["sai_so_trung_vi_pct"], ss, 1)
        assert np.isclose(kq["r2_log"], r2(b.log_price, ols_du_doan(a, b)))   # đường tính của script này = đường gốc
    cv = cv_shop(tr)
    kt("R² CV theo shop trên train (10 lần lặp)", cv.mean(), 0.573, 3)
    # bảng hệ số tính bằng ma trận của script này phải trùng bảng gốc, và bảng toàn mẫu trùng Model/trong_so_ols_M2c_v1.csv
    u, _ = uoc_luong(tr)
    assert np.allclose(u.beta.values, bh.he_so.values) and np.allclose(u.p_hc3.values, bh.p_value.values)
    luu = pd.read_csv(GOC / "Model/trong_so_ols_M2c_v1.csv", index_col=0)
    luu.index = [ten_ngan(i) for i in luu.index]
    u, _ = uoc_luong(ABT)
    assert np.allclose(u.beta.values[1:], luu.he_so.reindex(u.index[1:]).values)
    return pd.DataFrame(hang)


# =====================================================================================================
# 3. Dòng chảy biến 80 → 66 → 42 → 28 → 21 → 30
# =====================================================================================================
NB1, NB4, NB5, DTP = "notebooks/01", "notebooks/04", "notebooks/05", "src/dac_trung.py"
SUY = "suy ra từ code (COLS ở notebooks/01 mục B.12 không ghi lý do riêng)"
HANG_SO, THIEU15 = "hằng số hoặc rỗng sau khi lọc dòng", "có dữ liệu dưới 15% số dòng"
# cột thô không còn tên trong tập sạch: (cách xử lý, lý do, nguồn)
BO_THO = {
    "crawl_time": ("đổi tên → crawl_time_vn", "thống nhất giờ Việt Nam", f"{NB1} B.4"),
    "detail_time": ("thay bằng detail_lag_hours", "mốc thời gian phụ trợ; ở đợt 2 không phải giờ mở trang thật nên không dùng làm bằng chứng", f"{NB1} B.4"),
    "battery_hours_num": ("đổi tên → battery_hours_clean", "giá trị ngoài [2; 100] giờ đặt trống", f"{NB1} B.9"),
    "rating_avg_detail": ("đổi tên → rating_score", "chọn cặp đánh giá của trang chi tiết cho cả hai đợt", f"{NB1} B.7"),
    "rating_count_detail": ("đổi tên → review_count", "chọn cặp đánh giá của trang chi tiết cho cả hai đợt", f"{NB1} B.7"),
    "product_type": ("thay bằng product_group", "gộp nhóm nhỏ, gán lại tin sai danh mục", f"{NB1} B.10.1"),
    "location": ("thay bằng location_group", "gộp thành 4 nơi gửi", f"{NB1} B.10.3"),
    "location_nhom": ("thay bằng location_group", "nhãn nhóm tính sẵn khi sửa lỗi; notebook tự gộp lại từ location", SUY),
    "waterproof": ("thay bằng waterproof_group", "trộn 'Có' với mã IP nên gộp thành 3 nhóm", f"{NB1} B.10.3"),
    "warranty_type": ("thay bằng has_warranty", "dùng để suy ra có/không bảo hành", f"{NB1} B.10.3"),
    "warranty": ("đã tách thành warranty_months", "chuỗi thô, đã có cột số tương ứng", f"{NB1} A.1"),
    "bluetooth_version": ("đã tách thành bluetooth_version_num", "chuỗi thô, đã có cột số tương ứng", f"{NB1} A.1"),
    "battery_hours": ("đã tách thành battery_hours_num", "chuỗi thô, đã có cột số tương ứng", f"{NB1} A.1"),
    "impedance": ("đã tách thành impedance_ohm", "chuỗi thô, đã có cột số tương ứng", f"{NB1} A.1"),
    "response_time_raw": ("đã tách thành response_minutes", "tách số phút từ chuỗi", f"{NB1} B.10.3"),
    "sold_raw": ("đã tách thành sold_num, sold_is_rounded", "chuỗi thô, đã có cột số tương ứng", f"{NB1} B.6"),
    "discount_raw": ("đã tách thành discount_pct", "chuỗi thô, đã có cột số tương ứng", f"{NB1} A.1"),
    "store_sold_raw": ("đã tách thành store_sold_num", "chuỗi thô, đã có cột số tương ứng", f"{NB1} A.1"),
    "seller_tags_raw": ("bỏ", "chuỗi thô, đã tách thành các cột số của shop", f"{NB1} A.1"),
    "ghi_chu_sua": ("thay bằng lazmall_inferred, brand_missing", "nhật ký sửa lỗi, chỉ dùng để tạo cờ", f"{NB1} B.8, B.10.2"),
    "danh_muc_sai": ("thay bằng miscategorized", "notebook tự xác định lại từ product_type", f"{NB1} B.10.1"),
    "category_path": ("bỏ", "chỉ dùng để soát sản phẩm sai danh mục", f"{NB1} B.2"),
    "driver_type": ("bỏ", "gần như chỉ một giá trị, phần còn lại khai không đáng tin", f"{NB1} B.10.3 (ghi chú)"),
    "delivery_time": ("bỏ", "phụ thuộc địa chỉ người xem và ngày thu thập", f"{NB1} B.10.3 (ghi chú)"),
    "returning_customers": ("bỏ", "trùng ý với repurchase_rate", f"{NB1} B.10.3 (ghi chú)"),
    **{c: ("bỏ", "chuỗi thô, không dùng trực tiếp", f"{NB1} B.10.3 (ghi chú)")
       for c in ("model", "variant_names", "specs_raw", "review_tags_raw")},
    **{c: ("bỏ", HANG_SO, f"{NB1} B.3") for c in ("is_sponsored", "in_stock", "chat_response_rate", "is_new_seller",
                                                  "co_chi_tiet", "la_tai_nghe", "trung_lap")},
    **{c: ("bỏ", THIEU15, f"{NB1} B.3") for c in ("star_1", "star_2", "star_3", "star_4", "star_5", "connection",
                                                  "cod_available", "n_promotions")},
    **{c: ("bỏ", "mã định danh nội bộ của Lazada", SUY) for c in ("sku_id", "brand_id", "seller_id", "shop_id")},
    "category_ids": ("bỏ", "mã danh mục, trùng product_type", SUY),
    "rank_in_page": ("bỏ", "vị trí trên trang tìm kiếm, thông tin của quá trình cào", SUY),
    "is_freeship": ("bỏ", "không có lý do trong notebook; trùng với việc có hiện phí vận chuyển", SUY),
}
# cột sạch mới tạo: (từ cột nào, nguồn)
TAO_SACH = {
    "crawl_time_vn": ("crawl_time (đổi tên)", "B.4"), "detail_lag_hours": ("detail_time, crawl_time", "B.4"),
    "product_group": ("product_type, name", "B.10.1"), "miscategorized": ("product_type", "B.10.1"),
    "brand_group": ("brand", "B.10.2"), "has_brand": ("brand", "B.10.2"), "brand_missing": ("brand, ghi_chu_sua", "B.10.2"),
    "name_mentions_big_brand": ("name, brand", "B.10.2"), "location_group": ("location", "B.10.3"),
    "is_overseas": ("location", "B.10.3"), "lazmall_inferred": ("is_lazmall, ghi_chu_sua", "B.8"),
    "waterproof_group": ("waterproof", "B.10.3"), "has_warranty": ("warranty_type, warranty_months", "B.10.3"),
    "log_price": ("price", "B.5"), "has_discount": ("discount_pct", "B.5"), "price_outlier": ("log_price", "B.5"),
    "log_sold": ("sold_num", "B.6"), "has_sold": ("sold_num", "B.6"), "sold_is_rounded": ("sold_raw", "B.6"),
    "log_reviews": ("rating_count_detail", "B.7"), "has_reviews": ("rating_count_detail", "B.7"),
    "log_store_sold": ("store_sold_num", "B.10.3"), "has_shop_age": ("shop_age_years", "B.10.3"),
    "response_minutes": ("response_time_raw", "B.10.3"), "battery_hours_clean": ("battery_hours_num (đổi tên)", "B.9"),
    "has_battery": ("battery_hours_clean", "B.9"), "battery_claim_invalid": ("battery_hours_num", "B.9"),
    "waterproof_ip": ("waterproof", "B.10.3"), "has_waterproof_info": ("waterproof", "B.10.3"),
    "has_warranty_months": ("warranty_months", "B.10.3"), "n_variants_capped": ("n_variants", "B.9"),
    "so_thong_so_khai": ("5 cột thông số", "B.11"),
    **{c: ("name", "B.11") for c in ("kw_anc", "kw_ai_dich", "kw_man_hinh_led", "kw_gaming", "kw_chinh_hang")},
}
TAO_ABT = {
    "has_bluetooth": "bluetooth_version_num", "has_ship_rate": "ship_on_time_rate", "has_rating": "rating_score",
    "warranty_group": "warranty_months", "brand_lazmall": "brand_group, is_lazmall",
    "phi_ship_100k": "shipping_fee (đổi tên, đổi đơn vị)", "phi_ship_chan": "phi_ship_100k (chặn trên ở 1,0)",
    "tap": "chia ngẫu nhiên phân tầng", "tap_shop": "chia theo shop",
}
# cột sạch không vào ABT mà BIEN_LOAI không nêu tên
BO_SACH = {
    "brand": "đã gộp thành brand_group", "url": "định danh, không phải đặc trưng", "search_query": "thông tin của quá trình cào",
    "detail_status": "thông tin của quá trình cào", "miscategorized": "cờ kiểm soát chất lượng dữ liệu",
    "has_brand": "đã nằm trong brand_group", "brand_missing": "cờ kiểm soát chất lượng dữ liệu",
    "is_overseas": "đã nằm trong location_group", "sold_num": "thay bằng log_sold", "sold_is_rounded": "cờ kiểm soát chất lượng dữ liệu",
    "review_count": "thay bằng log_reviews", "store_sold_num": "thay bằng log_store_sold",
    "battery_claim_invalid": "cờ kiểm soát chất lượng dữ liệu", "has_waterproof_info": "đã nằm trong waterproof_group",
    "has_warranty_months": "đã nằm trong warranty_group (mức 'Không rõ')", "n_variants": "thay bằng n_variants_capped",
}
PHU_ABT = {
    "item_id": "định danh", "name": "định danh", "seller_name": "định danh, dùng làm cụm và để chia theo shop",
    "price": "thang gốc của biến mục tiêu", "log_price": "BIẾN MỤC TIÊU", "dot_thu_thap": "phân tầng và kiểm tra độ vững",
    "price_outlier": "kiểm tra độ vững", "lazmall_inferred": "kiểm tra độ vững", "brand_lazmall": "chỉ dùng cho công thức tương tác",
    "warranty_months": "đã thay bằng warranty_group", "phi_ship_100k": "đơn vị trung gian của phí vận chuyển (dùng trong M2)",
    "tap": "chỉ số chia tập", "tap_shop": "chỉ số chia tập",
}


def dong_chay(p_loai: pd.Series) -> pd.DataFrame:
    loai = {}                                                      # BIEN_LOAI có khóa gộp nhiều tên
    for k, v in dt.BIEN_LOAI.items():
        for c in k.split(", "):
            loai[c] = v
    thu_tu = list(dict.fromkeys([*THO.columns, *SACH.columns, *ABT.columns]))
    hang = []
    for c in thu_tu:
        o80, o66, o42 = c in THO, c in SACH, c in ABT
        o28 = c in dt.DAC_TRUNG
        o21 = c in BIEN
        cot_tk = [t for t in COT_TK if t.split(" = ")[0] == c] if o21 else []
        if o80:
            loai_cot, tu = "cột gốc", ""
            if c in ("rating_score", "review_count"):
                loai_cot = "cột gốc, đổi nguồn"
                tu = {"rating_score": "rating_avg_detail", "review_count": "rating_count_detail"}[c] + " (thay giá trị trang tìm kiếm)"
        elif o66:
            tu, muc = TAO_SACH[c]
            loai_cot = "đổi tên" if "đổi tên" in tu else "tạo mới"
        else:
            tu = TAO_ABT[c]
            loai_cot = "đổi tên" if "đổi tên" in tu else "tạo mới"
        # điểm dừng và lý do
        if o80 and not o66:
            qd, ly, ng = BO_THO[c]
            dung = "80 → 66"
        elif o66 and not o42:
            dung, qd = "66 → 42", "loại"
            ly, ng = (loai[c], f"{DTP} BIEN_LOAI") if c in loai else (BO_SACH[c], "suy ra từ code (COT_XUAT không ghi lý do riêng)")
        elif o28 and not o21:
            dung = "28 → 21"
            if c == "shipping_fee":
                qd, ly, ng = "thay bằng phi_ship_chan", "chặn trên ở 100 nghìn đồng để tránh ngoại suy", f"{NB5} mục 3.4"
            else:
                qd, ly, ng = "loại", f"F-test HC3 trong M2 trên train: p = {p_loai[c]:.3f} ≥ 0,05".replace(".", ","), f"{NB5} mục 3.2"
        elif o21:
            dung, qd = "đi đến cuối", "GIỮ trong M2c"
            if c == "phi_ship_chan":
                ly, ng = "thay shipping_fee khi chuyển từ M2b sang M2c; bỏ ở bộ 20 biến của paper vì làm lộ giá ở shop lớn nhất", f"{NB5} mục 3.4; paper/MINH_BACH_BIEN_VA_KET_QUA.md mục 5"
            elif c in ("has_bluetooth", "has_ship_rate", "has_rating", "has_sold"):
                ly, ng = "cờ khuyết đi cùng biến giá trị được giữ" + f" (p riêng = {p_loai[c]:.3f})".replace(".", ","), f"{NB5} mục 3.2"
            else:
                ly, ng = f"F-test HC3 trong M2 trên train: p = {p_loai[c]:.2g} < 0,05".replace(".", ","), f"{NB5} mục 3.2"
        else:
            dung, qd, ly, ng = "42 (không phải ứng viên)", "giữ trong ABT, không vào mô hình", PHU_ABT[c], f"{DTP} COT_THONG_TIN / COT_PHU / COT_CHIA"
        hang.append({"cot": c, "loai_cot": loai_cot, "tao_tu": tu, "trong_80_tho": int(o80), "trong_66_sach": int(o66),
                     "trong_42_abt": int(o42), "trong_28_ung_vien": int(o28), "trong_21_m2c": int(o21), "trong_20_paper": int(o21 and c not in BO_SHIP),
                     "so_cot_thiet_ke": len(cot_tk), "ten_cot_thiet_ke": "; ".join(cot_tk),
                     "diem_dung": dung, "quyet_dinh": qd, "ly_do": ly, "nguon_ly_do": ng})
    hang.append({"cot": "(hệ số chặn)", "loai_cot": "tạo mới", "tao_tu": "công thức hồi quy", "trong_80_tho": 0, "trong_66_sach": 0,
                 "trong_42_abt": 0, "trong_28_ung_vien": 0, "trong_21_m2c": 0, "trong_20_paper": 0, "so_cot_thiet_ke": 1, "ten_cot_thiet_ke": "Intercept",
                 "diem_dung": "đi đến cuối", "quyet_dinh": "GIỮ trong M2c", "ly_do": "mức log10 giá tại điểm gốc", "nguon_ly_do": "src/mo_hinh_gia.py"})
    d = pd.DataFrame(hang)
    dem = d[["trong_80_tho", "trong_66_sach", "trong_42_abt", "trong_28_ung_vien", "trong_21_m2c", "so_cot_thiet_ke"]].sum().tolist()
    assert dem == [80, 66, 42, 28, 21, 30] and d.trong_20_paper.sum() == 20, dem
    assert dem[:3] == [THO.shape[1], SACH.shape[1], ABT.shape[1]] and d.cot.is_unique
    assert set(BIEN) - set(dt.DAC_TRUNG) == {"phi_ship_chan"} and "shipping_fee" not in BIEN
    assert d.ly_do.notna().all()
    print("  mốc:", dem, "| cột khác nhau từng xuất hiện:", len(d) - 1, "|", d.loc[:, "loai_cot"].value_counts().to_dict())
    print("  80→66: mang sang", int((d.trong_80_tho & d.trong_66_sach).sum()), ", dừng", int((d.trong_80_tho & ~d.trong_66_sach.astype(bool)).sum()),
          ", thêm", int((~d.trong_80_tho.astype(bool) & d.trong_66_sach).sum()),
          "| 66→42: mang sang", int((d.trong_66_sach & d.trong_42_abt).sum()), ", dừng", int((d.trong_66_sach & ~d.trong_42_abt.astype(bool)).sum()),
          ", thêm", int((~d.trong_66_sach.astype(bool) & d.trong_42_abt).sum()))
    return d


# =====================================================================================================
# 4. Mô tả 21 biến (nhãn, đơn vị, lý lẽ, dấu kỳ vọng). Dấu kỳ vọng theo lý lẽ kinh tế, KHÔNG đăng ký trước.
# =====================================================================================================
# biến: (vi, en, nhóm, đơn vị, biến đổi, lý do đưa vào, dấu kỳ vọng, bước tăng vẽ hình, nhãn hình vi, nhãn hình en)
MT = {
    "positive_seller_rating": ("% đánh giá tích cực của shop", "Seller positive-rating share", "shop", "điểm %", "không",
        "uy tín shop giảm rủi ro mua hàng kém, người mua chấp nhận trả cao hơn", "+", 1, "Đánh giá tích cực của shop: +1 điểm %", "Seller positive ratings: +1 pp"),
    "ship_on_time_rate": ("% đơn giao đúng hạn (48 giờ)", "On-time shipping rate", "shop", "điểm %", "không",
        "chất lượng dịch vụ của shop", "+", 1, "Giao đúng hạn: +1 điểm %", "On-time shipping: +1 pp"),
    "bluetooth_version_num": ("Phiên bản Bluetooth", "Bluetooth version", "sản phẩm", "1 phiên bản", "không",
        "đời chip mới hơn, chi phí và tính năng cao hơn", "+", 1, "Bluetooth: +1 phiên bản", "Bluetooth: +1 version"),
    "discount_pct": ("% giảm giá hiển thị", "Displayed discount", "tin đăng", "điểm %", "0 nếu không có giá gốc",
        "giá = giá gốc × (1 − % giảm); cũng là cách trình bày giá của hàng rẻ", "−", 10, "Giảm giá hiển thị: +10 điểm % †", "Displayed discount: +10 pp †"),
    "rating_score": ("Điểm sao trung bình", "Average star rating", "tin đăng", "1 sao", "không",
        "tín hiệu chất lượng từ người mua trước", "+", 1, "Điểm sao: +1 sao", "Star rating: +1 star"),
    "log_sold": ("Lượt bán", "Units sold", "tin đăng", "gấp 10 lần (1 + lượt bán)", "log10(1 + x)",
        "đường cầu: hàng rẻ bán được nhiều hơn", "−", 1, "Lượt bán: gấp 10 lần", "Units sold: ×10"),
    "n_variants_capped": ("Số biến thể", "Number of variants", "tin đăng", "1 biến thể", "chặn trên ở 20",
        "quy mô tin đăng (màu, mẫu)", "không rõ", 1, "Số biến thể: +1", "Variants: +1"),
    "phi_ship_chan": ("Phí vận chuyển hiển thị", "Displayed shipping fee", "tin đăng", "100 nghìn đồng", "chia 100 nghìn, chặn trên ở 1,0",
        "nguồn hàng, cách giao và loại shop", "không rõ", 0.1, "Phí vận chuyển: +10 nghìn đồng †", "Shipping fee: +10k VND †"),
    "kw_anc": ("Tên có chống ồn chủ động", "Title mentions ANC", "sản phẩm", "0/1", "không",
        "tính năng làm tăng chi phí sản xuất", "+", 1, "Tên có chống ồn chủ động", "Title mentions ANC"),
    "kw_man_hinh_led": ("Tên có màn hình/LED", "Title mentions display/LED", "sản phẩm", "0/1", "không",
        "tính năng phụ thêm", "+", 1, "Tên có màn hình/LED", "Title mentions display/LED"),
    "name_mentions_big_brand": ("Không thương hiệu, tên mượn hãng lớn", "Unbranded, title borrows a major brand", "sản phẩm", "0/1", "không",
        "mượn danh tiếng hãng để bán giá cao hơn hàng không tên khác", "+", 1, "Không thương hiệu, mượn tên hãng lớn", "Unbranded, borrows major-brand name"),
    "has_battery": ("Có khai giờ pin", "Battery life declared", "cờ khuyết", "0/1", "không",
        "khai thông số là tín hiệu tin đăng đầy đủ", "+", 1, "Có khai giờ pin", "Battery life declared"),
    "has_bluetooth": ("Có khai phiên bản Bluetooth", "Bluetooth version declared", "cờ khuyết", "0/1", "không",
        "đánh dấu ô Bluetooth được điền trung vị", "+", 1, "Có khai phiên bản Bluetooth", "Bluetooth version declared"),
    "has_ship_rate": ("Có hiện % giao đúng hạn", "On-time rate shown", "cờ khuyết", "0/1", "không",
        "đánh dấu ô được điền trung vị; shop đủ đơn mới có chỉ số này", "+", 1, "Có hiện % giao đúng hạn", "On-time rate shown"),
    "has_rating": ("Có điểm sao", "Has a star rating", "cờ khuyết", "0/1", "không",
        "đánh dấu ô điểm sao được điền trung vị", "không rõ", 1, "Có điểm sao", "Has a star rating"),
    "has_sold": ("Có hiện lượt bán", "Units sold shown", "cờ khuyết", "0/1", "không",
        "đánh dấu ô lượt bán được điền trung vị", "không rõ", 1, "Có hiện lượt bán", "Units sold shown"),
    "brand_group": ("Nhóm thương hiệu", "Brand group", "sản phẩm", "0/1 theo mức", "one-hot",
        "danh tiếng và chi phí thương hiệu", "", 1, "", ""),
    "product_group": ("Loại tai nghe", "Headphone type", "sản phẩm", "0/1 theo mức", "one-hot",
        "kiểu dáng khác nhau thì linh kiện, chi phí khác nhau", "", 1, "", ""),
    "location_group": ("Nơi gửi hàng", "Ships from", "shop", "0/1 theo mức", "one-hot",
        "nguồn hàng nội địa hay nhập xuyên biên giới", "", 1, "", ""),
    "waterproof_group": ("Thông tin chống nước", "Water-resistance claim", "sản phẩm", "0/1 theo mức", "one-hot",
        "tính năng làm tăng chi phí; mã IP là khai báo cụ thể hơn", "", 1, "", ""),
    "warranty_group": ("Bảo hành", "Warranty", "tin đăng", "0/1 theo mức", "one-hot, thay số tháng vì quan hệ chữ U",
        "cam kết sau bán là tín hiệu chất lượng", "", 1, "", ""),
}
# mức: (vi, en, dấu kỳ vọng, nhãn hình vi, nhãn hình en)
MUC = {
    "brand_group = Thương hiệu lớn": ("Thương hiệu lớn", "Major brand", "+", "Thương hiệu lớn", "Major brand"),
    "brand_group = Thương hiệu nhỏ": ("Thương hiệu nhỏ", "Minor brand", "+", "Thương hiệu nhỏ", "Minor brand"),
    "product_group = Chụp tai": ("Chụp tai", "Over-ear", "+", "Loại chụp tai", "Over-ear type"),
    "product_group = Hở tai / một bên": ("Hở tai / một bên", "Open-ear / single", "không rõ", "Loại hở tai / một bên", "Open-ear / single type"),
    "product_group = Nhét tai": ("Nhét tai", "In-ear (non-TWS)", "không rõ", "Loại nhét tai", "In-ear (non-TWS) type"),
    "location_group = Hà Nội": ("Hà Nội", "Hanoi", "không rõ", "Gửi từ Hà Nội", "Ships from Hanoi"),
    "location_group = TP.HCM": ("TP.HCM", "Ho Chi Minh City", "không rõ", "Gửi từ TP.HCM", "Ships from Ho Chi Minh City"),
    "location_group = Tỉnh khác": ("Tỉnh khác", "Other provinces", "không rõ", "Gửi từ tỉnh khác", "Ships from other provinces"),
    "waterproof_group = Có (không rõ cấp)": ("Có (không rõ cấp)", "Yes (grade not stated)", "+", "Chống nước, không rõ cấp", "Water resistant, no grade"),
    "waterproof_group = Có mã IP": ("Có mã IP", "IP code stated", "+", "Chống nước, có mã IP", "Water resistant, IP code"),
    "warranty_group = 1–11 tháng": ("1–11 tháng", "1–11 months", "+", "Bảo hành 1–11 tháng", "Warranty 1–11 months"),
    "warranty_group = Không rõ": ("Không rõ (15 tin)", "Unknown (15 listings)", "không rõ", "Bảo hành không rõ (15 tin)", "Warranty unknown (15 listings)"),
    "warranty_group = ≥ 12 tháng": ("Từ 12 tháng", "12 months or more", "+", "Bảo hành từ 12 tháng", "Warranty ≥ 12 months"),
}
THAM_CHIEU_EN = {"Không thương hiệu": "Unbranded", "Không dây (TWS)": "True wireless (TWS)", "Nước ngoài": "Overseas",
                 "Không khai báo": "Not declared", "Không bảo hành": "No warranty"}
NHOM_EN = {"sản phẩm": "Product", "shop": "Seller", "tin đăng": "Listing", "cờ khuyết": "Missingness flag"}


def dau_dung(kv: str, b: float, p: float) -> str:
    if kv not in "+−" or kv == "":
        return "không đặt kỳ vọng"
    dung = (b > 0) == (kv == "+")
    return ("đúng dấu" if dung else "TRÁI DẤU") + ("" if p < 0.05 else ", không có ý nghĩa")


def bang_giai_thich(U: dict, kq_tr, vif: pd.Series, bo: tuple = ()) -> pd.DataFrame:
    tr = TAP["tap"][0]
    g = pd.factorize(tr.seller_name)[0]
    tv = {k: hoc_trung_vi(d) for k, d in (("tap", TAP["tap"][0]), ("tap_shop", TAP["tap_shop"][0]), ("toan_mau", ABT))}
    hang = []
    for b in [x for x in BIEN if x not in bo]:
        vi, en, nhom, don_vi, bien_doi, ly_do, kv, buoc, *_ = MT[b]
        chung = {"bien": b, "nhan_vi": vi, "nhan_en": en, "nhom": nhom, "nhom_en": NHOM_EN[nhom], "don_vi": don_vi, "bien_doi": bien_doi,
                 "pct_khuyet_toan_mau": ABT[b].isna().mean() * 100, "pct_khuyet_train": tr[b].isna().mean() * 100,
                 "cach_dien": "trung vị học từ train" if b in BIEN_TV and ABT[b].isna().any() else "không cần (0% khuyết)",
                 "trung_vi_train_tap": tv["tap"].get(b), "trung_vi_train_tap_shop": tv["tap_shop"].get(b),
                 "trung_vi_toan_mau": tv["toan_mau"].get(b),
                 "nhom_tham_chieu": BIEN_PL.get(b, "0 (không có)" if b in BIEN_CO else "không áp dụng"), "ly_do_dua_vao": ly_do}
        cot = [t for t in COT_TK if t.split(" = ")[0] == b]
        if b in BIEN_PL:
            chung["p_F_chung_hc3"], chung["p_F_chung_cum"] = f_chung(kq_tr, cot), f_chung(kq_tr, cot, g)
            tc = BIEN_PL[b]
            hang.append({**chung, "muc": tc, "muc_en": THAM_CHIEU_EN[tc], "n_muc_toan_mau": int((ABT[b] == tc).sum()),
                         "dau_ky_vong": "tham chiếu", "dau_co_nhu_ky_vong": "tham chiếu", "tap_beta": 0.0, "tap_pct": 0.0})
        for t in cot:
            h = dict(chung)
            if b in BIEN_PL:
                m = t.split(" = ")[1]
                h.update(muc=m, muc_en=MUC[t][1], n_muc_toan_mau=int((ABT[b] == m).sum()))
                kv = MUC[t][2]
            elif b in BIEN_CO:
                h["n_muc_toan_mau"] = int(ABT[b].sum())
            for k, u in U.items():
                r = u.loc[t]
                h.update({f"{k}_beta": r.beta, f"{k}_pct": r.pct, f"{k}_pct_duoi_hc3": r.pct_duoi_hc3, f"{k}_pct_tren_hc3": r.pct_tren_hc3,
                          f"{k}_p_hc3": r.p_hc3, f"{k}_pct_duoi_cum": r.pct_duoi_cum, f"{k}_pct_tren_cum": r.pct_tren_cum,
                          f"{k}_p_cum": r.p_cum, f"{k}_p_wild": r.p_wild,
                          f"{k}_mat_y_nghia_khi_dung_cum": bool(r.p_hc3 < 0.05 <= r.p_cum)})
            r = U["tap"].loc[t]
            h.update(vif_tap=vif[t], dau_ky_vong=kv, dau_co_nhu_ky_vong=dau_dung(kv, r.beta, r.p_cum),
                     buoc_tang_trong_hinh=buoc, tap_pct_theo_buoc_hinh=pct(r.beta * buoc),
                     ty_so_se_cum_hc3=r.se_cum / r.se_hc3)
            hang.append(h)
    d = pd.DataFrame(hang)
    dau = ["bien", "muc", "nhan_vi", "nhan_en", "muc_en", "nhom", "nhom_en", "don_vi", "bien_doi", "n_muc_toan_mau", "pct_khuyet_toan_mau",
           "pct_khuyet_train", "cach_dien", "trung_vi_train_tap", "trung_vi_train_tap_shop", "trung_vi_toan_mau", "nhom_tham_chieu",
           "ly_do_dua_vao", "dau_ky_vong", "dau_co_nhu_ky_vong", "vif_tap", "ty_so_se_cum_hc3", "p_F_chung_hc3", "p_F_chung_cum"]
    assert d.bien.nunique() == 21 - len(bo) and d.tap_p_hc3.notna().sum() == 29 - len(bo)   # biến bị bỏ là biến số, một cột
    return d[dau + [c for c in d if c not in dau]]


# =====================================================================================================
# 5. Sai số ngoài mẫu theo phân khúc
# =====================================================================================================
NHAN_Q = ["Q1", "Q2", "Q3", "Q4"]


def du_doan_ngoai_mau(bo: tuple = ()) -> np.ndarray:
    """log10 giá dự đoán, GroupKFold theo shop, SO_LAN_SHOP cách xếp shop. Trả về ma trận n × số lần."""
    P = np.empty((len(ABT), SO_LAN_SHOP))
    for lan in range(SO_LAN_SHOP):
        f = fold_shop(ABT.seller_name, lan)
        for i in range(SO_FOLD):
            P[f == i, lan] = ols_du_doan(ABT[f != i], ABT[f == i], bo)
    return P


def sai_so_phan_khuc(P: np.ndarray) -> pd.DataFrame:
    y = ABT.log_price.values
    cat = np.quantile(ABT.price, [.25, .5, .75])
    nhan_gia = [f"Q1: ≤ {cat[0]/1e3:.0f}k", f"Q2: {cat[0]/1e3:.0f}–{cat[1]/1e3:.0f}k", f"Q3: {cat[1]/1e3:.0f}–{cat[2]/1e3:.0f}k", f"Q4: > {cat[2]/1e3:.0f}k"]
    co_dinh = [("Toàn mẫu", pd.Series("Tất cả", ABT.index), ["Tất cả"]),
               ("Tứ phân vị giá thật", pd.qcut(ABT.price, 4, labels=nhan_gia).astype(str), nhan_gia),
               ("Tứ phân vị giá dự đoán", None, NHAN_Q),
               ("Nhóm thương hiệu", ABT.brand_group, ["Không thương hiệu", "Thương hiệu nhỏ", "Thương hiệu lớn"]),
               ("Loại tai nghe", ABT.product_group, ["Không dây (TWS)", "Nhét tai", "Chụp tai", "Hở tai / một bên"]),
               ("Đợt thu thập", ABT.dot_thu_thap.map({1: "Đợt 1 (13/11)", 2: "Đợt 2 (19/11)"}), ["Đợt 1 (13/11)", "Đợt 2 (19/11)"]),
               ("Shop", pd.Series(np.where(ABT.seller_name == dt.SHOP_LON, "Shop lớn nhất", "Các shop còn lại"), ABT.index), ["Shop lớn nhất", "Các shop còn lại"]),
               ("LazMall", ABT.is_lazmall.map({1: "LazMall", 0: "Shop thường"}), ["LazMall", "Shop thường"])]
    hang = []
    for loai, nhan, thu_tu in co_dinh:
        for m in thu_tu:
            ls = []
            for lan in range(P.shape[1]):
                p = P[:, lan]
                nh = pd.qcut(p, 4, labels=NHAN_Q).astype(str) if nhan is None else nhan.values
                k = nh == m
                e = y[k] - p[k]
                ls.append({"n": k.sum(), "so_shop": ABT.seller_name[k].nunique(), "sd_log10_gia": y[k].std(ddof=1),
                           "r2_trong_nhom": r2(y[k], p[k]), "rmse_log10": np.sqrt((e ** 2).mean()), "mae_log10": np.abs(e).mean(),
                           "sai_so_trung_vi_pct": np.median(sai_pct(e)), "ty_le_sai_tren_100pct": (sai_pct(e) > 100).mean() * 100,
                           "do_lech_log10": e.mean(), "ty_phan_tong_binh_phuong_sai_so_pct": (e ** 2).sum() / ((y - p) ** 2).sum() * 100})
            t = pd.DataFrame(ls)
            h = {"loai_nhom": loai, "nhom": m, **t.mean().to_dict(), "r2_thap_nhat_10_lan": t.r2_trong_nhom.min(), "r2_cao_nhat_10_lan": t.r2_trong_nhom.max()}
            h["n"], h["so_shop"] = int(round(h["n"])), int(round(h["so_shop"]))
            h["do_lech_pct"] = pct(h["do_lech_log10"])            # giá thật cao/thấp hơn dự đoán bao nhiêu %, trung bình nhân
            h["doc_do_lech"] = "dự đoán thấp hơn giá thật" if h["do_lech_log10"] > 0 else "dự đoán cao hơn giá thật"
            hang.append(h)
    d = pd.DataFrame(hang)
    d["ghi_chu"] = np.where(d.loai_nhom == "Tứ phân vị giá thật",
                            "R² không so được với R² toàn mẫu: nhóm chia theo chính biến mục tiêu nên phương sai bị cắt; độ lệch có phần là co về giữa",
                            np.where(d.loai_nhom == "Tứ phân vị giá dự đoán", "nhóm chia lại theo từng lần lặp; số shop là trung bình", ""))
    assert d[d.loai_nhom == "Nhóm thương hiệu"].n.sum() == len(ABT)
    return d


# =====================================================================================================
# 6. Độ vững của hệ số
# =====================================================================================================
COT_LOI = ["brand_group = Thương hiệu lớn", "brand_group = Thương hiệu nhỏ", "warranty_group = ≥ 12 tháng", "positive_seller_rating",
           "bluetooth_version_num", "discount_pct", "kw_anc", "name_mentions_big_brand"]     # 8 biến cốt lõi của notebook 05 mục 4.3


def do_vung(bo_goc: tuple = ()) -> pd.DataFrame:
    tr, te = TAP["tap"]
    KB = {"Gốc": (lambda d: d, ()), "Bỏ giá ngoại lai": (lambda d: d[d.price_outlier == 0], ()),
          "Bỏ shop lớn nhất": (lambda d: d[d.seller_name != dt.SHOP_LON], ()), "Chỉ đợt 1": (lambda d: d[d.dot_thu_thap == 1], ()),
          "Chỉ đợt 2": (lambda d: d[d.dot_thu_thap == 2], ()), "Bỏ biến phí vận chuyển": (lambda d: d, ("phi_ship_chan",)),
          "Bỏ biến % giảm": (lambda d: d, ("discount_pct",)), "Bỏ biến lượt bán": (lambda d: d, ("log_sold", "has_sold"))}
    if bo_goc:                                                    # gốc là 20 biến: mọi kịch bản đều bỏ phí, một kịch bản thêm lại phí
        KB = {k: (loc, tuple(dict.fromkeys(bo_goc + bo))) for k, (loc, bo) in KB.items() if k != "Bỏ biến phí vận chuyển"}
        KB["Thêm lại phí vận chuyển (21 biến)"] = (lambda d: d, ())
    hang = []
    for mau, d0 in (("train (tap)", tr), ("toàn mẫu", ABT), ("test (tap), không dùng để chọn biến", te)):
        goc = None
        for kb, (loc, bo) in KB.items():
            if mau.startswith("test") and kb != "Gốc":
                continue
            d = loc(d0)
            u, kq = uoc_luong(d, bo)
            goc = u if kb == "Gốc" else goc
            for t in COT_TK:
                if t not in u.index or t not in goc.index:
                    continue
                r = u.loc[t]
                hang.append({"mau": mau, "kich_ban": kb, "bien": t, "la_bien_cot_loi": t in COT_LOI, "n": len(d), "so_shop": d.seller_name.nunique(),
                             "r2_hieu_chinh": kq.rsquared_adj, "beta": r.beta, "pct": r.pct, "pct_duoi_cum": r.pct_duoi_cum, "pct_tren_cum": r.pct_tren_cum,
                             "p_hc3": r.p_hc3, "p_cum": r.p_cum, "cung_dau_voi_goc": bool(np.sign(r.beta) == np.sign(goc.beta[t]))})
    return pd.DataFrame(hang)


# =====================================================================================================
# 7. Rò rỉ giá: phí vận chuyển và % giảm
# =====================================================================================================
def ro_ri() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    tr, te = TAP["tap"]
    trs, tes = TAP["tap_shop"]
    tat_ca = tuple(BIEN)

    def con_lai(*giu):
        return tuple(b for b in tat_ca if b not in giu)
    log_goc = ABT[["item_id"]].merge(SACH[["item_id", "original_price"]], on="item_id").set_index("item_id").original_price
    ds = [d.assign(log_goc=np.log10(d.item_id.map(log_goc)), log_giam=np.log10(1 - d.discount_pct / 100)) for d in (tr, te, trs, tes)]
    KB = [("M2c (21 biến)", {}), ("M2c bỏ phí vận chuyển", {"bo": ("phi_ship_chan",)}), ("M2c bỏ % giảm", {"bo": ("discount_pct",)}),
          ("M2c bỏ cả phí vận chuyển và % giảm", {"bo": ("phi_ship_chan", "discount_pct")}),
          ("M2c bỏ lượt bán (log_sold, has_sold)", {"bo": ("log_sold", "has_sold")}),
          ("M2c bỏ phí vận chuyển và lượt bán", {"bo": ("phi_ship_chan", "log_sold", "has_sold")}),
          ("Chỉ phí vận chuyển", {"bo": con_lai("phi_ship_chan")}), ("Chỉ % giảm", {"bo": con_lai("discount_pct")}),
          ("M2c + log10 giá gốc (đã cấm dùng)", {"them": lambda d: d[["log_goc"]].values}),
          ("Chỉ log10 giá gốc và log10(1 − % giảm)", {"bo": tat_ca, "them": lambda d: d[["log_goc", "log_giam"]].values})]
    a, b, c, e = ds
    ABT_G = ABT.assign(log_goc=np.log10(ABT.item_id.map(log_goc)), log_giam=np.log10(1 - ABT.discount_pct / 100))
    hang = []
    for ten, kw in KB:
        cv = cv_shop(a, **kw)
        khong_lon = a[a.seller_name != dt.SHOP_LON]
        cv2 = cv_shop(khong_lon, **kw)
        dl = np.zeros((SO_LAN_SHOP, len(ABT_G)))                  # dự đoán shop lớn nhất khi mô hình chưa thấy shop này
        for lan in range(SO_LAN_SHOP):
            f = fold_shop(ABT_G.seller_name, lan)
            i = f[(ABT_G.seller_name == dt.SHOP_LON).values][0]
            dl[lan, f == i] = ols_du_doan(ABT_G[f != i], ABT_G[f == i], **kw)
        kl = (ABT_G.seller_name == dt.SHOP_LON).values
        pt, ps = ols_du_doan(a, b, **kw), ols_du_doan(c, e, **kw)
        hang.append({"cong_thuc": ten, "r2_cv_shop_train": cv.mean(), "r2_cv_shop_thap_nhat": cv.min(), "r2_cv_shop_cao_nhat": cv.max(),
                     "r2_cv_shop_train_bo_shop_lon_nhat": cv2.mean(), "r2_trong_shop_lon_nhat_ngoai_mau": np.mean([r2(ABT_G.log_price[kl], d_[kl]) for d_ in dl]),
                     "r2_test_tap": r2(b.log_price, pt), "r2_test_tap_shop": r2(e.log_price, ps),
                     "sai_so_trung_vi_pct_tap": np.median(sai_pct(b.log_price - pt)), "sai_so_trung_vi_pct_tap_shop": np.median(sai_pct(e.log_price - ps))})
    kb = pd.DataFrame(hang)
    kb.insert(1, "chenh_cv_so_voi_m2c", kb.r2_cv_shop_train - kb.r2_cv_shop_train[0])

    # Phí theo khoảng giá trong shop lớn nhất
    L = ABT[ABT.seller_name == dt.SHOP_LON].copy()
    L["khoang_gia_nghin_dong"] = pd.cut(L.price / 1e3, [0, 200, 300, 400, 520, 565, 700, 1000, 3000],
                                        labels=["≤ 200", "200–300", "300–400", "400–520", "520–565", "565–700", "700–1000", "> 1000"])
    bg = L.groupby("khoang_gia_nghin_dong", observed=False).shipping_fee.agg(
        so_tin="size", so_tin_phi_32700=lambda s: int((s == 32700).sum()), so_tin_phi_529000=lambda s: int((s == 529000).sum())).reset_index()
    assert bg.so_tin.sum() == len(L) == bg.so_tin_phi_32700.sum() + bg.so_tin_phi_529000.sum()

    # Các con số bằng chứng rời
    bc = {}
    cao, thap = L[L.shipping_fee == 529000], L[L.shipping_fee == 32700]
    bc["shop lớn nhất: số tin"] = len(L)
    bc["shop lớn nhất: số tin phí 529.000đ"] = len(cao)
    bc["shop lớn nhất: giá cao nhất của tin phí 32.700đ"] = thap.price.max()
    bc["shop lớn nhất: giá thấp nhất trong các tin phí 529.000đ, trừ 1 ngoại lệ"] = cao.price.nsmallest(2).iloc[1]
    bc["shop lớn nhất: giá của tin ngoại lệ phí 529.000đ"] = cao.price.min()
    nguong = (thap.price.max() + cao.price.nsmallest(2).iloc[1]) / 2
    bc["shop lớn nhất: % tin đoán đúng mức phí chỉ bằng một ngưỡng giá"] = float(((L.price > nguong) == (L.shipping_fee == 529000)).mean() * 100)
    bc["shop lớn nhất: AUC giá phân biệt hai mức phí"] = stats.mannwhitneyu(cao.price, thap.price).statistic / (len(cao) * len(thap))
    chan = ABT[ABT.phi_ship_chan >= 1]
    bc["toàn mẫu: số tin phí từ 100.000đ"] = len(chan)
    bc["toàn mẫu: % tin phí từ 100.000đ thuộc shop lớn nhất"] = (chan.seller_name == dt.SHOP_LON).mean() * 100
    bc["toàn mẫu: % tin khuyết phí vận chuyển (không có cờ khuyết)"] = ABT.shipping_fee.isna().mean() * 100
    co = ABT[ABT.shipping_fee.notna()].copy()
    nhieu = co.groupby("seller_name").shipping_fee.transform("nunique") > 1
    bc["số shop có từ 2 mức phí trở lên"] = co[nhieu].seller_name.nunique()
    trong = lambda d, c: d[c] - d.groupby("seller_name")[c].transform("mean")  # noqa: E731
    khac = co[co.seller_name != dt.SHOP_LON]
    bc["tương quan trong cùng shop giữa phí (chặn) và log10 giá, mọi shop"] = np.corrcoef(trong(co, "phi_ship_chan"), trong(co, "log_price"))[0, 1]
    bc["tương quan trong cùng shop giữa phí (chặn) và log10 giá, bỏ shop lớn nhất"] = np.corrcoef(trong(khac, "phi_ship_chan"), trong(khac, "log_price"))[0, 1]
    # % giảm: log P = log P0 + log(1 − d). OLS tuyến tính theo vế trái nên hệ số tách đúng thành hai phần.
    import statsmodels.api as sm
    X = sm.add_constant(thiet_ke(a, hoc_trung_vi(a)))
    g = pd.factorize(a.seller_name)[0]
    f = {k: sm.OLS(v, X).fit().get_robustcov_results("cluster", groups=g, use_t=True)
         for k, v in (("log10 giá", a.log_price), ("log10 giá gốc", a.log_goc), ("log10(1 − % giảm)", a.log_giam))}
    j = list(X.columns).index("discount_pct")
    for k, r in f.items():
        bc[f"hệ số của % giảm khi vế trái là {k}"] = r.params[j]
    assert abs(r2(a.log_price, a.log_goc + a.log_giam) - 1) < 0.01
    bc["p (cụm) của % giảm khi vế trái là log10 giá gốc"] = f["log10 giá gốc"].pvalues[j]
    bc["sai lệch cộng tính (làm tròn % giảm)"] = f["log10 giá"].params[j] - f["log10 giá gốc"].params[j] - f["log10(1 − % giảm)"].params[j]
    bc["% thay đổi giá mỗi +10 điểm % giảm: quan sát"] = float(pct(10 * f["log10 giá"].params[j]))
    bc["% thay đổi giá mỗi +10 điểm % giảm: phần cơ học"] = float(pct(10 * f["log10(1 − % giảm)"].params[j]))
    X20 = X.drop(columns=list(BO_SHIP))
    f20 = {k: sm.OLS(v, X20).fit().get_robustcov_results("cluster", groups=g, use_t=True)
           for k, v in (("log10 giá", a.log_price), ("log10 giá gốc", a.log_goc), ("log10(1 − % giảm)", a.log_giam))}
    j20 = list(X20.columns).index("discount_pct")
    for k, r in f20.items():
        bc[f"20 biến: hệ số của % giảm khi vế trái là {k}"] = r.params[j20]
    bc["20 biến: p (cụm) của % giảm khi vế trái là log10 giá gốc"] = f20["log10 giá gốc"].pvalues[j20]
    bc["20 biến: % thay đổi giá mỗi +10 điểm % giảm: quan sát"] = float(pct(10 * f20["log10 giá"].params[j20]))
    bc["20 biến: % thay đổi giá mỗi +10 điểm % giảm: phần cơ học"] = float(pct(10 * f20["log10(1 − % giảm)"].params[j20]))
    # Tập trung cụm
    n_shop = a.seller_name.value_counts()
    bc["train: số shop (cụm)"] = len(n_shop)
    bc["train: số cụm hiệu dụng theo kích thước, 1/Σ tỉ phần²"] = 1 / ((n_shop / n_shop.sum()) ** 2).sum()
    # Chọn biến lại bằng sai số cụm
    p3, pc = chon_bien_m2(a)
    khuyet = [x for x in dt.COT_CO if x.startswith("has_")]
    bc["số biến của M2 có p < 0,05 (F-test HC3)"] = int((p3 < 0.05).sum())
    bc["số biến của M2 có p < 0,05 (F-test cụm theo shop)"] = int((pc < 0.05).sum())
    mat = [x for x in p3.index if p3[x] < 0.05 <= pc[x]]
    bc["biến của M2 có p HC3 < 0,05 nhưng p cụm ≥ 0,05"] = "; ".join(mat)
    bc["số cờ khuyết trong M2"] = len(khuyet)
    return kb, bg, pd.DataFrame({"bang_chung": list(bc), "gia_tri": list(bc.values())})


def chon_bien_m2(tr: pd.DataFrame) -> tuple[pd.Series, pd.Series]:
    """p của F-test từng biến trong M2 (28 biến) trên train: HC3 (quy tắc của notebook 05) và cụm theo shop."""
    m = HoiQuyTuyenTinh(CT_M2).huan_luyen(tr)
    ten = [ten_ngan(i) for i in m.kq_ols.params.index]
    g = pd.factorize(tr.seller_name)[0]
    ra = {}
    for c in dt.DAC_TRUNG:
        c2 = "phi_ship_100k" if c == "shipping_fee" else c
        cot = [t for t in ten if t == c2 or t.startswith(c2 + " = ")]
        R = np.zeros((len(cot), len(ten)))
        for i, t in enumerate(cot):
            R[i, ten.index(t)] = 1
        ra[c] = [float(r.f_test(R).pvalue) for r in (m.kq_ols.get_robustcov_results("HC3"), m.kq_ols.get_robustcov_results("cluster", groups=g, use_t=True))]
    d = pd.DataFrame(ra, index=["hc3", "cum"]).T
    return d.hc3, d.cum


# =====================================================================================================
# 8. Độ quan trọng hoán vị, ngoài mẫu theo shop
# =====================================================================================================
THAM_SO_RF = dict(n_estimators=500, min_samples_leaf=3, random_state=42)                                            # notebook 05
THAM_SO_GB = dict(n_estimators=300, learning_rate=0.05, max_depth=3, subsample=0.8, random_state=42)                 # notebook 06
MO_HINH = ["OLS", "Random Forest", "Gradient Boosting"]


def do_quan_trong(bo: tuple = (), so_lan_chia: int = 3, so_hoan_vi: int = 10) -> pd.DataFrame:
    from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
    from sklearn.linear_model import LinearRegression
    bien = [b for b in BIEN if b not in bo]
    cot_tk = [t for t in COT_TK if t.split(" = ")[0] not in bo]
    tao = {"OLS": lambda: LinearRegression(), "Random Forest": lambda: RandomForestRegressor(**THAM_SO_RF, n_jobs=SO_LUONG),
           "Gradient Boosting": lambda: GradientBoostingRegressor(**THAM_SO_GB)}
    # kiểm tra cấu hình: phải ra số đã công bố trên test của Random Forest (notebook 05)
    for cot, mong in (("tap", 0.705), ("tap_shop", 0.474)):
        a, b = TAP[cot]
        rf = HopDen(CT)
        rf.tham_so["n_jobs"] = SO_LUONG
        assert round(r2(b.log_price, np.log10(rf.huan_luyen(a).du_doan(b))), 3) == mong
    rng = np.random.default_rng(42)
    y = ABT.log_price.values
    sst = ((y - y.mean()) ** 2).sum()
    giam = {m: np.zeros((so_lan_chia, so_hoan_vi, len(bien))) for m in MO_HINH}
    r2_goc = {m: [] for m in MO_HINH}
    for lan in range(so_lan_chia):
        f = fold_shop(ABT.seller_name, lan)
        sse0 = dict.fromkeys(MO_HINH, 0.0)
        for i in range(SO_FOLD):
            a, b = ABT[f != i], ABT[f == i]
            tv = hoc_trung_vi(a)
            Xa, Xb = thiet_ke(a, tv, bo), thiet_ke(b, tv, bo)
            yb = b.log_price.values
            nhom = [[k for k, t in enumerate(cot_tk) if t.split(" = ")[0] == v] for v in bien]
            khoi = np.repeat(Xb.values[None], so_hoan_vi * len(bien), axis=0)
            for h in range(so_hoan_vi):
                hv = rng.permutation(len(b))                      # cùng một hoán vị cho mọi biến và mọi mô hình
                for v, cot in enumerate(nhom):
                    khoi[h * len(bien) + v][:, cot] = Xb.values[hv][:, cot]
            xep = pd.DataFrame(khoi.reshape(-1, len(cot_tk)), columns=cot_tk)
            for m in MO_HINH:
                mh = tao[m]().fit(Xa, a.log_price)
                s0 = ((yb - mh.predict(Xb)) ** 2).sum()
                sse0[m] += s0
                p = mh.predict(xep).reshape(so_hoan_vi, len(bien), len(b))
                giam[m][lan] += (((yb - p) ** 2).sum(axis=2) - s0) / sst
        for m in MO_HINH:
            r2_goc[m].append(1 - sse0[m] / sst)
        print(f"  lần chia {lan + 1}/{so_lan_chia}: " + ", ".join(f"{m} R² gộp {r2_goc[m][-1]:.3f}" for m in MO_HINH))
    d = pd.DataFrame({"bien": bien, "nhan_vi": [MT[b][0] for b in bien], "nhan_en": [MT[b][1] for b in bien], "nhom": [MT[b][2] for b in bien]})
    for m in MO_HINH:
        d[f"giam_r2 | {m}"] = giam[m].mean(axis=(0, 1))
        d[f"sd_giua_lan_chia | {m}"] = giam[m].mean(axis=1).std(axis=0, ddof=1)
        d[f"hang | {m}"] = d[f"giam_r2 | {m}"].rank(ascending=False).astype(int)
        d[f"r2_ngoai_mau | {m}"] = np.mean(r2_goc[m])
    H = d[[f"giam_r2 | {m}" for m in MO_HINH]]
    d["hang_trung_binh"] = d[[f"hang | {m}" for m in MO_HINH]].mean(axis=1)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        d[f"spearman | {MO_HINH[i]} – {MO_HINH[j]}"] = stats.spearmanr(H.iloc[:, i], H.iloc[:, j]).statistic
    d["cau_hinh"] = (f"RF {THAM_SO_RF}; GB {THAM_SO_GB}; GroupKFold theo shop {SO_FOLD} phần × {so_lan_chia} lần chia × {so_hoan_vi} hoán vị; "
                     "xáo cả biến gốc (mọi cột one-hot cùng lúc)")
    return d.sort_values("giam_r2 | OLS", ascending=False)


# =====================================================================================================
# 9. Hình
# =====================================================================================================
def so(x: float, nn: str, le: int = 0, dau: bool = False) -> str:
    if round(x, le) == 0:
        x, dau = 0.0, False
    s = f"{x:+.{le}f}" if dau else f"{x:.{le}f}"
    s = s.replace("-", "−")
    return s.replace(".", ",") if nn == "vi" else s


def hinh_5(u: pd.DataFrame, n: int, G: int, nn: str, bo: tuple = (), duoi: str = "") -> None:
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    st.apply_academic_rcparams(8.5, font="Arial")
    vi = nn == "vi"
    tham = {b: (tc if vi else THAM_CHIEU_EN[tc]) for b, tc in BIEN_PL.items()}
    KHOI = [(("Sản phẩm", "Product"), ["brand_group", "name_mentions_big_brand", "product_group", "waterproof_group", "bluetooth_version_num", "kw_anc", "kw_man_hinh_led"]),
            (("Shop", "Seller"), ["location_group", "positive_seller_rating", "ship_on_time_rate"]),
            (("Tin đăng", "Listing"), ["warranty_group", "rating_score", "phi_ship_chan", "n_variants_capped", "log_sold", "discount_pct"]),
            (("Cờ khuyết (có so với không có dữ liệu)", "Missingness flags (1 = shown)"), ["has_ship_rate", "has_battery", "has_rating", "has_sold", "has_bluetooth"])]
    dong = []
    for (tv, te_), ds in KHOI:
        dong.append(("tieu_de", tv if vi else te_))
        for b in [x for x in ds if x not in bo]:
            cot = [t for t in COT_TK if t.split(" = ")[0] == b]
            for t in sorted(cot, key=lambda t: -u.beta[t]):
                if b in BIEN_PL:
                    nhan = f"{MUC[t][3 if vi else 4]}"
                else:
                    nhan = MT[b][8 if vi else 9]
                dong.append((t, nhan, MT[b][7]))
    assert sum(d[0] != "tieu_de" for d in dong) == 29 - len(bo)
    fig, ax = plt.subplots(figsize=(st.DOUBLE_COL_WIDTH, 7.2))
    fig.subplots_adjust(left=0.345, right=0.785, top=0.93, bottom=0.07)
    M = {"ca_hai": (st.OKABE_ITO["blue"], "o", "full"), "hc3": (st.OKABE_ITO["vermilion"], "D", "none"), "khong": (st.OKABE_ITO["neutral_gray"], "o", "none")}
    nhan_y = []
    for i, d in enumerate(dong):
        y = len(dong) - 1 - i
        if d[0] == "tieu_de":
            ax.axhspan(y - 0.5, y + 0.5, color="#EFEFEF", zorder=0, lw=0)
            ax.text(-0.765, y, d[1], transform=ax.get_yaxis_transform(), fontweight="bold", va="center", ha="left", fontsize=8, clip_on=False)
            continue
        t, nhan, k = d
        r = u.loc[t]
        loai = "ca_hai" if max(r.p_hc3, r.p_cum) < 0.05 else ("hc3" if r.p_hc3 < 0.05 else "khong")
        mau, mk, fill = M[loai]
        f = lambda b: 10 ** (b * k)  # noqa: E731
        ax.plot([f(r.b_duoi_cum), f(r.b_tren_cum)], [y, y], color=mau, lw=0.8, zorder=2)
        for v in (r.b_duoi_cum, r.b_tren_cum):
            ax.plot([f(v)] * 2, [y - 0.22, y + 0.22], color=mau, lw=0.8, zorder=2)
        ax.plot([f(r.b_duoi_hc3), f(r.b_tren_hc3)], [y, y], color=mau, lw=2.6, alpha=0.55, solid_capstyle="butt", zorder=2)
        ax.plot(f(r.beta), y, mk, ms=5, mfc=mau if fill == "full" else "white", mec=mau, mew=1.2, zorder=3)
        nhan_y.append((y, nhan))
        lo, hi = pct(r.b_duoi_cum * k), pct(r.b_tren_cum * k)
        c = pct(r.beta * k)
        ax.text(1.02, y, f"{so(c, nn, 1, True)}  [{so(lo, nn, 1)}; {so(hi, nn, 1)}]", transform=ax.get_yaxis_transform(), va="center", fontsize=7.5)
    ax.axvline(1, color="#222222", lw=0.9, zorder=1)
    ax.set_xscale("log")
    tk = [-50, -25, 0, 50, 100, 200, 400]
    ax.set_xticks([1 + v / 100 for v in tk], [so(v, nn, 0, v != 0) for v in tk])
    ax.xaxis.set_minor_locator(plt.NullLocator())
    ax.set_xlim(0.42, 7.2)
    ax.set_ylim(-0.6, len(dong) - 0.4)
    ax.set_yticks([y for y, _ in nhan_y], [t for _, t in nhan_y])
    ax.tick_params(axis="y", length=0, labelsize=8)
    ax.tick_params(axis="x", labelsize=8)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("% thay đổi giá, các biến khác giữ nguyên (thang log)" if vi else "% change in price, other variables held fixed (log scale)")
    ax.text(1.02, 1.008, "% [KTC 95% cụm]" if vi else "% [95% cluster CI]", transform=ax.transAxes, fontsize=7.5, fontweight="bold", va="bottom")
    ky = [Line2D([], [], color=c, marker=m, mfc=c if f == "full" else "white", mec=c, mew=1.2, ms=5, ls="none") for c, m, f in M.values()]
    ky += [Line2D([], [], color="#444444", lw=2.6, alpha=0.55), Line2D([], [], color="#444444", lw=0.8, marker="|", ms=5)]
    ten = (["p < 0,05 cả HC3 và cụm", "p < 0,05 chỉ với HC3", "không có ý nghĩa", "KTC 95% HC3", "KTC 95% cụm theo shop"] if vi else
           ["p < 0.05, HC3 and cluster", "p < 0.05, HC3 only", "not significant", "95% CI, HC3", "95% CI, seller cluster"])
    fig.legend(ky, ten, loc="upper left", bbox_to_anchor=(0.0, 0.998), ncol=5, fontsize=7.5, frameon=False, columnspacing=1.1, handletextpad=0.4)
    # Nhóm tham chiếu để trong chú thích hình (caption) của bài
    st.save_academic_figure(fig, HINH / f"fig_05_ols_hc3_forest_plot_academic{duoi}_{nn}", tight=False)
    plt.close(fig)
    if vi:
        print(f"  hình 5: n = {n}, {G} shop; nhóm tham chiếu:", tham)


PK_EN = {"Tất cả": "All listings", "Không thương hiệu": "Unbranded", "Thương hiệu nhỏ": "Minor brand", "Thương hiệu lớn": "Major brand",
         "Không dây (TWS)": "True wireless (TWS)", "Nhét tai": "In-ear (non-TWS)", "Chụp tai": "Over-ear", "Hở tai / một bên": "Open-ear / single",
         "Đợt 1 (13/11)": "Wave 1 (13 Nov)", "Đợt 2 (19/11)": "Wave 2 (19 Nov)", "Shop lớn nhất": "Largest seller", "Các shop còn lại": "Other sellers",
         "LazMall": "LazMall", "Shop thường": "Regular seller"}
LOAI_EN = {"Toàn mẫu": "Overall", "Tứ phân vị giá thật": "Actual price (VND)", "Tứ phân vị giá dự đoán": "Predicted price", "Nhóm thương hiệu": "Brand",
           "Loại tai nghe": "Type", "Đợt thu thập": "Collection wave", "Shop": "Seller", "LazMall": "LazMall"}


def hinh_6(qt: pd.DataFrame, pk: pd.DataFrame, nn: str, duoi: str = "") -> None:
    import matplotlib.pyplot as plt
    st.apply_academic_rcparams(8.5, font="Arial")
    vi = nn == "vi"
    fig = plt.figure(figsize=(st.DOUBLE_COL_WIDTH, 6.2))
    ax = fig.add_axes([0.212, 0.075, 0.205, 0.86])
    b1 = fig.add_axes([0.675, 0.075, 0.145, 0.86])
    b2 = fig.add_axes([0.832, 0.075, 0.163, 0.86])
    # (a)
    q = qt.sort_values("hang_trung_binh", ascending=False, kind="stable").reset_index(drop=True)
    for m, mau, mk, lech in zip(MO_HINH, (st.OKABE_ITO["blue"], st.OKABE_ITO["bluish_green"], st.OKABE_ITO["orange"]), ("o", "^", "s"), (0.24, 0, -0.24)):
        x, s = q[f"giam_r2 | {m}"], q[f"sd_giua_lan_chia | {m}"]
        ax.errorbar(x, q.index + lech, xerr=s, fmt=mk, ms=4, color=mau, mec="#222222", mew=0.4, elinewidth=0.7, label=m)
    ax.axvline(0, color="#222222", lw=0.8)
    for i in range(len(q)):
        if i % 2:
            ax.axhspan(i - 0.5, i + 0.5, color="#F5F5F5", zorder=0, lw=0)
    ngan_vi = {"name_mentions_big_brand": "Tên mượn hãng lớn", "positive_seller_rating": "% đánh giá tích cực", "ship_on_time_rate": "% giao đúng hạn",
               "phi_ship_chan": "Phí vận chuyển", "kw_anc": "Tên có chống ồn", "has_bluetooth": "Có khai Bluetooth", "discount_pct": "% giảm giá",
               "waterproof_group": "Chống nước", "has_ship_rate": "Có hiện % giao đúng hạn", "rating_score": "Điểm sao"}
    ngan_en = {"name_mentions_big_brand": "Borrows brand name", "positive_seller_rating": "Positive-rating share", "ship_on_time_rate": "On-time rate",
               "phi_ship_chan": "Shipping fee", "kw_anc": "Title: ANC", "kw_man_hinh_led": "Title: display/LED", "has_bluetooth": "Bluetooth declared",
               "discount_pct": "Discount", "waterproof_group": "Water resistance", "n_variants_capped": "Variants", "rating_score": "Star rating",
               "has_battery": "Battery declared"}
    ax.set_yticks(q.index, [(ngan_vi if vi else ngan_en).get(b, MT[b][0 if vi else 1]) for b in q.bien])
    ax.set_ylim(-0.6, len(q) - 0.4)
    ax.set_xlabel("Mức giảm R² khi xáo biến" if vi else "Drop in R² when permuted")
    ax.xaxis.set_major_formatter(lambda v, _: so(v, nn, 1))
    ax.legend(loc="lower right", fontsize=7.5, handletextpad=0.2, borderpad=0.4)
    # (b)
    y, vt, nh, dau = 0, [], [], []
    for loai, g in pk.groupby("loai_nhom", sort=False):
        dau.append((y, loai if vi else LOAI_EN[loai]))
        y -= 1
        for _, r in g.iterrows():
            nhan = r.nhom if vi else PK_EN.get(r.nhom, r.nhom)
            vt.append(y)
            nh.append((f"{nhan} (n = {r.n})", r))
            y -= 1
    C = {"Toàn mẫu": ("#222222", ""), "Tứ phân vị giá thật": (st.OKABE_ITO["vermilion"], "////"), "Tứ phân vị giá dự đoán": (st.OKABE_ITO["orange"], "...."),
         "Nhóm thương hiệu": (st.OKABE_ITO["blue"], ""), "Loại tai nghe": (st.OKABE_ITO["sky_blue"], "\\\\\\\\"), "Đợt thu thập": (st.OKABE_ITO["neutral_gray"], ""),
         "Shop": (st.OKABE_ITO["bluish_green"], "xxxx"), "LazMall": (st.OKABE_ITO["reddish_purple"], "")}
    for v, (_, r) in zip(vt, nh):
        mau, h = C[r.loai_nhom]
        b1.barh(v, r.sai_so_trung_vi_pct, 0.72, color=mau, hatch=h, edgecolor="white" if h else mau, lw=0.4)
        b1.text(r.sai_so_trung_vi_pct + 1.5, v, so(r.sai_so_trung_vi_pct, nn), va="center", fontsize=7.5)
        b2.plot([0, r.do_lech_pct], [v, v], color=mau, lw=1.2)
        b2.plot(r.do_lech_pct, v, "o" if r.do_lech_pct >= 0 else "s", ms=4, color=mau, mec="#222222", mew=0.4)
        ben = 1 if r.do_lech_pct >= 0 else -1
        b2.text(r.do_lech_pct + ben * 4, v, so(r.do_lech_pct, nn, 0, True), va="center", ha="left" if ben > 0 else "right", fontsize=7.5)
    for v, t in dau:
        b1.text(-1.62, v, t, transform=b1.get_yaxis_transform(), fontweight="bold", fontsize=8, va="center")
    b1.set_yticks(vt, [t for t, _ in nh])
    b2.set_yticks([])
    for a_ in (b1, b2):
        a_.set_ylim(y + 0.4, 0.6)
        a_.grid(axis="y", visible=False)
    b1.set_xlim(0, pk.sai_so_trung_vi_pct.max() * 1.3)
    b2.set_xlim(-72, max(100, pk.do_lech_pct.max() + 45))     # chừa chỗ cho nhãn số ngoài cùng
    b2.axvline(0, color="#222222", lw=0.8)
    b1.set_xlabel("Sai số trung vị (%)" if vi else "Median error (%)")
    b2.set_xlabel("Độ lệch (%)" if vi else "Bias (%)")
    b2.set_xticks([-50, 0, 50], ["−50", "0", "+50"])
    for a_ in (ax, b1, b2):
        a_.tick_params(labelsize=7.8)
        a_.tick_params(axis="y", length=0)
    fig.text(0.005, 0.955, "(a)", fontweight="bold", fontsize=9)
    fig.text(0.44, 0.955, "(b)", fontweight="bold", fontsize=9)
    st.save_academic_figure(fig, HINH / f"fig_06_feature_importance_and_error_audit{duoi}_{nn}", tight=False)
    plt.close(fig)


# =====================================================================================================
def mot_bo_bien(so_bien: int, bo: tuple, duoi: str, tinh_lai_quan_trong: bool) -> None:
    """Hệ số, sai số, độ vững, độ quan trọng, hình 5 và 6 cho một bộ biến."""
    print(f"=== {so_bien} biến ===")
    tr, k_he_so = TAP["tap"][0], 29 - len(bo)
    U, kq = {}, {}
    for k, d in (("tap", tr), ("tap_shop", TAP["tap_shop"][0]), ("toan_mau", ABT)):
        U[k], kq[k] = uoc_luong(d, bo, boot=True)
        assert len(d) == {"tap": 1198, "tap_shop": 1191, "toan_mau": 1498}[k] and len(U[k]) == k_he_so + 1
        mat = U[k].index[(U[k].p_hc3 < 0.05) & (U[k].p_cum >= 0.05)].tolist()
        dem = ", ".join(f"{t}: {(U[k]['p_' + c][1:] < .05).sum()}/{k_he_so}" for t, c in (("HC3", "hc3"), ("cụm", "cum"), ("wild", "wild")))
        print(f"  {k}: n = {len(d)}, {d.seller_name.nunique()} shop; p<0,05 {dem}; mất ý nghĩa: {mat}")
    vif = dt.vif(thiet_ke(tr, hoc_trung_vi(tr), bo))
    ghi(bang_giai_thich(U, kq["tap"], vif, bo), "bang_giai_thich_20_bien_bo_phi_ship" if bo else "bang_giai_thich_21_bien_m2c")
    pk = sai_so_phan_khuc(du_doan_ngoai_mau(bo))
    ghi(pk, f"bang_minh_bach_sai_so_phan_khuc{duoi}")
    ghi(do_vung(bo), f"bang_minh_bach_do_vung{duoi}")
    ten_qt = f"bang_minh_bach_do_quan_trong{duoi}"
    if tinh_lai_quan_trong or not (BANG / f"{ten_qt}.csv").exists():
        ghi(do_quan_trong(bo), ten_qt)
    qt = pd.read_csv(BANG / f"{ten_qt}.csv")
    assert set(qt.bien) == set(BIEN) - set(bo)
    for nn in ("vi", "en"):
        hinh_5(U["tap"], len(tr), tr.seller_name.nunique(), nn, bo, duoi)
        hinh_6(qt, pk, nn, duoi)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--do-quan-trong", action="store_true", help="tính lại permutation importance (vài phút)")
    ts = ap.parse_args()
    t0 = time.time()
    print("1. Tái lập số đã công bố")
    tl = tai_lap()
    print(tl.to_string(index=False))
    ghi(tl, "bang_minh_bach_tai_lap_so_cong_bo")
    tr = TAP["tap"][0]
    print("2. Dòng chảy biến")
    p3, pc = chon_bien_m2(tr)
    ghi(dong_chay(p3), "bang_dong_chay_bien_80_66_28_21")
    print("3. Rò rỉ giá")
    kb, bg, bc = ro_ri()
    ghi(kb, "bang_minh_bach_ro_ri_gia")
    ghi(bg, "bang_minh_bach_phi_ship_shop_lon_nhat")
    ghi(bc, "bang_minh_bach_bang_chung_khac")
    for so_bien, bo, duoi in ((20, BO_SHIP, DUOI_20), (21, (), "")):
        mot_bo_bien(so_bien, bo, duoi, ts.do_quan_trong)
    print(f"Xong trong {time.time() - t0:.0f} giây")


if __name__ == "__main__":
    main()
