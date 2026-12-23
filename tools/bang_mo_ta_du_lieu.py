"""Tạo bảng mô tả bộ dữ liệu cho mục 2 của báo cáo (template: STT, tên cột, kiểu, phạm vi, giải thích).

Chạy ở thư mục gốc repo:  python tools/bang_mo_ta_du_lieu.py
Đầu ra: bao_cao/so_lieu/bang_mo_ta_du_lieu.csv và bao_cao/so_lieu/bang_mo_ta_du_lieu.md (mọi số tính từ dữ liệu, không gõ tay).
"""
import os
import pandas as pd

GOC = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
raw = pd.read_csv(os.path.join(GOC, 'data/raw/lazada_tai_nghe_1500.csv'), encoding='utf-8-sig', low_memory=False)
sach = pd.read_csv(os.path.join(GOC, 'data/clean/lazada_tai_nghe_clean.csv'), encoding='utf-8-sig')

# (cột, kiểu hiển thị, giải thích, đơn vị) – 16 cột cốt lõi dùng trong phân tích
COT = [
    ('price', 'Số nguyên', 'Giá bán đang hiển thị (biến mục tiêu của mô hình, dùng log10)', 'đồng'),
    ('discount_pct', 'Số thực', '% giảm so với giá gốc hiển thị', '%'),
    ('sold_num', 'Số nguyên', 'Lượt bán hiển thị trên trang (0 là bán 0 thật)', 'lượt'),
    ('rating_score', 'Số thực', 'Điểm sao trung bình (trống khi chưa có đánh giá)', 'sao'),
    ('review_count', 'Số nguyên', 'Số lượt đánh giá', 'lượt'),
    ('brand_group', 'Phân loại', 'Nhóm thương hiệu theo thông tin shop khai', None),
    ('product_group', 'Phân loại', 'Loại tai nghe', None),
    ('location_group', 'Phân loại', 'Nơi gửi hàng', None),
    ('is_lazmall', '0/1', 'Shop thuộc LazMall', None),
    ('positive_seller_rating', 'Số thực', '% đánh giá tích cực của shop', '%'),
    ('ship_on_time_rate', 'Số thực', '% đơn giao đúng hạn của shop', '%'),
    ('shop_age_years', 'Số thực', 'Số năm shop hoạt động', 'năm'),
    ('shipping_fee', 'Số nguyên', 'Phí giao hàng tiêu chuẩn', 'đồng'),
    ('bluetooth_version_num', 'Số thực', 'Phiên bản Bluetooth khai trên trang', None),
    ('battery_hours_clean', 'Số thực', 'Thời lượng pin khai (đã bỏ giá trị phi lý)', 'giờ'),
    ('warranty_months', 'Số thực', 'Số tháng bảo hành (0 = không bảo hành)', 'tháng'),
]


def so(x):
    """Định dạng số kiểu Việt Nam: dấu chấm ngăn nghìn, dấu phẩy thập phân."""
    if float(x).is_integer():
        return f'{int(x):,}'.replace(',', '.')
    return f'{x:,.1f}'.replace(',', '_').replace('.', ',').replace('_', '.')


dong = []
for i, (c, kieu, giai_thich, dv) in enumerate(COT, 1):
    s = sach[c]
    if kieu == 'Phân loại':
        vc = s.value_counts()
        pham_vi = f'{len(vc)} nhóm: ' + '; '.join(f'{k} ({v})' for k, v in vc.items())
    elif kieu == '0/1':
        pham_vi = f'0 ({(s == 0).sum()}), 1 ({(s == 1).sum()})'
    else:
        pham_vi = f'{so(s.min())} – {so(s.max())}; trung vị {so(s.median())}' + (f' {dv}' if dv else '')
    dong.append({'STT': i, 'Tên cột': c, 'Kiểu dữ liệu': kieu, 'Phạm vi': pham_vi,
                 '% khuyết': round(s.isna().mean() * 100, 1), 'Giải thích': giai_thich})
bang = pd.DataFrame(dong)

so_cot_so = sach.select_dtypes('number').shape[1]
tom_tat = {
    'raw_dong': len(raw), 'raw_cot': raw.shape[1],
    'sach_dong': len(sach), 'sach_cot': sach.shape[1],
    'sach_cot_so': so_cot_so, 'sach_cot_chu': sach.shape[1] - so_cot_so,
    'sach_cot_co_khuyet': int((sach.isna().sum() > 0).sum()),
    'dot_1': int((sach.dot_thu_thap == 1).sum()), 'dot_2': int((sach.dot_thu_thap == 2).sum()),
    'so_shop': sach.seller_name.nunique(),
}

os.makedirs(os.path.join(GOC, 'bao_cao', 'so_lieu'), exist_ok=True)
bang.to_csv(os.path.join(GOC, 'bao_cao/so_lieu/bang_mo_ta_du_lieu.csv'), index=False, encoding='utf-8-sig')
with open(os.path.join(GOC, 'bao_cao/so_lieu/bang_mo_ta_du_lieu.md'), 'w', encoding='utf-8') as f:
    f.write('# Bảng mô tả bộ dữ liệu (tạo bởi `tools/bang_mo_ta_du_lieu.py`)\n\n')
    f.write('## Tóm tắt\n\n' + '\n'.join(f'- `{k}`: {v}' for k, v in tom_tat.items()) + '\n\n')
    f.write('## 16 cột cốt lõi (tập sạch)\n\n')
    f.write('| ' + ' | '.join(bang.columns) + ' |\n|' + '---|' * len(bang.columns) + '\n')
    for _, r in bang.iterrows():
        f.write('| ' + ' | '.join(str(v).replace(',', ',') if not isinstance(v, float) else so(v) for v in r) + ' |\n')
print(tom_tat)
print(bang.to_string(index=False))
