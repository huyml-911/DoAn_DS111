"""Chỉnh dashboard lần 2 (sau khi xem ảnh chụp 3 trang): sửa tại chỗ từng visual, giữ nguyên vị trí người dùng đã kéo.

Chạy khi Power BI ĐÃ ĐÓNG:  python tools/sua_dashboard_lan2.py [thu_muc_dashboard]
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import uuid
from datetime import datetime

GOC = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DB = sys.argv[1] if len(sys.argv) > 1 else os.path.join(GOC, 'dashboard')
TEN = 'DS111_Lazada_TaiNghe.pbix'
RP = os.path.join(DB, f'{TEN}.Report', 'definition', 'pages')
SM = os.path.join(DB, f'{TEN}.SemanticModel', 'definition', 'tables')
M = '_Measures '


def lit(v):
    return {'expr': {'Literal': {'Value': v}}}


def doc_tieu_de(v):
    try:
        return v['visual']['visualContainerObjects']['title'][0]['properties']['text']['expr']['Literal']['Value'].strip("'")
    except (KeyError, IndexError):
        return ''


def dat_tieu_de(v, chu):
    v['visual'].setdefault('visualContainerObjects', {})['title'] = [
        {'properties': {'show': lit('true'), 'text': lit("'" + chu.replace("'", "''") + "'")}}]


def projections(v):
    return [p for r in v['visual'].get('query', {}).get('queryState', {}).values() for p in r['projections']]


def bat_nhan(v):
    v['visual'].setdefault('objects', {})['labels'] = [{'properties': {'show': lit('true')}}]


# ------------------------------------------------------------------ mô hình
def sua_mo_hinh():
    p = os.path.join(SM, '_Measures .tmdl'); s = open(p, encoding='utf-8').read()
    # Lượt bán trung vị: số nguyên có dấu ngăn nghìn
    s = re.sub(r"(measure 'Lượt bán trung vị' = ```\n(?:.*\n)*?\t\t\t```\n)(\t\tlineageTag)",
               r"\1\t\tformatString: #,0\n\2", s, count=1) if "formatString: #,0\n\t\tlineageTag: f4e05df5" not in s else s
    s = s.replace("\t\tchangedProperty = IsHidden\n\n\t\tannotation PBI_FormatHint = {\"isGeneralNumber\":true}\n\n\tmeasure 'Giá trung vị'",
                  "\t\tchangedProperty = IsHidden\n\n\tmeasure 'Giá trung vị'")
    # Thẻ hiển thị đủ số (không bị Power BI tự rút gọn thành 1K, 223K): measure dạng chữ, dấu chấm ngăn nghìn
    them = ''
    for ten, cong_thuc in [('Số sản phẩm (thẻ)', 'SUBSTITUTE ( FORMAT ( [Số sản phẩm], "#,0" ), ",", "." )'),
                           ('Giá trung vị (thẻ)', 'SUBSTITUTE ( FORMAT ( [Giá trung vị], "#,0" ), ",", "." ) & " đ"')]:
        if f"measure '{ten}'" not in s:
            them += f"\tmeasure '{ten}' = {cong_thuc}\n\t\tlineageTag: {uuid.uuid4()}\n\n"
    if them:
        s = s.replace("\tpartition '_Measures ' = m", them + "\tpartition '_Measures ' = m", 1)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    # p-value dạng khoa học
    p = os.path.join(SM, 'Ref_ANOVA.tmdl'); s = open(p, encoding='utf-8').read()
    if 'formatString: 0.00E+00' not in s:
        s = s.replace('\tcolumn p_value\n\t\tdataType: double\n', '\tcolumn p_value\n\t\tdataType: double\n\t\tformatString: 0.00E+00\n', 1)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('  mô hình: định dạng Lượt bán trung vị, 2 measure cho thẻ, p_value dạng khoa học')


# ------------------------------------------------------------------ báo cáo
TEN_BO_LOC = {'Dim_Dot.ten_dot': 'Đợt thu thập', 'Dim_ThuongHieu.brand_group': 'Nhóm thương hiệu',
              'Dim_LoaiTaiNghe.product_group': 'Loại tai nghe', 'Dim_NoiGui.location_group': 'Nơi gửi hàng',
              'Dim_DanhGiaGia.danh_gia_gia': 'Đánh giá giá', 'Dim_NhomGia.nhom_gia': 'Khoảng giá'}
THE_MOI = {'_Measures .Số sản phẩm': 'Số sản phẩm (thẻ)', '_Measures .Giá trung vị': 'Giá trung vị (thẻ)'}


def sua_visual(v):
    loai = v['visual']['visualType']; td = doc_tieu_de(v); doi = []
    if loai == 'slicer':
        for p in projections(v):
            if p['queryRef'] in TEN_BO_LOC:
                p['displayName'] = TEN_BO_LOC[p['queryRef']]; doi.append('tên bộ lọc')
    if loai == 'cardVisual':
        for p in projections(v):
            if p['queryRef'] in THE_MOI:
                moi = THE_MOI[p['queryRef']]
                p['field']['Measure']['Property'] = moi; p['queryRef'] = f'{M}.{moi}'; p['nativeQueryRef'] = moi
                p['displayName'] = moi.replace(' (thẻ)', ''); doi.append('thẻ đủ số')
        v['visual'].pop('query', {}).get('sortDefinition') if False else None
        q = v['visual'].get('query', {})
        q.pop('sortDefinition', None)          # sort cũ trỏ tới measure cũ
        v.pop('filterConfig', None)
    if td.startswith('Thương hiệu lớn đắt hơn rõ'):
        dat_tieu_de(v, 'Thương hiệu lớn đắt hơn rõ; LazMall không có nghĩa là đắt hơn (cam = LazMall, xanh = shop thường)')
        for p in projections(v):
            if p['queryRef'] == 'Fact_SanPham.is_lazmall':
                p['displayName'] = 'LazMall'
        doi.append('tiêu đề')
    if td.startswith('Làm sạch 1550'):
        v['visual']['visualType'] = 'tableEx'
        f = lambda c: {'field': {'Column': {'Expression': {'SourceRef': {'Entity': 'Ref_PheuLamSach'}}, 'Property': c}},
                       'queryRef': f'Ref_PheuLamSach.{c}', 'nativeQueryRef': c}
        v['visual']['query'] = {'queryState': {'Values': {'projections': [f('buoc'), f('mo_ta'), f('so_dong')]}},
                                'sortDefinition': {'sort': [{'field': f('buoc')['field'], 'direction': 'Ascending'}]}}
        v['visual'].pop('objects', None); v.pop('filterConfig', None)
        dat_tieu_de(v, 'Nhật ký làm sạch 1550 → 1498 dòng: 44 bước, số dòng (hoặc ô) ảnh hưởng ở từng bước (bảng tĩnh)')
        doi.append('phễu → bảng')
    if td.startswith('Giảm giá sâu chưa chắc'):
        dat_tieu_de(v, 'Lượt bán trung vị theo mức giảm – nhóm 1–30% bằng 0 do một shop giảm đồng loạt 23% (bỏ shop đó, η² từ 0,137 còn 0,051)')
        bat_nhan(v); doi.append('tiêu đề + nhãn')
    if td.startswith('Ít đánh giá thì điểm 5,0'):
        bat_nhan(v); doi.append('nhãn')
    if td.startswith('Yếu tố đi cùng giá: % thay đổi'):
        dat_tieu_de(v, '% thay đổi giá theo mô hình M2c, khi các yếu tố khác giữ nguyên (phí ship tính theo 100 nghìn đồng, chặn ở 100 nghìn)')
        doi.append('tiêu đề')
    if td.startswith('Danh sách tin'):
        v['visual'].setdefault('objects', {})['columnWidth'] = [
            {'properties': {'value': lit(f'{w}D')}, 'selector': {'metadata': m}}
            for m, w in [('Fact_SanPham.name', 380), ('Fact_SanPham.seller_name', 150), ('Fact_SanPham.price', 90),
                         ('Fact_SanPham.gia_du_doan', 100), ('Fact_SanPham.ty_so_that_du_doan', 90), ('Fact_SanPham.url', 200)]]
        doi.append('độ rộng cột')
    return doi


def main():
    if len(sys.argv) == 1:
        if 'PBIDesktop.exe' in subprocess.run(['tasklist', '/FI', 'IMAGENAME eq PBIDesktop.exe'], capture_output=True, text=True).stdout:
            sys.exit('Power BI Desktop đang mở: lưu (Ctrl+S) nếu có chỉnh tay, đóng hẳn rồi chạy lại.')
        sao_luu = os.path.join(DB, '_sao_luu_' + datetime.now().strftime('%Y%m%d_%H%M%S'))
        for d in (f'{TEN}.Report', f'{TEN}.SemanticModel'):
            shutil.copytree(os.path.join(DB, d), os.path.join(sao_luu, d), ignore=shutil.ignore_patterns('cache.abf'))
        print('Đã sao lưu vào', os.path.relpath(sao_luu, GOC))
    sua_mo_hinh()
    tong = 0
    for f in glob.glob(os.path.join(RP, '*', 'visuals', '*', 'visual.json')):
        v = json.load(open(f, encoding='utf-8')); doi = sua_visual(v)
        if doi:
            json.dump(v, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=2); tong += 1
            print(f'  báo cáo: {doi_ten(v)} → {", ".join(sorted(set(doi)))}')
    print(f'Xong: sửa {tong} visual. Mở lại .pbip → Refresh.')


def doi_ten(v):
    return (doc_tieu_de(v) or v['visual']['visualType'])[:55]


if __name__ == '__main__':
    main()
