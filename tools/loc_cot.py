# -*- coding: utf-8 -*-
"""Lọc 25 cột chuẩn từ tập dữ liệu sạch phục vụ bài toán dự đoán giá (log_price),
xuất ra thư mục data/data_model/.

Lưu ý quan trọng về rò rỉ dữ liệu (Data Leakage) & đa cộng tuyến:
- Bộ dữ liệu này được thiết kế RIÊNG cho bài toán dự đoán giá (`log_price`).
- Đã loại bỏ các cột gây target leakage trực tiếp với giá: `price`,
  `original_price`, `discount_pct`, `has_discount`.
- Giữ nguyên giá trị NaN (không `fillna()` sớm) để bước impute thực hiện
  bên trong Pipeline (tránh data leakage giữa tập train/test), đồng thời giữ
  kèm các cờ báo khuyết (`has_warranty_months`, `has_battery`, `has_shop_age`).
- Có giữ cả `log_sold` và `log_reviews` (r ≈ 0.728): hợp lệ khi dự đoán
  `log_price` (chỉ cần lưu ý đa cộng tuyến nhẹ nếu dùng Linear Regression thuần;
  Ridge/Lasso/Random Forest/XGBoost xử lý tốt). TUYỆT ĐỐI KHÔNG dùng bộ file này
  với biến `log_reviews` để dự đoán `log_sold` vì sẽ gây rò rỉ dữ liệu.

Chạy:
    python tools/loc_cot.py
"""
import argparse
import os
import sys

import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

GOC = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MAC_DINH_VAO = os.path.join(GOC, "data", "clean", "lazada_tai_nghe_clean.csv")
MAC_DINH_RA = os.path.join(GOC, "data", "data_model", "lazada_tai_nghe_25cot.csv")

COT_25 = [
    # Biến mục tiêu (target)
    "log_price",
    # Đặc trưng phân loại & thương hiệu / shop
    "brand_group",
    "product_group",
    "location_group",
    "waterproof_group",
    "is_lazmall",
    # Uy tín & vận hành shop
    "positive_seller_rating",
    "ship_on_time_rate",
    "shop_age_years",
    # Tín hiệu thị trường (hợp lệ cho bài toán dự đoán giá, KHÔNG dùng log_reviews để đoán log_sold)
    "log_sold",
    "log_reviews",
    "rating_score",
    "n_variants_capped",
    # Thông số kỹ thuật & mức đầy đủ thông tin
    "so_thong_so_khai",
    "warranty_months",
    "bluetooth_version_num",
    "battery_hours_clean",
    # Cờ báo khuyết (Missingness Indicators)
    "has_warranty_months",
    "has_battery",
    "has_shop_age",
    # Từ khóa tính năng trích xuất từ tên sản phẩm
    "kw_anc",
    "kw_gaming",
    "kw_ai_dich",
    "kw_man_hinh_led",
    "kw_chinh_hang",
]


def loc_cot(duong_dan_vao: str = MAC_DINH_VAO, duong_dan_ra: str = MAC_DINH_RA) -> pd.DataFrame:
    if not os.path.exists(duong_dan_vao):
        raise FileNotFoundError(f"Không tìm thấy file đầu vào: {duong_dan_vao}")

    df = pd.read_csv(duong_dan_vao)
    thieu = [c for c in COT_25 if c not in df.columns]
    if thieu:
        raise ValueError(f"Thiếu các cột trong dữ liệu đầu vào: {thieu}")

    df_loc = df[COT_25].copy()
    os.makedirs(os.path.dirname(os.path.abspath(duong_dan_ra)), exist_ok=True)
    df_loc.to_csv(duong_dan_ra, index=False, encoding="utf-8-sig")
    return df_loc


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Lọc 25 cột chuẩn từ dữ liệu sạch Lazada cho bài toán dự đoán giá (log_price)."
    )
    parser.add_argument("--input", default=MAC_DINH_VAO, help="Đường dẫn file CSV đầu vào")
    parser.add_argument("--output", default=MAC_DINH_RA, help="Đường dẫn file CSV đầu ra")
    args = parser.parse_args()

    df_loc = loc_cot(args.input, args.output)
    print(f"Đầu vào   : {os.path.relpath(args.input, GOC)}")
    print(f"Đầu ra    : {os.path.relpath(args.output, GOC)}")
    print(f"Kích thước: {df_loc.shape[0]} dòng × {df_loc.shape[1]} cột")
    print(f"Các cột   : {', '.join(df_loc.columns)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
