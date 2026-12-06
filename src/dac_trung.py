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
    vif(X)                 hệ số phóng đại phương sai, tính bằng LinearRegression (không cần statsmodels)
    tao_bo_tien_xu_ly()    ColumnTransformer của sklearn: điền trung vị / nhóm phổ biến + chuẩn hóa + one-hot,
                           chỉ học trên tập train (đặt bên trong Pipeline)

Quy ước: file đặc trưng GIỮ NaN. Việc điền khuyết chỉ làm trong Pipeline, học từ tập train
(PIPELINE_DO_AN.md, mục 7, quy tắc 1).
"""
from __future__ import annotations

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


def tao_bo_tien_xu_ly(cot_so=None, cot_co=None, cot_phan_loai=None) -> ColumnTransformer:
    """Bộ tiền xử lý đặt trong Pipeline: mọi thống kê (trung vị, trung bình, độ lệch chuẩn, các nhóm) học từ train."""
    cot_so = COT_SO if cot_so is None else cot_so
    cot_co = COT_CO if cot_co is None else cot_co
    cot_phan_loai = COT_PHAN_LOAI if cot_phan_loai is None else cot_phan_loai
    so = Pipeline([("dien", SimpleImputer(strategy="median")), ("chuan_hoa", StandardScaler())])
    pl = Pipeline([("dien", SimpleImputer(strategy="most_frequent")),
                   ("onehot", OneHotEncoder(drop=[cot_phan_loai[c] for c in cot_phan_loai],
                                            handle_unknown="ignore", sparse_output=False))])
    return ColumnTransformer([("so", so, list(cot_so)),
                              ("co", "passthrough", list(cot_co)),
                              ("phan_loai", pl, list(cot_phan_loai))],
                             verbose_feature_names_out=False)
