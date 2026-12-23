"""Tạo workbook Excel của đồ án (18 sheet) từ các bảng notebook đã ghi sẵn – không tính lại số.

Chạy ở thư mục gốc repo:  python tools/tao_workbook.py
Cần chạy trước: notebook 01, 03 (ghi bao_cao/bang/), 05, 06 (Model/), 07, 08, tools/bang_mo_ta_du_lieu.py, src/xuat_power_bi.py,
tools/doi_chieu_power_bi.py (dashboard/ket_qua_doi_chieu.csv).
Đầu ra: bao_cao/Workbook_DS111_Lazada.xlsx. Mọi ô là giá trị (không có công thức), mở ở máy nào cũng ra cùng số.
"""
import os
import sys
from datetime import date

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

GOC = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
RA = os.path.join(GOC, 'bao_cao', 'Workbook_DS111_Lazada.xlsx')
NEN_TIEU_DE = PatternFill('solid', fgColor='1F4E78')
CHU_TIEU_DE = Font(bold=True, color='FFFFFF')

# (tên sheet, tiêu đề, [(file nguồn, chú thích khối)], người rà, nhóm bước)
SHEET = [
    ('01_Tu_dien_raw', 'Từ điển 80 cột dữ liệu thô: mô tả, nguồn, kiểu, % thiếu theo đợt, có dùng để phân tích không',
     [('data/raw/data_dictionary_lazada.csv', None)], 'Huy Lê', 'Hiểu dữ liệu'),
    ('02_Chat_luong', 'Chất lượng dữ liệu theo 6 tiêu chí, trước và sau làm sạch (notebook 01 A.3, B.14)',
     [('bao_cao/bang/nb01_diem_chat_luong.csv', 'Điểm chất lượng theo tiêu chí (%)'),
      ('bao_cao/bang/nb01_tong_quan_truoc_sau.csv', 'Tổng quan trước / sau làm sạch')], 'Huy Lê', 'Hiểu dữ liệu'),
    ('03_Nhat_ky_lam_sach', 'Nhật ký làm sạch: từng bước, cột, số dòng ảnh hưởng, lý do (notebook 01 B.15)',
     [('bao_cao/bang/nb01_nhat_ky_lam_sach.csv', None)], 'Huy Lê', 'Làm sạch'),
    ('04_Tu_dien_sach', 'Từ điển 66 cột của tập sạch, % khuyết và lý do giữ ô trống (notebook 01 B.13)',
     [('bao_cao/bang/nb01_tu_dien_tap_sach.csv', None)], 'Huy Lê', 'Làm sạch'),
    ('05_Mo_ta_16_cot', 'Mô tả 16 cột cốt lõi (bảng dùng trong báo cáo mục 2)',
     [('bao_cao/so_lieu/bang_mo_ta_du_lieu.csv', None)], 'Huy Lê', 'Làm sạch'),
    ('06_Tuong_quan', 'Các cặp biến quan trọng: Pearson, Spearman, Kendall kèm p-value (notebook 03 A.3)',
     [('bao_cao/bang/nb03_tuong_quan_3_he_so.csv', None)], 'Trí Phan', 'Kiểm định'),
    ('07_ANOVA', '10 phép ANOVA một yếu tố (F, p, η², Levene, Kruskal–Wallis) và kiểm tra độ vững (notebook 03 B, D)',
     [('bao_cao/bang/nb03_anova_1_yeu_to.csv', 'ANOVA một yếu tố (tự tách nhóm, stats.f_oneway)'),
      ('bao_cao/bang/nb03_do_vung.csv', 'Độ vững: chạy lại kết quả chính trên các tập con')], 'Trí Phan', 'Kiểm định'),
    ('08_Dac_trung_ABT', '28 đặc trưng của bảng ABT: vai trò, kiểu, % thiếu, cách xử lý trong Pipeline (notebook 04)',
     [('data/data_model/tu_dien_dac_trung.csv', None)], 'Trí Phan', 'Mô hình'),
    ('09_Thi_nghiem', 'Nhật ký thí nghiệm mô hình: mỗi lần huấn luyện / đánh giá ghi một dòng (notebook 05)',
     [('models/bang_thi_nghiem.csv', None)], 'Trí Phan', 'Mô hình'),
    ('10_He_so_OLS', 'Hệ số mô hình OLS M2c (huấn luyện lại trên toàn bộ tập sạch), sai số chuẩn HC3, % thay đổi giá',
     [('dashboard/du_lieu/Ref_HeSo_OLS.csv', None)], 'Trí Phan', 'Mô hình'),
    ('11_So_sanh_mo_hinh', 'Hồi quy tuyến tính / cây quyết định / Gradient Boosting: CV trên train và test (notebook 06)',
     [('dashboard/du_lieu/Ref_SoSanhMoHinh.csv', None)], 'Trí Phan', 'Mô hình'),
]
# Sheet 13–17: kết quả bổ sung (notebook 07, 08) và đối chiếu dashboard, thêm sau sheet 12
SHEET_BO_SUNG = [
    ('13_Bonferroni', 'Hiệu chỉnh Bonferroni và Holm cho 10 ANOVA một yếu tố: không kết luận nào đổi (notebook 07)',
     [('bao_cao/bang/nb07_anova_bonferroni_holm.csv', None)], 'Trí Đào', 'Kiểm định'),
    ('14_KTC_tuong_quan', 'Khoảng tin cậy 95% của 13 cặp tương quan: Fisher z và bootstrap 2000 lần (notebook 07)',
     [('bao_cao/bang/nb07_khoang_tin_cay_tuong_quan.csv', None)], 'Trí Đào', 'Kiểm định'),
    ('15_Sai_so_theo_nhom', 'Sai số trung vị % của OLS M2c trên tập test theo nhóm giá và nhóm thương hiệu (notebook 07)',
     [('bao_cao/bang/nb07_sai_so_theo_nhom.csv', None)], 'Trí Đào', 'Mô hình'),
    ('16_Du_doan_tin_moi', 'Dự đoán giá cho 10 tin đăng mới lấy ngày 19/12/2026, ngoài bộ dữ liệu (notebook 08)',
     [('data/tin_moi/ket_qua_tin_moi.csv', None)], 'Huy Lê', 'Mô hình'),
    ('17_Doi_chieu_PowerBI', 'Đối chiếu 9 chỉ số × 8 bộ lọc giữa measure DAX của Power BI và Python (72/72 khớp)',
     [('dashboard/ket_qua_doi_chieu.csv', None)], 'Trí Đào', 'Dashboard'),
]
# Sheet 12: cặp (cột thô, cột sạch) để người đọc thấy làm sạch đã đổi gì
CAP_DOI_CHIEU = [('price', 'price'), ('discount_raw', 'discount_pct'), ('sold_raw', 'sold_num'), ('rating_score', 'rating_score'),
                 ('brand', 'brand_group'), ('location', 'location_group'), ('product_type', 'product_group'),
                 ('bluetooth_version', 'bluetooth_version_num'), ('battery_hours', 'battery_hours_clean'),
                 ('warranty', 'warranty_months')]
SO_MAU = 100


def doc(p):
    duong = os.path.join(GOC, p)
    if not os.path.exists(duong):
        sys.exit(f'Thiếu {p}: xem phần "Cần chạy trước" ở đầu script')
    bang = pd.read_csv(duong, encoding='utf-8-sig', low_memory=False)
    # cột chỉ mục (pandas ghi ra không tên) → đặt tên có nghĩa
    ten_chi_muc = {'nb01_diem_chat_luong': 'Tiêu chí', 'nb01_tong_quan_truoc_sau': 'Chỉ tiêu', 'nb03_do_vung': 'Tập con'}
    return bang.rename(columns={'Unnamed: 0': ten_chi_muc.get(os.path.basename(p)[:-4], 'Mục')})


def ghi_bang(ws, bang, dong_bat_dau):
    """Ghi DataFrame từ dòng dong_bat_dau, tô tiêu đề. Trả về dòng kế tiếp còn trống."""
    for j, c in enumerate(bang.columns, 1):
        o = ws.cell(row=dong_bat_dau, column=j, value=str(c))
        o.fill, o.font, o.alignment = NEN_TIEU_DE, CHU_TIEU_DE, Alignment(wrap_text=True, vertical='top')
    for i, dong in enumerate(bang.itertuples(index=False), dong_bat_dau + 1):
        for j, v in enumerate(dong, 1):
            if isinstance(v, float) and pd.isna(v):
                v = None
            o = ws.cell(row=i, column=j, value=v)
            if isinstance(v, float):
                o.number_format = '0.00E+00' if (v != 0 and abs(v) < 1e-3) else '#,##0.####'
    return dong_bat_dau + len(bang) + 2


def can_cot(ws):
    for cot in ws.columns:
        dai = max((len(str(o.value)) for o in cot if o.value is not None), default=8)
        ws.column_dimensions[get_column_letter(cot[0].column)].width = min(max(10, dai + 2), 60)


def mau_doi_chieu():
    raw = doc('data/raw/lazada_tai_nghe_1500.csv')
    sach = doc('data/clean/lazada_tai_nghe_clean.csv')
    raw['item_id'], sach['item_id'] = raw.item_id.astype(str), sach.item_id.astype(str)
    raw = raw.drop_duplicates('item_id')
    mau = sach.sample(SO_MAU, random_state=42)[['item_id'] + [s for _, s in CAP_DOI_CHIEU]]
    goc = raw[['item_id'] + [r for r, _ in CAP_DOI_CHIEU]]
    gop = mau.merge(goc, on='item_id', how='left', suffixes=(' (sạch)', ' (thô)'), validate='one_to_one')
    cot = ['item_id']
    for r, s in CAP_DOI_CHIEU:
        cot += [f'{r} (thô)' if r == s else r, f'{s} (sạch)' if r == s else s]
    return gop[cot]


def tao_sheet(wb, ten, tieu_de, khoi, kiem):
    ws = wb.create_sheet(ten)
    ws['A1'] = tieu_de
    ws['A1'].font = Font(bold=True, size=13)
    dong = 3
    for p, chu_thich in khoi:
        bang = doc(p)
        if chu_thich:
            ws.cell(row=dong, column=1, value=chu_thich).font = Font(bold=True, italic=True)
            dong += 1
        dau = dong
        dong = ghi_bang(ws, bang, dong)
        kiem.append((ten, p, len(bang), dong - dau - 2))
    ws.freeze_panes = 'A4' if len(khoi) == 1 else None
    if len(khoi) == 1:
        ws.auto_filter.ref = f'A3:{get_column_letter(ws.max_column)}{ws.max_row}'
    can_cot(ws)


def main():
    wb = Workbook()
    muc_luc = wb.active
    muc_luc.title = '00_Muc_luc'
    kiem = []
    for ten, tieu_de, khoi, nguoi, nhom in SHEET:
        tao_sheet(wb, ten, tieu_de, khoi, kiem)
    # Sheet 12
    ws = wb.create_sheet('12_Mau_doi_chieu')
    ws['A1'] = f'{SO_MAU} sản phẩm chọn ngẫu nhiên (seed 42): giá trị thô bên cạnh giá trị sau làm sạch, ghép theo item_id'
    ws['A1'].font = Font(bold=True, size=13)
    bang = mau_doi_chieu()
    ghi_bang(ws, bang, 3); ws.freeze_panes = 'B4'; can_cot(ws)
    kiem.append(('12_Mau_doi_chieu', 'data/raw + data/clean', SO_MAU, len(bang)))
    SHEET.append(('12_Mau_doi_chieu', ws['A1'].value, [('data/raw/lazada_tai_nghe_1500.csv + data/clean/lazada_tai_nghe_clean.csv', None)], 'Huy Lê', 'Làm sạch'))
    # Sheet 13–17
    for ten, tieu_de, khoi, nguoi, nhom in SHEET_BO_SUNG:
        tao_sheet(wb, ten, tieu_de, khoi, kiem)
    SHEET.extend(SHEET_BO_SUNG)

    # Sheet 00: mục lục
    m = muc_luc
    m['A1'] = 'Workbook đồ án DS111 – Tai nghe Bluetooth trên Lazada (dữ liệu tự thu thập)'
    m['A1'].font = Font(bold=True, size=14)
    _raw = doc('data/raw/lazada_tai_nghe_1500.csv'); _sach = doc('data/clean/lazada_tai_nghe_clean.csv')
    thong_tin = [
        ('Nhóm', 'Trí Đào, Trí Phan, Huy Lê'),
        ('Dữ liệu', f'Tự cào từ lazada.vn, 2 đợt (13/11 và 19/11/2026): thô {len(_raw)} dòng × {_raw.shape[1]} cột → tập sạch {len(_sach)} dòng × {_sach.shape[1]} cột'),
        ('Mã nguồn', 'https://github.com/huyml-911/DoAn_DS111 (notebook 01–08, src/, tools/)'),
        ('Bộ dữ liệu', 'https://drive.google.com/drive/folders/1Qt5JwFgUKDeSqMfsnfHv5PjvHtQj4HHK?usp=sharing (thô, đã làm sạch, từ điển dữ liệu)'),
        ('Cách tạo', f'python tools/tao_workbook.py – ngày tạo {date.today():%d/%m/%Y}. Mọi số do Python ghi từ bảng notebook đã tính, không có công thức Excel'),
        ('Cách đọc', 'Mỗi sheet một bước của quy trình: hiểu dữ liệu → làm sạch → kiểm định → mô hình → dashboard. Cột "Nguồn" cho biết số lấy từ đâu để kiểm lại'),
    ]
    for i, (k, v) in enumerate(thong_tin, 3):
        m.cell(row=i, column=1, value=k).font = Font(bold=True)
        m.cell(row=i, column=2, value=v)
    dau = 3 + len(thong_tin) + 1
    muc = pd.DataFrame([{'Sheet': t, 'Bước': n, 'Nội dung': d, 'Nguồn': '; '.join(p for p, _ in k), 'Người rà': ng}
                        for t, d, k, ng, n in SHEET])
    ghi_bang(m, muc, dau)
    m.column_dimensions['A'].width, m.column_dimensions['B'].width = 22, 16
    m.column_dimensions['C'].width, m.column_dimensions['D'].width, m.column_dimensions['E'].width = 80, 55, 12
    for hang in m.iter_rows(min_row=dau + 1):
        for o in hang:
            o.alignment = Alignment(wrap_text=True, vertical='top')

    os.makedirs(os.path.dirname(RA), exist_ok=True)
    wb.save(RA)
    loi = [k for k in kiem if k[2] != k[3]]
    print(f'Đã ghi {os.path.relpath(RA, GOC)}: {len(wb.sheetnames)} sheet')
    for ten, p, n_nguon, n_ghi in kiem:
        print(f'  {"OK" if n_nguon == n_ghi else "!!"} {ten:20s} {n_ghi:5d} dòng  ← {p}')
    if loi:
        print('Số dòng không khớp nguồn:', loi); return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
