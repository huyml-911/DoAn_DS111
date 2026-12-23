"""Dựng 3 trang dashboard và sửa mô hình trong project Power BI (.pbip, định dạng PBIR + TMDL).

Chạy khi Power BI Desktop ĐÃ ĐÓNG:   python tools/dung_dashboard_pbip.py
- Sao lưu Report/ và SemanticModel/ vào dashboard/_sao_luu_<giờ>/ trước khi sửa.
- Mô hình: đọc CSV đúng chuẩn (QuoteStyle.Csv, locale en-US), bỏ quan hệ tự đoán sai, cột url = Web URL,
  dat_5_sao kiểu số thực, thêm cột tính log_gia_du_doan cho biểu đồ phân tán.
- Báo cáo: thay toàn bộ trang bằng 3 trang theo dashboard/THIET_KE_DASHBOARD.md mục 4.
Sau khi chạy: mở .pbip → Home → Refresh (để nạp lại dữ liệu theo cách đọc CSV mới).
"""
import json
import os
import re
import shutil
import sys
import uuid
from datetime import datetime

GOC = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DB = os.path.join(GOC, 'dashboard')
TEN = 'DS111_Lazada_TaiNghe.pbix'
RP = os.path.join(DB, f'{TEN}.Report', 'definition')
SM = os.path.join(DB, f'{TEN}.SemanticModel', 'definition')
SCH_V = 'https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.14.0/schema.json'
SCH_P = 'https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.1.0/schema.json'
SCH_PS = 'https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.1.0/schema.json'
M = '_Measures '   # tên bảng measure trong mô hình (có dấu cách cuối, giữ nguyên)


# ---------------------------------------------------------------- mô hình (TMDL)
def sua_mo_hinh():
    bang = os.path.join(SM, 'tables')
    for f in os.listdir(bang):
        p = os.path.join(bang, f); s = open(p, encoding='utf-8').read(); s0 = s
        s = s.replace('QuoteStyle=QuoteStyle.None', 'QuoteStyle=QuoteStyle.Csv')
        # ép kiểu theo locale en-US (dấu chấm thập phân), không phụ thuộc cài đặt máy
        s = re.sub(r'(Table\.TransformColumnTypes\(.*\}\})\)\s*$', r'\1, "en-US")', s, flags=re.M)
        if f == 'Fact_SanPham.tmdl':
            s = s.replace('{"dat_5_sao", Int64.Type}', '{"dat_5_sao", type number}')
            s = re.sub(r'(\tcolumn dat_5_sao\n\t\tdataType: )int64\n\t\tformatString: 0\n', r'\1double\n', s)
            if 'dataCategory: WebUrl' not in s:
                s = s.replace('\tcolumn url\n\t\tdataType: string\n', '\tcolumn url\n\t\tdataType: string\n\t\tdataCategory: WebUrl\n')
            if 'column log_gia_du_doan' not in s:
                cot = ('\tcolumn log_gia_du_doan = LOG10 ( Fact_SanPham[gia_du_doan] )\n\t\tdataType: double\n'
                       f'\t\tlineageTag: {uuid.uuid4()}\n\t\tsummarizeBy: sum\n\n\t\tannotation SummarizationSetBy = Automatic\n\n')
                s = s.replace('\tpartition Fact_SanPham = m', cot + '\tpartition Fact_SanPham = m', 1)
        if s != s0:
            open(p, 'w', encoding='utf-8', newline='\n').write(s); print('  mô hình:', f)
    # bỏ quan hệ tự đoán sai giữa hai cột thu_tu
    p = os.path.join(SM, 'relationships.tmdl'); s = open(p, encoding='utf-8').read()
    khoi = re.split(r'\n(?=relationship )', s)
    giu = [k for k in khoi if 'Dim_NhomGia.thu_tu' not in k]
    if len(giu) != len(khoi):
        open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(k.rstrip('\n') + '\n' for k in giu)); print('  mô hình: bỏ quan hệ Dim_NhomGia.thu_tu ↔ Dim_MucGiam.thu_tu')


# ---------------------------------------------------------------- báo cáo (PBIR)
def lit(v):
    return {'expr': {'Literal': {'Value': v}}}


def cot(bang, ten):
    return {'Column': {'Expression': {'SourceRef': {'Entity': bang}}, 'Property': ten}}


def do(bang, ten):
    return {'Measure': {'Expression': {'SourceRef': {'Entity': bang}}, 'Property': ten}}


def tong(bang, ten):
    return {'Aggregation': {'Expression': cot(bang, ten), 'Function': 0}}


def chieu(f):
    """projection cho một trường: f = ('c'|'m'|'s', bảng, tên)."""
    loai, b, t = f
    if loai == 'c':
        return {'field': cot(b, t), 'queryRef': f'{b}.{t}', 'nativeQueryRef': t}
    if loai == 'm':
        return {'field': do(b, t), 'queryRef': f'{b}.{t}', 'nativeQueryRef': t}
    return {'field': tong(b, t), 'queryRef': f'Sum({b}.{t})', 'nativeQueryRef': f'Tổng {t}'}


def id_moi():
    return uuid.uuid4().hex[:20]


def visual(loai, vi_tri, vai_tro=None, tieu_de=None, sap_xep=None, objects=None, z=0):
    x, y, w, h = vi_tri
    v = {'visualType': loai}
    if vai_tro:
        v['query'] = {'queryState': {r: {'projections': [chieu(f) for f in ds]} for r, ds in vai_tro.items()}}
        if sap_xep:
            f, huong = sap_xep
            v['query']['sortDefinition'] = {'sort': [{'field': chieu(f)['field'], 'direction': huong}]}
    if objects:
        v['objects'] = objects
    if tieu_de:
        v['visualContainerObjects'] = {'title': [{'properties': {'show': lit('true'), 'text': lit("'" + tieu_de.replace("'", "''") + "'")}}]}
    v['drillFilterOtherVisuals'] = True
    ten = id_moi()
    return ten, {'$schema': SCH_V, 'name': ten, 'position': {'x': x, 'y': y, 'z': z, 'height': h, 'width': w, 'tabOrder': z}, 'visual': v}


def chu(vi_tri, dong, co=14, dam=False, z=0):
    doan = [{'textRuns': [{'value': d, 'textStyle': {'fontSize': f'{co}pt', **({'fontWeight': 'bold'} if dam else {})}}]} for d in dong]
    return visual('textbox', vi_tri, objects={'general': [{'properties': {'paragraphs': doan}}]}, z=z)


def bo_loc(ds, x=20, y=90, w=260, h=200):
    out = []
    for i, f in enumerate(ds):
        out.append(visual('slicer', (x, y + i * (h + 10), w, h), {'Values': [f]}, z=100 + i))
    return out


def the(ds, x=300, y=90, w=310, h=140, cach=12):
    return [visual('cardVisual', (x + i * (w + cach), y, w, h), {'Data': [('m', M, t)]}, z=50 + i) for i, t in enumerate(ds)]


BO_LOC_CHUNG = [('c', 'Dim_Dot', 'ten_dot'), ('c', 'Dim_ThuongHieu', 'brand_group'),
                ('c', 'Dim_LoaiTaiNghe', 'product_group'), ('c', 'Dim_NoiGui', 'location_group')]


def trang_1():
    vs = [chu((20, 10, 1880, 60), ['Thị trường tai nghe Bluetooth trên Lazada – 1498 sản phẩm, 2 đợt (13/11 và 19/11/2026)'], 20, True)]
    vs += bo_loc(BO_LOC_CHUNG)
    vs += the(['Số sản phẩm', 'Số shop', 'Giá trung vị', 'Lượt bán trung vị', '% LazMall'])
    vs.append(visual('clusteredColumnChart', (300, 250, 780, 400),
                     {'Category': [('c', 'Dim_NhomGia', 'nhom_gia')], 'Y': [('m', M, 'Số sản phẩm')]},
                     'Giá phân bố thế nào? (4 nhóm theo tứ phân vị giá)', (('c', 'Dim_NhomGia', 'nhom_gia'), 'Ascending'), z=1))
    vs.append(visual('clusteredColumnChart', (1100, 250, 800, 400),
                     {'Category': [('c', 'Dim_ThuongHieu', 'brand_group')], 'Series': [('c', 'Fact_SanPham', 'is_lazmall')],
                      'Y': [('m', M, 'Giá trung vị')]},
                     'Thương hiệu lớn đắt hơn rõ; LazMall (1) không có nghĩa là đắt hơn', (('c', 'Dim_ThuongHieu', 'brand_group'), 'Ascending'), z=2))
    vs.append(visual('tableEx', (300, 670, 780, 390),
                     {'Values': [('c', 'Fact_SanPham', 'seller_name'), ('m', M, 'Tổng lượt bán'), ('m', M, '% lượt bán của nhóm')]},
                     'Doanh số tập trung vào vài shop (% lượt bán trong bộ lọc)', (('m', M, 'Tổng lượt bán'), 'Descending'), z=3))
    vs.append(visual('clusteredBarChart', (1100, 670, 800, 390),
                     {'Category': [('c', 'Ref_PheuLamSach', 'buoc')], 'Y': [('s', 'Ref_PheuLamSach', 'so_dong')]},
                     'Làm sạch 1550 → 1498 dòng: số dòng ảnh hưởng ở từng bước (bảng tĩnh, không đổi theo bộ lọc)', z=4))
    return 'Thị trường', vs


def trang_2():
    vs = [chu((20, 10, 1880, 60), ['Yếu tố đi cùng giá và lượt bán (liên hệ, không phải nhân quả)'], 20, True)]
    vs += bo_loc(BO_LOC_CHUNG)
    vs.append(visual('clusteredColumnChart', (300, 90, 780, 460),
                     {'Category': [('c', 'Dim_NhomDanhGia', 'nhom_danh_gia')], 'Y': [('m', M, '% đạt 5 sao')]},
                     'Ít đánh giá thì điểm 5,0 sao ít đáng tin (% sản phẩm đạt đúng 5,0 sao)', (('c', 'Dim_NhomDanhGia', 'nhom_danh_gia'), 'Ascending'), z=1))
    vs.append(visual('clusteredColumnChart', (1100, 90, 800, 460),
                     {'Category': [('c', 'Dim_MucGiam', 'muc_giam')], 'Y': [('m', M, 'Lượt bán trung vị')]},
                     'Giảm giá sâu chưa chắc bán chạy hơn (lượt bán trung vị theo mức giảm)', (('c', 'Dim_MucGiam', 'muc_giam'), 'Ascending'), z=2))
    vs.append(visual('clusteredBarChart', (300, 570, 780, 490),
                     {'Category': [('c', 'TuKhoa', 'tu_khoa')], 'Y': [('m', 'TuKhoa', 'Giá TV – có từ khóa'), ('m', 'TuKhoa', 'Giá TV – không có từ khóa')]},
                     'Tính năng ghi trong tên đi cùng mức giá nào? (giá trung vị, đồng)', (('c', 'TuKhoa', 'tu_khoa'), 'Ascending'), z=3))
    vs.append(visual('tableEx', (1100, 570, 800, 490),
                     {'Values': [('c', 'Ref_ANOVA', 'Giả thuyết'), ('c', 'Ref_ANOVA', 'eta2'), ('c', 'Ref_ANOVA', 'p_value'), ('c', 'Ref_ANOVA', 'ket_luan')]},
                     'Kết quả ANOVA một yếu tố (notebook 03; tính trên toàn bộ, không đổi theo bộ lọc)', z=4))
    return 'Yếu tố đi cùng giá', vs


def trang_3():
    vs = [chu((20, 10, 1880, 60), ['Giá này có hợp lý không? – so giá thật với giá mô hình OLS dự đoán (ngoài mẫu)'], 20, True)]
    vs += bo_loc([('c', 'Dim_DanhGiaGia', 'danh_gia_gia'), ('c', 'Dim_ThuongHieu', 'brand_group'),
                  ('c', 'Dim_LoaiTaiNghe', 'product_group'), ('c', 'Dim_NhomGia', 'nhom_gia')])
    vs += the(['Số tin đắt hơn hẳn', 'Số tin rẻ hơn hẳn', 'Tỉ số giá thật / dự đoán (trung vị)'], w=520)
    vs.append(visual('scatterChart', (300, 250, 780, 420),
                     {'Category': [('c', 'Fact_SanPham', 'item_id')], 'Series': [('c', 'Dim_DanhGiaGia', 'danh_gia_gia')],
                      'X': [('s', 'Fact_SanPham', 'log_gia_du_doan')], 'Y': [('s', 'Fact_SanPham', 'log_price')]},
                     'Giá thật (log10) so với giá dự đoán (log10): điểm xa đường chéo là tin đáng xem lại', z=1))
    vs.append(visual('clusteredBarChart', (1100, 250, 800, 420),
                     {'Category': [('c', 'Ref_HeSo_OLS', 'bien_ngan')], 'Y': [('s', 'Ref_HeSo_OLS', 'pct_thay_doi_gia')]},
                     'Yếu tố đi cùng giá: % thay đổi giá theo mô hình M2c (khi các yếu tố khác giữ nguyên)',
                     (('s', 'Ref_HeSo_OLS', 'pct_thay_doi_gia'), 'Descending'), z=2))
    vs.append(visual('tableEx', (300, 690, 1100, 370),
                     {'Values': [('c', 'Fact_SanPham', 'name'), ('c', 'Fact_SanPham', 'seller_name'), ('c', 'Fact_SanPham', 'price'),
                                 ('c', 'Fact_SanPham', 'gia_du_doan'), ('c', 'Fact_SanPham', 'ty_so_that_du_doan'), ('c', 'Fact_SanPham', 'url')]},
                     'Danh sách tin (chọn "đắt hơn hẳn" / "rẻ hơn hẳn" ở bộ lọc bên trái)', (('c', 'Fact_SanPham', 'ty_so_that_du_doan'), 'Descending'), z=3))
    vs.append(visual('tableEx', (1420, 690, 480, 220),
                     {'Values': [('c', 'Ref_SoSanhMoHinh', 'mo_hinh'), ('c', 'Ref_SoSanhMoHinh', 'cv_theo_shop'),
                                 ('c', 'Ref_SoSanhMoHinh', 'test_tap_r2'), ('c', 'Ref_SoSanhMoHinh', 'test_tap_shop_r2')]},
                     'Vì sao giữ hồi quy tuyến tính? (R², notebook 06)', z=4))
    vs.append(chu((1420, 920, 480, 140), [
        'Giá dự đoán ngoài mẫu: mỗi tin được chấm bởi mô hình không học tin đó (notebook 05 mục 8).',
        '"Đắt/rẻ hơn hẳn" = giá thật ≥ 2 lần hoặc ≤ 0,5 lần giá dự đoán: gợi ý để xem kỹ, không phải kết luận bán sai giá.'], 10, z=5))
    return 'Giá có hợp lý không', vs


def dung_bao_cao():
    tp = os.path.join(RP, 'pages')
    for d in os.listdir(tp):
        if os.path.isdir(os.path.join(tp, d)):
            shutil.rmtree(os.path.join(tp, d))
    thu_tu = []
    for ham in (trang_1, trang_2, trang_3):
        ten_trang, vs = ham()
        pid = id_moi(); thu_tu.append(pid)
        os.makedirs(os.path.join(tp, pid, 'visuals'))
        json.dump({'$schema': SCH_P, 'name': pid, 'displayName': ten_trang, 'displayOption': 'FitToPage', 'height': 1080, 'width': 1920},
                  open(os.path.join(tp, pid, 'page.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        for vid, v in vs:
            os.makedirs(os.path.join(tp, pid, 'visuals', vid))
            json.dump(v, open(os.path.join(tp, pid, 'visuals', vid, 'visual.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print(f'  báo cáo: trang "{ten_trang}" – {len(vs)} visual')
    json.dump({'$schema': SCH_PS, 'pageOrder': thu_tu, 'activePageName': thu_tu[0]},
              open(os.path.join(tp, 'pages.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)


def main():
    import subprocess
    chay = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq PBIDesktop.exe'], capture_output=True, text=True).stdout
    if 'PBIDesktop.exe' in chay:
        sys.exit('Power BI Desktop đang mở: đóng hẳn rồi chạy lại (nếu không, Power BI sẽ ghi đè phần sửa).')
    sao_luu = os.path.join(DB, '_sao_luu_' + datetime.now().strftime('%Y%m%d_%H%M%S'))
    for d in (f'{TEN}.Report', f'{TEN}.SemanticModel'):
        shutil.copytree(os.path.join(DB, d), os.path.join(sao_luu, d), ignore=shutil.ignore_patterns('cache.abf'))
    print('Đã sao lưu vào', os.path.relpath(sao_luu, GOC))
    sua_mo_hinh()
    dung_bao_cao()
    print('Xong. Mở dashboard/DS111_Lazada_TaiNghe.pbix.pbip → Home → Refresh.')


if __name__ == '__main__':
    main()
