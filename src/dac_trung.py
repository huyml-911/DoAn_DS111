# -*- coding: utf-8 -*-
"""
dac_trung.py – Chuẩn bị đặc trưng cho mô hình dự đoán giá (đồ án DS111, GĐ6).

Góc nhìn (nhóm chốt 05/12/2026): mô hình phục vụ NGƯỜI MUA kiểm tra một sản phẩm có đang bán ở giá hợp lý
không. Vì vậy mọi thông tin hiện trên trang sản phẩm lúc mua đều được dùng, kể cả lượt bán, số đánh giá,
điểm sao, % giảm. Chỉ loại giá gốc: giá = giá gốc × (1 − % giảm), nên giá gốc gần như chứa luôn đáp án.

Dùng chung cho notebook 04 (tạo bảng đặc trưng) và notebook 05 (mô hình):

    tao_dac_trung(df)      thêm các cột đặc trưng mới vào tập sạch (không điền khuyết)
    chia_train_test(abt)   gán cột 'tap' = train/test, phân tầng theo nhóm thương hiệu × đợt thu thập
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
from sklearn.model_selection import train_test_split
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
    "has_battery", "has_shop_age", "has_bluetooth", "has_ship_rate", "has_reviews", "has_sold",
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

# Biến cân nhắc nhưng không dùng, kèm lý do (in ra trong notebook 04)
BIEN_LOAI = {
    "original_price": "giá = giá gốc × (1 − % giảm) → chứa luôn đáp án",
    "has_discount": "trùng thông tin với discount_pct = 0",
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
