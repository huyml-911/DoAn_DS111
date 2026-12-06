# -*- coding: utf-8 -*-
"""
tao_abt.py – Bước data engineering của đồ án DS111: tập sạch → bảng đặc trưng (ABT) cho mô hình dự đoán giá.

Chạy ở thư mục gốc repo:
    python src/tao_abt.py                      # đọc data/clean, ghi data/data_model
    python src/tao_abt.py --kiem-tra           # chỉ tạo và kiểm tra, không ghi file
    python src/tao_abt.py --vao <csv> --ra <thư mục>

Các bước (logic nằm trong src/dac_trung.py, notebook 04 gọi đúng các hàm này nên hai nơi luôn ra cùng một file):
    1. Đọc tập sạch (notebook 01).
    2. Tạo đặc trưng mới: nhóm bảo hành, cờ khuyết has_bluetooth / has_ship_rate / has_rating, cột brand_lazmall.
    3. Gán cột `tap` (80/20, phân tầng thương hiệu × đợt, random_state = 42) và `tap_shop` (chia theo shop).
    4. Chọn cột xuất (COT_XUAT). GIỮ NaN: điền khuyết chỉ làm trong Pipeline, học từ train.
    5. Chạy các kiểm tra tự động (kiem_tra_abt). Có lỗi thì dừng, không ghi file.
    6. Ghi lazada_tai_nghe_abt.csv và tu_dien_dac_trung.csv.

Giải thích lý do từng bước, biểu đồ và nhận xét: notebooks/04_chuan_bi_dac_trung.ipynb.
"""
from __future__ import annotations

import argparse
import os
import sys

import pandas as pd

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # thư mục gốc repo
sys.path.insert(0, os.path.join(GOC, "src"))
import dac_trung as dt  # noqa: E402

VAO_MAC_DINH = os.path.join(GOC, "data", "clean", "lazada_tai_nghe_clean.csv")
RA_MAC_DINH = os.path.join(GOC, "data", "data_model")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Tạo bảng đặc trưng (ABT) từ tập sạch.")
    ap.add_argument("--vao", default=VAO_MAC_DINH, help="file tập sạch (mặc định: data/clean/lazada_tai_nghe_clean.csv)")
    ap.add_argument("--ra", default=RA_MAC_DINH, help="thư mục ghi kết quả (mặc định: data/data_model)")
    ap.add_argument("--kiem-tra", action="store_true", help="chỉ tạo và kiểm tra, không ghi file")
    args = ap.parse_args(argv)

    sach = pd.read_csv(args.vao)
    print(f"[1] Tập sạch: {sach.shape[0]} dòng × {sach.shape[1]} cột  ({os.path.relpath(args.vao, GOC)})")

    abt = dt.tao_abt(sach)
    print(f"[2-4] Bảng đặc trưng: {abt.shape[0]} dòng × {abt.shape[1]} cột; "
          f"{len(dt.DAC_TRUNG)} đặc trưng ({len(dt.COT_SO)} định lượng, {len(dt.COT_CO)} cờ 0/1, {len(dt.COT_PHAN_LOAI)} phân loại)")
    for c in dt.COT_CHIA:
        test = abt[abt[c] == "test"]
        print(f"      {c:8s}: train {int((abt[c] == 'train').sum())} / test {len(test)} dòng "
              f"({len(test) / len(abt):.1%}, {test.seller_name.nunique()} shop)")
    thieu = abt[dt.COT_SO].isna().mean().sort_values(ascending=False)
    print("      Ô trống giữ lại (điền trong Pipeline): " + ", ".join(f"{c} {v:.0%}" for c, v in thieu[thieu > 0].items()))

    loi = dt.kiem_tra_abt(abt, sach)
    if loi:
        print(f"[5] KIỂM TRA KHÔNG ĐẠT ({len(loi)} lỗi), không ghi file:")
        for l in loi:
            print("      -", l)
        return 1
    print("[5] Kiểm tra tự động: đạt hết")

    if args.kiem_tra:
        print("[6] --kiem-tra: không ghi file")
        return 0
    p_abt, p_td = dt.ghi_abt(abt, args.ra)
    print(f"[6] Đã ghi: {os.path.relpath(p_abt, GOC)} và {os.path.relpath(p_td, GOC)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
