"""Demo: chạy lại pipeline đồ án DS111 từ dữ liệu thô, in con số chính sau mỗi bước.

Chạy ở thư mục gốc repo (dùng Python của .venv):
    .venv\\Scripts\\python.exe -X utf8 tools\\chay_tu_raw.py            # đủ 8 bước (khoảng 9 phút)
    .venv\\Scripts\\python.exe -X utf8 tools\\chay_tu_raw.py --nhanh    # bước 1, 2, 4, 8 (khoảng 2 phút)
    .venv\\Scripts\\python.exe -X utf8 tools\\chay_tu_raw.py --buoc 1 4 # chỉ các bước chọn
    .venv\\Scripts\\python.exe -X utf8 tools\\chay_tu_raw.py --xem      # không chạy, chỉ in số từ file đang có

Các bước (số bước = số notebook):
    1  raw → tập sạch               notebooks/01_lam_sach_du_lieu.ipynb
    2  EDA (8 câu hỏi, 6 hình)      notebooks/02_eda.ipynb
    3  tương quan + ANOVA           notebooks/03_tuong_quan_anova.ipynb
    4  tập sạch → bảng đặc trưng    notebooks/04_chuan_bi_dac_trung.ipynb
    5  mô hình OLS M2c              notebooks/05_mo_hinh.ipynb
    6  so sánh 3 mô hình            notebooks/06_so_sanh_mo_hinh.ipynb
    7  Bonferroni, sai số theo nhóm notebooks/07_bo_sung_sai_so_va_bonferroni.ipynb
    8  dữ liệu cho Power BI         src/xuat_power_bi.py
Notebook chạy tại chỗ (--inplace): output trong notebook được làm mới, mở ra là thấy kết quả lần chạy này.
"""
import argparse
import json
import os
import subprocess
import sys
import time

import pandas as pd

GOC = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PY = sys.executable


def doc(p):
    return pd.read_csv(os.path.join(GOC, p), encoding='utf-8-sig', low_memory=False)


# ---------- con số chính sau mỗi bước (đọc từ file đầu ra) ----------
def so_raw():
    r = doc('data/raw/lazada_tai_nghe_1500.csv')
    return [f'Dữ liệu thô: {r.shape[0]} dòng × {r.shape[1]} cột (data/raw/lazada_tai_nghe_1500.csv)']


def so_b1():
    c = doc('data/clean/lazada_tai_nghe_clean.csv')
    nk = doc('bao_cao/bang/nb01_nhat_ky_lam_sach.csv')
    return [f'Tập sạch: {c.shape[0]} dòng × {c.shape[1]} cột, {c["sold_num"].notna().sum()} dòng có lượt bán',
            f'Nhật ký làm sạch: {len(nk)} bước (bao_cao/bang/nb01_nhat_ky_lam_sach.csv)']


def so_b2():
    c = doc('data/clean/lazada_tai_nghe_clean.csv')
    return [f'Giá trung vị {c["price"].median():,.0f} đ; lượt bán trung vị {c["sold_num"].median():.0f}',
            'Hình hinh_01 → hinh_06 trong bao_cao/hinh/']


def so_b3():
    a = doc('bao_cao/bang/nb03_anova_1_yeu_to.csv')
    co = (a['p-value'] < 0.05).sum()
    h1 = a[(a['Biến số'] == 'log_price') & (a['Yếu tố'] == 'brand_group')]['η²'].iloc[0]
    h4 = a[(a['Biến số'] == 'log_sold') & (a['Yếu tố'] == 'brand_group')]['η²'].iloc[0]
    return [f'10 ANOVA một yếu tố: {co}/{len(a)} có ý nghĩa ở α = 0,05',
            f'Nhóm thương hiệu: η² với giá = {h1:.3f}, với lượt bán = {h4:.3f}']


def so_b7():
    b = doc('bao_cao/bang/nb07_anova_bonferroni_holm.csv')
    doi = (b['Đổi kết luận?'].astype(str).str.strip().str.lower().isin(['có', 'co', 'true'])).sum()
    return [f'Hiệu chỉnh Bonferroni/Holm: {doi}/{len(b)} kết luận bị đổi']


def so_b4():
    a = doc('data/data_model/lazada_tai_nghe_abt.csv')
    t = a['tap'].value_counts()
    return [f'Bảng đặc trưng: {a.shape[0]} dòng × {a.shape[1]} cột; train {t.get("train", 0)} / test {t.get("test", 0)}']


def so_b5():
    j = json.load(open(os.path.join(GOC, 'Model/ols_M2c_gon_chan_ship_v1.json'), encoding='utf-8'))
    dg = j['danh_gia']
    k = doc('data/clean/ket_qua_du_doan.csv')['danh_gia_gia'].value_counts()
    return [f'OLS M2c ({dg["cv_train"]["so_bien"]} biến): CV R²(log giá) = {dg["cv_train"]["cv_r2_log"]:.3f}, '
            f'test R² = {dg["test_tap"]["r2_log"]:.3f}, sai số trung vị {dg["test_tap"]["sai_so_trung_vi_pct"]:.1f}%',
            'Đánh giá giá: ' + ', '.join(f'{n} {v}' for n, v in k.items())]


def so_b6():
    s = doc('Model/so_sanh_3_mo_hinh.csv').set_index(doc('Model/so_sanh_3_mo_hinh.csv').columns[0])
    return [f'{i}: CV ngẫu nhiên {r["CV ngẫu nhiên"]:.3f}, CV theo shop {r["CV theo shop"]:.3f}' for i, r in s.iterrows()]


def so_b8():
    f = doc('dashboard/du_lieu/Fact_SanPham.csv')
    d = doc('dashboard/doi_chieu_so_lieu.csv')
    return [f'Fact_SanPham: {len(f)} dòng, {f["seller_name"].nunique()} shop; bảng đối chiếu {len(d)} số '
            '(dashboard/doi_chieu_so_lieu.csv)']


BUOC = {
    1: ('raw → tập sạch', 'notebooks/01_lam_sach_du_lieu.ipynb', so_b1),
    2: ('EDA', 'notebooks/02_eda.ipynb', so_b2),
    3: ('Tương quan + ANOVA', 'notebooks/03_tuong_quan_anova.ipynb', so_b3),
    4: ('Bảng đặc trưng (ABT)', 'notebooks/04_chuan_bi_dac_trung.ipynb', so_b4),
    5: ('Mô hình OLS M2c', 'notebooks/05_mo_hinh.ipynb', so_b5),
    6: ('So sánh 3 mô hình', 'notebooks/06_so_sanh_mo_hinh.ipynb', so_b6),
    7: ('Bonferroni, sai số theo nhóm', 'notebooks/07_bo_sung_sai_so_va_bonferroni.ipynb', so_b7),
    8: ('Dữ liệu cho Power BI', 'src/xuat_power_bi.py', so_b8),
}
THU_TU = [1, 2, 3, 4, 5, 6, 7, 8]


def chay(file):
    if file.endswith('.ipynb'):
        lenh = [PY, '-X', 'utf8', '-m', 'jupyter', 'nbconvert', '--to', 'notebook', '--execute', '--inplace',
                '--ExecutePreprocessor.timeout=1800', os.path.basename(file)]
        cwd = os.path.join(GOC, 'notebooks')
    else:
        lenh, cwd = [PY, '-X', 'utf8', file], GOC
    kq = subprocess.run(lenh, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if kq.returncode != 0:
        print(kq.stdout[-2000:], kq.stderr[-3000:], sep='\n')
        sys.exit(f'LỖI ở {file}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--buoc', type=int, nargs='+', choices=sorted(BUOC), help='chỉ chạy các bước này')
    ap.add_argument('--nhanh', action='store_true', help='chỉ chạy bước 1, 2, 4, 8')
    ap.add_argument('--xem', action='store_true', help='không chạy, chỉ in số từ file đang có')
    a = ap.parse_args()
    chon = set(a.buoc or ([1, 2, 4, 8] if a.nhanh else THU_TU))

    print('=' * 78)
    print('ĐỒ ÁN DS111 – tai nghe Bluetooth trên Lazada: chạy lại từ dữ liệu thô')
    print('=' * 78)
    for d in so_raw():
        print('  ' + d)
    tong = time.time()
    for b in THU_TU:
        ten, file, so = BUOC[b]
        if b not in chon:
            continue
        print(f'\n[Bước {b}] {ten}  ({file})')
        if not a.xem:
            print('  đang chạy ...', end='', flush=True)
            t = time.time()
            chay(file)
            print(f'\r  xong sau {time.time() - t:.0f} giây')
        for d in so():
            print('  → ' + d)
    if not a.xem:
        print(f'\nTổng thời gian: {time.time() - tong:.0f} giây. Mở Power BI → Refresh để nạp dữ liệu mới, '
              'rồi chạy tools/doi_chieu_power_bi.py.')


if __name__ == '__main__':
    main()
