# -*- coding: utf-8 -*-
"""
dac_trung.py – Chuẩn bị đặc trưng cho mô hình dự đoán giá (đồ án DS111, GĐ6).

Góc nhìn (nhóm chốt 05/12/2026): mô hình phục vụ NGƯỜI MUA kiểm tra một sản phẩm có đang bán ở giá hợp lý
không. Vì vậy mọi thông tin hiện trên trang sản phẩm lúc mua đều được dùng, kể cả lượt bán, số đánh giá,
điểm sao, % giảm. Chỉ loại giá gốc: giá = giá gốc × (1 − % giảm), nên giá gốc gần như chứa luôn đáp án.

Dùng chung cho notebook 04 (tạo bảng đặc trưng) và notebook 05 (mô hình):

    tao_dac_trung(df)      thêm các cột đặc trưng mới vào tập sạch (không điền khuyết)
    chia_train_test(abt)   gán cột 'tap' = train/test, phân tầng theo nhóm thương hiệu × đợt thu thập
    chia_theo_shop(abt)    gán cột 'tap_shop' = train/test, shop ở test KHÔNG xuất hiện ở train (bổ sung 06/12)
    cv_theo_shop(...)      cross-validation theo shop, lặp nhiều cách chia shop vào các fold (bổ sung 06/12)
    tao_abt(sach)          tập sạch → bảng đặc trưng hoàn chỉnh (tao_dac_trung → chia_train_test → chia_theo_shop, chọn cột COT_XUAT)
    tao_tu_dien(abt)       từ điển đặc trưng; kiem_tra_abt(abt, sach) các kiểm tra tự động; ghi_abt(abt, thu_muc) ghi 2 file
    vif(X)                 hệ số phóng đại phương sai, tính bằng LinearRegression (không cần statsmodels)
    tao_bo_tien_xu_ly()    ColumnTransformer của sklearn: điền trung vị / nhóm phổ biến + chuẩn hóa + one-hot,
                           chỉ học trên tập train (đặt bên trong Pipeline)

Chạy cả bước tạo bảng đặc trưng bằng một lệnh (ở thư mục gốc repo):  python src/dac_trung.py

Quy ước: file đặc trưng GIỮ NaN. Việc điền khuyết chỉ làm trong Pipeline, học từ tập train
(PIPELINE_DO_AN.md, mục 7, quy tắc 1).
"""
from __future__ import annotations

import argparse
import os
import sys

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import PredefinedSplit, StratifiedGroupKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

MUC_TIEU = "log_price"                     # log10(giá)
RANDOM_STATE = 42
TY_LE_TEST = 0.2
NGUONG_SHIP_100K = 1.0                     # chặn trên phí vận chuyển ở 100 nghìn đồng (đơn vị: 100 nghìn)

# ---- Đặc trưng định lượng (điền trung vị của tập train, rồi chuẩn hóa) ----
COT_SO = [
    "positive_seller_rating",   # % đánh giá tích cực của shop
    "ship_on_time_rate",        # % giao đúng hạn
    "shop_age_years",           # tuổi shop (thiếu 53%)
    "bluetooth_version_num",    # phiên bản Bluetooth (thiếu 24%)
    "battery_hours_clean",      # giờ pin (thiếu 71%)
    "discount_pct",             # % giảm hiển thị
    "rating_score",             # điểm sao (trống khi chưa có đánh giá)
    "log_sold",                 # log10(1 + lượt bán)
    "log_reviews",              # log10(1 + số đánh giá)
    "n_variants_capped",        # số biến thể (đã chặn trên)
    "shipping_fee",             # phí vận chuyển hiển thị
]
# ---- Cờ 0/1 (không cần điền) ----
COT_CO = [
    "is_lazmall",
    "kw_anc", "kw_ai_dich", "kw_man_hinh_led", "kw_chinh_hang",
    "name_mentions_big_brand",
    # cờ khuyết: cho mô hình biết giá trị đã điền là giả
    # has_rating thay has_reviews (06/12): 20 dòng có số đánh giá > 0 nhưng không có điểm sao, nên cờ khuyết
    # của rating_score phải là rating_score.notna(); thông tin "có đánh giá" đã nằm trong log_reviews = 0.
    "has_battery", "has_shop_age", "has_bluetooth", "has_ship_rate", "has_rating", "has_sold",
]
# ---- Đặc trưng phân loại (one-hot, bỏ nhóm tham chiếu) ----
COT_PHAN_LOAI = {
    "brand_group": "Không thương hiệu",
    "product_group": "Không dây (TWS)",
    "location_group": "Nước ngoài",
    "waterproof_group": "Không khai báo",
    "warranty_group": "Không bảo hành",
}
DAC_TRUNG = COT_SO + COT_CO + list(COT_PHAN_LOAI)

# Cột giữ lại để nhận diện, phân tầng, kiểm tra độ vững (không đưa vào mô hình)
COT_THONG_TIN = ["item_id", "name", "seller_name", "price", "dot_thu_thap", "price_outlier", "lazmall_inferred"]

# Shop chiếm nhiều dòng nhất (278/1499 dòng, notebook 04 mục D): dùng để kiểm tra độ vững
SHOP_LON = "Prime Supply_Play Life"

# Biến cân nhắc nhưng không dùng, kèm lý do (in ra trong notebook 04)
BIEN_LOAI = {
    "original_price": "giá = giá gốc × (1 − % giảm) → chứa luôn đáp án",
    "has_discount": "trùng thông tin với discount_pct = 0",
    "has_reviews": "thay bằng has_rating: 20 dòng có số đánh giá nhưng không có điểm sao; 'có đánh giá hay không' đã nằm trong log_reviews = 0",
    "is_authentic_guarantee": "gần như trùng is_lazmall (khớp 99,2%) → đa cộng tuyến",
    "warranty_months": "quan hệ hình chữ U với giá → thay bằng warranty_group",
    "has_warranty": "không liên quan có ý nghĩa với giá (p = 0,25)",
    "impedance_ohm": "không liên quan có ý nghĩa với giá (p = 0,61), thiếu 38%",
    "log_store_sold": "không liên quan có ý nghĩa với giá (p = 0,89)",
    "kw_gaming": "không liên quan có ý nghĩa với giá (p = 0,65)",
    "repurchase_rate": "liên hệ yếu (ρ = −0,13), thiếu 31%",
    "response_minutes": "liên hệ yếu (ρ = −0,11), thiếu 55%",
    "waterproof_ip": "thiếu 90% → đã gộp vào waterproof_group",
    "reviews_with_media, review_tag_repurchase": "đếm con của số đánh giá → trùng log_reviews",
    "search_page, crawl_time_vn, detail_lag_hours": "thông tin của quá trình cào, người mua không thấy",
    "so_thong_so_khai": "đếm từ chính các cờ has_* và bảo hành → đa cộng tuyến (VIF ≈ 9, notebook 04 mục F); liên hệ với giá yếu (ρ = −0,09)",
    "dot_thu_thap": "ngày chụp dữ liệu, sản phẩm mới không có → chỉ dùng để phân tầng và kiểm tra độ vững",
}


def tao_dac_trung(df: pd.DataFrame) -> pd.DataFrame:
    """Thêm đặc trưng mới vào tập sạch. Không điền khuyết."""
    d = df.copy()
    # Bảo hành: quan hệ chữ U với giá (notebook 03) → nhóm
    d["warranty_group"] = pd.cut(d.warranty_months, [-1, 0, 11, 1000],
                                 labels=["Không bảo hành", "1–11 tháng", "≥ 12 tháng"]).astype(object)
    d["warranty_group"] = d.warranty_group.fillna("Không rõ")     # 15 dòng trang không có mục bảo hành
    # Cờ khuyết còn thiếu trong tập sạch
    d["has_bluetooth"] = d.bluetooth_version_num.notna().astype(int)
    d["has_ship_rate"] = d.ship_on_time_rate.notna().astype(int)
    d["has_rating"] = d.rating_score.notna().astype(int)           # cờ khuyết đúng của rating_score
    # Phí vận chuyển đổi sang đơn vị 100 nghìn đồng và chặn trên ở 100 nghìn (tránh ngoại suy ở OLS)
    d["phi_ship_100k"] = d.shipping_fee / 1e5
    d["phi_ship_chan"] = d["phi_ship_100k"].clip(upper=NGUONG_SHIP_100K)
    # Tương tác thương hiệu × LazMall (ANOVA 2 yếu tố C.2): một biến phân loại 6 nhóm, dùng khi cần
    d["brand_lazmall"] = d.brand_group + " | " + d.is_lazmall.map({0: "Shop thường", 1: "LazMall"})
    return d


def chia_train_test(abt: pd.DataFrame, ty_le_test: float = TY_LE_TEST, random_state: int = RANDOM_STATE) -> pd.DataFrame:
    """Gán cột 'tap'. Phân tầng theo nhóm thương hiệu × đợt để hai tập có cùng cơ cấu."""
    tang = abt.brand_group + "_" + abt.dot_thu_thap.astype(str)
    train_idx, _ = train_test_split(abt.index, test_size=ty_le_test, random_state=random_state, stratify=tang)
    out = abt.copy()
    out["tap"] = np.where(out.index.isin(train_idx), "train", "test")
    return out


def chia_theo_shop(abt: pd.DataFrame, ty_le_test: float = TY_LE_TEST, so_lan_thu: int = 100) -> pd.DataFrame:
    """Gán cột 'tap_shop'. Cả shop vào cùng một tập: shop ở test chưa từng xuất hiện ở train.

    Vì một shop chiếm 18,5% số dòng, một lần chia ngẫu nhiên theo shop có thể cho tập test quá nhỏ hoặc lệch
    cơ cấu. Vì vậy thử StratifiedGroupKFold với random_state = 0..so_lan_thu−1, mỗi lần xét cả k fold, chọn fold
    có (tỉ lệ dòng gần ty_le_test nhất) + (cơ cấu thương hiệu × đợt gần toàn bộ nhất).
    Tiêu chí chọn KHÔNG dùng giá, nên không làm lộ biến mục tiêu. Kết quả cố định (tất định)."""
    tang = (abt.brand_group + "_" + abt.dot_thu_thap.astype(str)).values
    co_cau = pd.Series(tang).value_counts(normalize=True)
    k = round(1 / ty_le_test)
    tot, test_tot = np.inf, None
    for rs in range(so_lan_thu):
        for _, test_idx in StratifiedGroupKFold(n_splits=k, shuffle=True, random_state=rs).split(abt, tang, groups=abt.seller_name):
            lech = abs(len(test_idx) / len(abt) - ty_le_test) +                 (pd.Series(tang[test_idx]).value_counts(normalize=True).reindex(co_cau.index, fill_value=0) - co_cau).abs().sum()
            if lech < tot:
                tot, test_tot = lech, test_idx
    out = abt.copy()
    out["tap_shop"] = "train"
    out.iloc[test_tot, out.columns.get_loc("tap_shop")] = "test"
    return out


def cv_theo_shop(mo_hinh, X: pd.DataFrame, y: pd.Series, shop: pd.Series, k: int = 5, so_lan: int = 10,
                 scoring: str = "r2") -> np.ndarray:
    """Cross-validation theo shop, lặp `so_lan` lần với các cách xếp shop vào k fold khác nhau.
    Trả về điểm trung bình của từng lần lặp. Cách này không phụ thuộc phiên bản sklearn
    (GroupKFold không xáo trộn nên kết quả đổi theo phiên bản: 0,546 và 0,564 trên hai máy)."""
    shop = pd.Series(np.asarray(shop))
    ds_shop = np.sort(shop.unique())
    diem = []
    for lan in range(so_lan):
        fold = np.random.RandomState(lan).permutation(len(ds_shop)) % k
        tach = PredefinedSplit(shop.map(dict(zip(ds_shop, fold))).values)
        diem.append(cross_val_score(mo_hinh, X, y, cv=tach, scoring=scoring).mean())
    return np.array(diem)


def vif(X: pd.DataFrame) -> pd.Series:
    """VIF_j = 1 / (1 − R²_j), R²_j là R² khi hồi quy cột j theo các cột còn lại (Bài 05)."""
    X = pd.DataFrame(X)
    ket_qua = {}
    for c in X.columns:
        khac = X.drop(columns=c)
        r2 = LinearRegression().fit(khac, X[c]).score(khac, X[c])
        ket_qua[c] = np.inf if r2 >= 1 else 1 / (1 - r2)
    return pd.Series(ket_qua).sort_values(ascending=False)


def tao_bo_tien_xu_ly(cot_so=None, cot_co=None, cot_phan_loai=None, chuan_hoa: bool = True) -> ColumnTransformer:
    """Bộ tiền xử lý đặt trong Pipeline: mọi thống kê (trung vị, trung bình, độ lệch chuẩn, các nhóm) học từ train.
    chuan_hoa = False dùng cho mô hình cây (giữ đơn vị gốc để đọc ngưỡng phân nhánh)."""
    cot_so = COT_SO if cot_so is None else cot_so
    cot_co = COT_CO if cot_co is None else cot_co
    cot_phan_loai = COT_PHAN_LOAI if cot_phan_loai is None else cot_phan_loai
    buoc_so = [("dien", SimpleImputer(strategy="median"))]
    if chuan_hoa:
        buoc_so.append(("chuan_hoa", StandardScaler()))
    so = Pipeline(buoc_so)
    pl = Pipeline([("dien", SimpleImputer(strategy="most_frequent")),
                   ("onehot", OneHotEncoder(drop=[cot_phan_loai[c] for c in cot_phan_loai],
                                            handle_unknown="ignore", sparse_output=False))])
    return ColumnTransformer([("so", so, list(cot_so)),
                              ("co", "passthrough", list(cot_co)),
                              ("phan_loai", pl, list(cot_phan_loai))],
                             verbose_feature_names_out=False)


# =====================================================================================================
# Tạo bảng đặc trưng (ABT) hoàn chỉnh: dùng chung cho script src/dac_trung.py và notebook 04 mục G
# =====================================================================================================
COT_PHU = ["brand_lazmall", "warranty_months", "phi_ship_100k", "phi_ship_chan"]  # tùy chọn / phụ, không nằm trong DAC_TRUNG
COT_CHIA = ["tap", "tap_shop"]
COT_XUAT = COT_THONG_TIN + [MUC_TIEU] + DAC_TRUNG + COT_PHU + COT_CHIA

MO_TA = {
    "item_id": "Mã sản phẩm Lazada", "name": "Tên sản phẩm", "seller_name": "Tên shop", "price": "Giá bán (VND)",
    "dot_thu_thap": "Đợt thu thập (1: 13/11, 2: 19/11)", "price_outlier": "1 nếu giá ngoại lai (IQR trên log giá)",
    "lazmall_inferred": "1 nếu is_lazmall được suy ra từ huy hiệu", "log_price": "MỤC TIÊU: log10(giá)",
    "positive_seller_rating": "% đánh giá tích cực của shop", "ship_on_time_rate": "% giao đúng hạn",
    "shop_age_years": "Số năm shop hoạt động", "bluetooth_version_num": "Phiên bản Bluetooth",
    "battery_hours_clean": "Giờ pin (đã bỏ giá trị phi lý)", "discount_pct": "% giảm hiển thị",
    "rating_score": "Điểm sao (trống khi chưa có đánh giá)", "log_sold": "log10(1 + lượt bán); 0 = bán 0",
    "log_reviews": "log10(1 + số đánh giá)", "n_variants_capped": "Số biến thể (chặn trên)", "shipping_fee": "Phí vận chuyển (VND)",
    "phi_ship_100k": "Phí vận chuyển (100 nghìn đồng)",
    "phi_ship_chan": "Phí vận chuyển (100 nghìn đồng), chặn trên ở 100 nghìn",
    "is_lazmall": "1 nếu shop LazMall", "kw_anc": "Tên có chống ồn chủ động", "kw_ai_dich": "Tên có AI dịch",
    "kw_man_hinh_led": "Tên có màn hình/LED", "kw_chinh_hang": 'Tên tự ghi "chính hãng"',
    "name_mentions_big_brand": "Không thương hiệu nhưng tên mượn tên hãng lớn",
    "has_battery": "1 nếu có giờ pin", "has_shop_age": "1 nếu có tuổi shop", "has_bluetooth": "1 nếu có phiên bản Bluetooth",
    "has_ship_rate": "1 nếu có % giao đúng hạn", "has_rating": "1 nếu có điểm sao (cờ khuyết của rating_score)",
    "has_sold": "1 nếu có số liệu lượt bán",
    "brand_group": "Nhóm thương hiệu", "product_group": "Loại tai nghe", "location_group": "Nơi gửi hàng",
    "waterproof_group": "Thông tin chống nước", "warranty_group": "Nhóm bảo hành (0, 1–11, ≥ 12 tháng, không rõ)",
    "brand_lazmall": "Thương hiệu × LazMall (6 nhóm, cho công thức có tương tác)",
    "warranty_months": "Số tháng bảo hành, 0 = không (cột phụ)",
    "tap": "train / test (80/20, phân tầng thương hiệu × đợt, random_state = 42)",
    "tap_shop": "train / test chia theo shop (shop ở test không có ở train), dùng để kiểm tra độ vững",
}


def tao_abt(sach: pd.DataFrame) -> pd.DataFrame:
    """Tập sạch → bảng đặc trưng: tạo đặc trưng, gán cột tap và tap_shop, chọn cột xuất. Giữ NaN."""
    abt = chia_theo_shop(chia_train_test(tao_dac_trung(sach)))
    return abt[COT_XUAT].copy()


def _vai_tro(c: str) -> str:
    if c == MUC_TIEU:
        return "mục tiêu"
    if c in COT_SO:
        return "đặc trưng – định lượng"
    if c in COT_CO:
        return "đặc trưng – cờ 0/1"
    if c in COT_PHAN_LOAI:
        return "đặc trưng – phân loại"
    if c in COT_CHIA:
        return "chia tập"
    if c in COT_PHU:
        return "tùy chọn / phụ"
    return "thông tin"


def _xu_ly(c: str) -> str:
    if c in COT_SO:
        return "trung vị + chuẩn hóa"
    if c in COT_CO:
        return "giữ nguyên"
    if c in COT_PHAN_LOAI:
        return "nhóm phổ biến + one-hot (tham chiếu: " + COT_PHAN_LOAI[c] + ")"
    return ""


def tao_tu_dien(abt: pd.DataFrame) -> pd.DataFrame:
    """Từ điển đặc trưng: vai trò, mô tả, kiểu, % thiếu, cách xử lý trong Pipeline."""
    return pd.DataFrame({
        "cot": COT_XUAT,
        "vai_tro": [_vai_tro(c) for c in COT_XUAT],
        "mo_ta": [MO_TA[c] for c in COT_XUAT],
        "kieu": [str(abt[c].dtype) for c in COT_XUAT],
        "pct_thieu": [round(abt[c].isna().mean() * 100, 1) for c in COT_XUAT],
        "xu_ly_trong_pipeline": [_xu_ly(c) for c in COT_XUAT],
    })


def kiem_tra_abt(abt: pd.DataFrame, sach: pd.DataFrame) -> list[str]:
    """Các kiểm tra tự động cho bảng đặc trưng. Trả về danh sách lỗi (rỗng = đạt)."""
    loi = []
    def kt(dieu_kien: bool, mo_ta: str):
        if not dieu_kien:
            loi.append(mo_ta)
    kt(list(abt.columns) == COT_XUAT, "cột không đúng thứ tự/danh sách COT_XUAT")
    kt(len(abt) == len(sach), f"số dòng {len(abt)} khác tập sạch {len(sach)}")
    kt(abt.item_id.is_unique, "item_id bị trùng")
    kt(set(abt.item_id) == set(sach.item_id), "item_id không khớp tập sạch")
    for c in ["original_price", "has_reviews", "has_discount", "is_authentic_guarantee"]:
        kt(c not in abt.columns, f"có cột không được dùng: {c}")
    kt(abt[MUC_TIEU].notna().all(), "biến mục tiêu có ô trống")
    kt(np.allclose(abt[MUC_TIEU], np.log10(abt.price)), "log_price ≠ log10(price)")
    kt(abt[COT_SO].isna().any().any(), "file đặc trưng không còn ô trống: có thể đã điền khuyết trước Pipeline (rò rỉ)")
    for c in COT_CO:
        kt(abt[c].isin([0, 1]).all(), f"cờ {c} có giá trị ngoài 0/1")
    for c in COT_PHAN_LOAI:
        kt(abt[c].notna().all(), f"biến phân loại {c} có ô trống")
        kt(COT_PHAN_LOAI[c] in set(abt[c]), f"nhóm tham chiếu '{COT_PHAN_LOAI[c]}' không có trong {c}")
    kt((abt.has_rating == abt.rating_score.notna()).all(), "has_rating không khớp rating_score")
    for c in COT_CHIA:
        kt(set(abt[c]) == {"train", "test"}, f"{c} không chỉ gồm train/test")
        ty_le = (abt[c] == "test").mean()
        kt(0.15 <= ty_le <= 0.25, f"{c}: tỉ lệ test {ty_le:.1%} ngoài khoảng 15–25%")
    shop_test = set(abt.loc[abt.tap_shop == "test", "seller_name"])
    shop_train = set(abt.loc[abt.tap_shop == "train", "seller_name"])
    kt(not (shop_test & shop_train), "tap_shop: có shop vừa ở train vừa ở test")
    return loi


def ghi_abt(abt: pd.DataFrame, thu_muc) -> tuple:
    """Ghi bảng đặc trưng và từ điển (utf-8-sig để Excel đọc được tiếng Việt). Trả về hai đường dẫn."""
    import os
    os.makedirs(thu_muc, exist_ok=True)
    p_abt = os.path.join(thu_muc, "lazada_tai_nghe_abt.csv")
    p_td = os.path.join(thu_muc, "tu_dien_dac_trung.csv")
    abt.to_csv(p_abt, index=False, encoding="utf-8-sig")
    tao_tu_dien(abt).to_csv(p_td, index=False, encoding="utf-8-sig")
    return p_abt, p_td


def main(argv=None) -> int:
    """Tập sạch → bảng đặc trưng, kiểm tra tự động, ghi file. Thêm --kiem-tra để không ghi."""
    GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser(description="Tạo bảng đặc trưng (ABT) từ tập sạch.")
    ap.add_argument("--vao", default=os.path.join(GOC, "..", "DATA", "clean", "lazada_tai_nghe_clean.csv"), help="file tập sạch (mặc định: ../DATA/clean/lazada_tai_nghe_clean.csv)")
    ap.add_argument("--ra", default=os.path.join(GOC, "..", "DATA", "data_model"), help="thư mục ghi kết quả (mặc định: ../DATA/data_model)")
    ap.add_argument("--kiem-tra", action="store_true", help="chỉ tạo và kiểm tra, không ghi file")
    args = ap.parse_args(argv)

    sach = pd.read_csv(args.vao)
    print(f"[1] Tập sạch: {sach.shape[0]} dòng × {sach.shape[1]} cột  ({os.path.relpath(args.vao, GOC)})")

    abt = tao_abt(sach)
    print(f"[2-4] Bảng đặc trưng: {abt.shape[0]} dòng × {abt.shape[1]} cột; "
          f"{len(DAC_TRUNG)} đặc trưng ({len(COT_SO)} định lượng, {len(COT_CO)} cờ 0/1, {len(COT_PHAN_LOAI)} phân loại)")
    for c in COT_CHIA:
        test = abt[abt[c] == "test"]
        print(f"      {c:8s}: train {int((abt[c] == 'train').sum())} / test {len(test)} dòng "
              f"({len(test) / len(abt):.1%}, {test.seller_name.nunique()} shop)")
    thieu = abt[COT_SO].isna().mean().sort_values(ascending=False)
    print("      Ô trống giữ lại (điền trong Pipeline): " + ", ".join(f"{c} {v:.0%}" for c, v in thieu[thieu > 0].items()))

    loi = kiem_tra_abt(abt, sach)
    if loi:
        print(f"[5] KIỂM TRA KHÔNG ĐẠT ({len(loi)} lỗi), không ghi file:")
        for l in loi:
            print("      -", l)
        return 1
    print("[5] Kiểm tra tự động: đạt hết")

    if args.kiem_tra:
        print("[6] --kiem-tra: không ghi file")
        return 0
    p_abt, p_td = ghi_abt(abt, args.ra)
    print(f"[6] Đã ghi: {os.path.relpath(p_abt, GOC)} và {os.path.relpath(p_td, GOC)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
