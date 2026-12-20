"""Dữ liệu cho dashboard Power BI (star schema) và đối chiếu số giữa Power BI với Python.

Chạy ở thư mục CODE/:
    python src/power_bi.py                 xuất dữ liệu (sau notebook 01, 03, 05, 06)
        → dashboard/du_lieu/Fact_SanPham.csv, Dim_*.csv, Ref_*.csv    nạp vào Power BI
        → dashboard/doi_chieu_so_lieu.csv                             giá trị đúng tính bằng Python
    python src/power_bi.py --doi-chieu     chạy khi Power BI Desktop ĐANG MỞ dashboard: hỏi thẳng engine của Power BI
        → dashboard/ket_qua_doi_chieu.csv                             so từng measure DAX với Python
Mọi cách chia nhóm (khoảng giá, nhóm số đánh giá, mức giảm) giống hệt notebook 02, để số trên dashboard khớp báo cáo.
"""
import glob
import json
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
import pandas as pd

GOC = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
RA = os.path.join(GOC, 'dashboard', 'du_lieu')

# Màu trùng với hình Python (notebook 02, ô 1) để dashboard và báo cáo cùng một bảng màu
MAU_TH = {'Không thương hiệu': '#2a78d6', 'Thương hiệu nhỏ': '#eb6834', 'Thương hiệu lớn': '#1baf7a'}
THU_TU = {
    'brand_group': ['Không thương hiệu', 'Thương hiệu nhỏ', 'Thương hiệu lớn'],
    'product_group': ['Không dây (TWS)', 'Nhét tai', 'Chụp tai', 'Hở tai / một bên'],
    'location_group': ['TP.HCM', 'Hà Nội', 'Tỉnh khác', 'Nước ngoài'],
    'nhom_danh_gia': ['Chưa có điểm sao', '1–9', '10–49', '50–199', '200+'],
    'muc_giam': ['0%', '1–30%', '31–47%', '48–53%', '> 53%'],
    'danh_gia_gia': ['rẻ hơn hẳn (≤ 0,5 lần)', 'trong khoảng bình thường', 'đắt hơn hẳn (≥ 2 lần)'],   # đúng nhãn của ket_qua_du_doan.csv
}


def doc(duong_dan, **kw):
    return pd.read_csv(os.path.join(GOC, duong_dan), encoding='utf-8-sig', **kw)


def tao_fact():
    df = doc('../DATA/clean/lazada_tai_nghe_clean.csv', dtype={'item_id': str})
    kq = doc('../DATA/clean/ket_qua_du_doan.csv', dtype={'item_id': str})
    assert df.item_id.is_unique and kq.item_id.is_unique and len(df) == len(kq)

    # Khoảng giá: tứ phân vị như notebook 02 mục 3.1 (nhãn tính từ chính các mốc)
    q, cats = pd.qcut(df.price, 4, retbins=False), None
    cats = q.cat.categories
    nhan = ([f'Q1: ≤ {cats[0].right / 1000:,.0f}k']
            + [f'Q{i + 1}: {iv.left / 1000:,.0f}–{iv.right / 1000:,.0f}k' for i, iv in enumerate(cats) if 0 < i < 3]
            + [f'Q4: > {cats[3].left / 1000:,.0f}k'])
    df['nhom_gia'] = pd.qcut(df.price, 4, labels=nhan).astype(str)
    THU_TU['nhom_gia'] = nhan
    # Nhóm số đánh giá cho sản phẩm có điểm sao (notebook 02 mục 3.3)
    df['nhom_danh_gia'] = pd.cut(df.review_count.where(df.rating_score.notna()), [0, 9, 49, 199, 1e6],
                                 labels=THU_TU['nhom_danh_gia'][1:]).astype(str).replace('nan', 'Chưa có điểm sao')
    # Mức giảm (notebook 02 mục 3.4)
    df['muc_giam'] = pd.cut(df.discount_pct, [-1, 0, 30, 47, 53, 100], labels=THU_TU['muc_giam']).astype(str)
    df['dat_5_sao'] = np.where(df.rating_score.notna(), (df.rating_score == 5).astype(float), np.nan)

    cot = ['item_id', 'name', 'seller_name', 'url', 'dot_thu_thap', 'brand_group', 'product_group', 'location_group',
           'is_lazmall', 'price', 'log_price', 'discount_pct', 'muc_giam', 'nhom_gia', 'sold_num', 'has_sold',
           'rating_score', 'dat_5_sao', 'review_count', 'nhom_danh_gia', 'positive_seller_rating', 'ship_on_time_rate',
           'shipping_fee', 'so_thong_so_khai', 'kw_anc', 'kw_ai_dich', 'kw_man_hinh_led', 'name_mentions_big_brand',
           'price_outlier']
    fact = df[cot].merge(kq[['item_id', 'gia_du_doan', 'ty_so_that_du_doan', 'chenh_lech_pct', 'danh_gia_gia', 'tap']],
                         on='item_id', how='left', validate='one_to_one')
    return fact


def tao_dim(fact):
    dims = {}
    for ten, cot in [('Dim_ThuongHieu', 'brand_group'), ('Dim_LoaiTaiNghe', 'product_group'), ('Dim_NoiGui', 'location_group'),
                     ('Dim_NhomGia', 'nhom_gia'), ('Dim_NhomDanhGia', 'nhom_danh_gia'), ('Dim_MucGiam', 'muc_giam'),
                     ('Dim_DanhGiaGia', 'danh_gia_gia')]:
        d = pd.DataFrame({cot: THU_TU[cot], 'thu_tu': range(1, len(THU_TU[cot]) + 1)})
        if cot == 'brand_group':
            d['mau'] = d[cot].map(MAU_TH)
        dims[ten] = d
    dims['Dim_Dot'] = pd.DataFrame({'dot_thu_thap': [1, 2], 'ten_dot': ['Đợt 1 (13/11/2026)', 'Đợt 2 (19/11/2026)']})
    return dims


def tao_ref():
    ref = {}
    nguon = {'Ref_PheuLamSach': 'ket_qua/bang/nb01_nhat_ky_lam_sach.csv',
             'Ref_ANOVA': 'ket_qua/bang/nb03_anova_1_yeu_to.csv',
             'Ref_HeSo_OLS': 'ket_qua/mo_hinh/trong_so_ols_M2c_v1.csv',
             'Ref_SoSanhMoHinh': 'ket_qua/mo_hinh/so_sanh_3_mo_hinh.csv'}
    for ten, p in nguon.items():
        if not os.path.exists(os.path.join(GOC, p)):
            sys.exit(f'Thiếu {p}: chạy notebook tương ứng trước (01, 03, 05, 06)')
        ref[ten] = doc(p)
    # Đổi tên cột cho dễ dùng trong Power BI
    hs = ref['Ref_HeSo_OLS'].rename(columns={'Unnamed: 0': 'bien'})
    def ten_ngan(t):   # C(brand_group, Treatment('Không thương hiệu'))[T.Thương hiệu lớn] → brand_group = Thương hiệu lớn
        k = re.match(r"C\((\w+), Treatment\(.*?\)\)\[T\.(.*)\]$", t.strip())
        return f'{k.group(1)} = {k.group(2)}' if k else t.strip()
    hs.insert(1, 'bien_ngan', hs.bien.map(ten_ngan))
    hs['ghi_chu'] = f'M2c huấn luyện lại trên toàn bộ {len(doc("../DATA/clean/lazada_tai_nghe_clean.csv"))} dòng (notebook 05 mục 7), sai số chuẩn HC3'
    ref['Ref_HeSo_OLS'] = hs
    ss = ref['Ref_SoSanhMoHinh']
    doi = {'Unnamed: 0': 'mo_hinh', 'CV ngẫu nhiên': 'cv_ngau_nhien', 'CV theo shop': 'cv_theo_shop',
           'theo shop thấp nhất': 'cv_shop_thap_nhat', 'theo shop cao nhất': 'cv_shop_cao_nhat'}
    for c in ss.columns:
        k = re.match(r"\('(.+)', '(.+)'\)", c)
        if k:
            chi_so = {'R²': 'r2', 'RMSE (log10)': 'rmse_log', 'MAE (log10)': 'mae_log', 'sai số trung vị %': 'sai_so_tv_pct'}[k.group(1)]
            doi[c] = f'test_{k.group(2)}_{chi_so}'
    ref['Ref_SoSanhMoHinh'] = ss.rename(columns=doi)
    ref['Ref_ANOVA'] = ref['Ref_ANOVA'].rename(columns={'η²': 'eta2', 'p-value': 'p_value', 'Kết luận (α=0,05)': 'ket_luan'})
    return ref


def ghi_theme():
    """Theme Power BI cùng bảng màu với hình Python (View → Themes → Browse for themes)."""
    theme = {'name': 'DS111 Lazada', 'dataColors': list(MAU_TH.values()) + ['#9a9a9a', '#1c5cab', '#86b6ef'],
             'background': '#FFFFFF', 'foreground': '#252423', 'tableAccent': '#2a78d6'}
    with open(os.path.join(GOC, 'dashboard', 'theme_ds111.json'), 'w', encoding='utf-8') as f:
        json.dump(theme, f, ensure_ascii=False, indent=2)


def kiem_tra(fact, dims):
    van_de = []
    if not fact.item_id.is_unique:
        van_de.append('Fact_SanPham: item_id trùng')
    for ten, d in dims.items():
        khoa = d.columns[0]
        if not d[khoa].is_unique:
            van_de.append(f'{ten}: khóa {khoa} trùng')
        thieu = set(fact[khoa].dropna()) - set(d[khoa])
        if thieu:
            van_de.append(f'{ten}: Fact có giá trị không nằm trong Dim: {sorted(thieu)}')
        if fact[khoa].isna().any():
            van_de.append(f'Fact_SanPham: cột khóa {khoa} có ô trống')
    return van_de


def doi_chieu(fact):
    """Giá trị đúng của các measure (Python) ở vài ngữ cảnh lọc, để so với Power BI."""
    ngu_canh = {'Toàn bộ': fact.index == fact.index, 'Đợt 1': fact.dot_thu_thap == 1, 'Đợt 2': fact.dot_thu_thap == 2,
                'LazMall = 1': fact.is_lazmall == 1, 'Loại = Không dây (TWS)': fact.product_group == 'Không dây (TWS)'}
    for th in THU_TU['brand_group']:
        ngu_canh[f'Thương hiệu = {th}'] = fact.brand_group == th
    do = {
        'Số sản phẩm': lambda d: len(d),
        'Số shop': lambda d: d.seller_name.nunique(),
        'Giá trung vị': lambda d: d.price.median(),
        'Lượt bán trung vị': lambda d: d.sold_num.median(),       # MEDIAN của DAX bỏ qua ô trống, giống pandas
        '% LazMall': lambda d: d.is_lazmall.mean() * 100,
        '% đạt 5 sao': lambda d: d.dat_5_sao.mean() * 100,      # chỉ tính sản phẩm có điểm sao
        'Số tin đắt hơn hẳn': lambda d: d.danh_gia_gia.str.startswith('đắt hơn hẳn').sum(),
        'Số tin rẻ hơn hẳn': lambda d: d.danh_gia_gia.str.startswith('rẻ hơn hẳn').sum(),
        'Tỉ số giá thật / dự đoán (trung vị)': lambda d: d.ty_so_that_du_doan.median(),
    }
    dong = []
    for nc, m in ngu_canh.items():
        d = fact[m]
        for ten, f in do.items():
            v = float(f(d))
            dong.append({'ngu_canh': nc, 'measure': ten, 'gia_tri_python': round(v, 4),
                         'gia_tri_power_bi': '', 'khop': ''})
    return pd.DataFrame(dong)


def xuat():
    fact = tao_fact()
    dims = tao_dim(fact)
    ref = tao_ref()
    van_de = kiem_tra(fact, dims)
    if van_de:
        print('KIỂM TRA KHÔNG ĐẠT:'); print('\n'.join(' - ' + v for v in van_de)); return 1
    os.makedirs(RA, exist_ok=True)
    for ten, bang in {'Fact_SanPham': fact, **dims, **ref}.items():
        bang.to_csv(os.path.join(RA, f'{ten}.csv'), index=False, encoding='utf-8-sig')
        print(f'  {ten:18s} {bang.shape[0]:5d} dòng × {bang.shape[1]:2d} cột')
    ghi_theme()
    dc = doi_chieu(fact)
    dc.to_csv(os.path.join(GOC, 'dashboard', 'doi_chieu_so_lieu.csv'), index=False, encoding='utf-8-sig')
    print(f'Kiểm tra khóa: đạt. Bảng đối chiếu: {len(dc)} dòng → dashboard/doi_chieu_so_lieu.csv')
    print(dc[dc.ngu_canh.isin(['Toàn bộ'])].to_string(index=False))
    return 0


# ==================== Đối chiếu với Power BI đang mở ====================
def tim_dll():
    """AdomdClient của Power BI: bản cài từ trang Microsoft (Program Files) hoặc bản Microsoft Store (WindowsApps)."""
    ung_vien = [r'C:\Program Files\Microsoft Power BI Desktop\bin\Microsoft.PowerBI.AdomdClient.dll']
    try:
        noi_cai = subprocess.run(['powershell', '-NoProfile', '-Command',
                                  '(Get-AppxPackage -Name Microsoft.MicrosoftPowerBIDesktop).InstallLocation'],
                                 capture_output=True, text=True).stdout.strip()
        if noi_cai:
            ung_vien.append(os.path.join(noi_cai, 'bin', 'Microsoft.PowerBI.AdomdClient.dll'))
    except OSError:
        pass
    for p in ung_vien:
        if os.path.exists(p):
            return p
    sys.exit('Không thấy Microsoft.PowerBI.AdomdClient.dll: máy chưa cài Power BI Desktop?')


# Ngữ cảnh lọc: lọc qua bảng Dim như slicer trên dashboard
LOC = {
    'Toàn bộ': '',
    'Đợt 1': 'Dim_Dot[dot_thu_thap] = 1',
    'Đợt 2': 'Dim_Dot[dot_thu_thap] = 2',
    'LazMall = 1': 'Fact_SanPham[is_lazmall] = 1',
    'Loại = Không dây (TWS)': 'Dim_LoaiTaiNghe[product_group] = "Không dây (TWS)"',
    'Thương hiệu = Không thương hiệu': 'Dim_ThuongHieu[brand_group] = "Không thương hiệu"',
    'Thương hiệu = Thương hiệu nhỏ': 'Dim_ThuongHieu[brand_group] = "Thương hiệu nhỏ"',
    'Thương hiệu = Thương hiệu lớn': 'Dim_ThuongHieu[brand_group] = "Thương hiệu lớn"',
}
DEM = {'Số sản phẩm', 'Số shop', 'Số tin đắt hơn hẳn', 'Số tin rẻ hơn hẳn'}   # số đếm: phải bằng tuyệt đối


def cong_engine():
    ds = []
    for goc in (r'%LOCALAPPDATA%\Microsoft\Power BI Desktop',              # bản cài từ trang Microsoft
                r'%USERPROFILE%\Microsoft\Power BI Desktop Store App'):     # bản Microsoft Store
        ds += glob.glob(os.path.expandvars(goc + r'\AnalysisServicesWorkspaces\*\Data\msmdsrv.port.txt'))
    if not ds:
        sys.exit('Không thấy Power BI đang mở: mở dashboard/DS111_Lazada_TaiNghe.pbix rồi chạy lại.')
    ds.sort(key=os.path.getmtime)
    return open(ds[-1], encoding='utf-16-le', errors='ignore').read().strip('\x00\ufeff \r\n') or \
        open(ds[-1], encoding='utf-8', errors='ignore').read().replace('\x00', '').strip()


def chay_dax(cong, truy_van):
    """Chạy nhiều truy vấn DAX qua PowerShell + AdomdClient, trả về list kết quả (mỗi truy vấn 1 dict)."""
    ps = ["Add-Type -Path '" + tim_dll() + "'",
          f"$c = New-Object Microsoft.AnalysisServices.AdomdClient.AdomdConnection('Data Source=localhost:{cong}')",
          "$c.Open()", "$kq = @()"]
    for q in truy_van:
        ps += ["$cmd = $c.CreateCommand()", "$cmd.CommandText = @'\n" + q + "\n'@", "$r = $cmd.ExecuteReader()", "$h = @{}",
               "while ($r.Read()) { for ($i=0; $i -lt $r.FieldCount; $i++) { $h[$r.GetName($i)] = $r.GetValue($i) } }",
               "$r.Close()", "$kq += ,$h"]
    ps += ["$c.Close()", "$kq | ConvertTo-Json -Depth 3 -Compress"]
    with tempfile.NamedTemporaryFile('w', suffix='.ps1', delete=False, encoding='utf-8-sig') as f:
        f.write('\n'.join(ps)); ten = f.name
    out = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', ten],
                         capture_output=True, text=True, encoding='utf-8')
    os.remove(ten)
    if out.returncode != 0 or not out.stdout.strip():
        sys.exit('Lỗi khi hỏi Power BI:\n' + out.stderr)
    return json.loads(out.stdout)


def doi_chieu_voi_power_bi():
    py = pd.read_csv(os.path.join(GOC, 'dashboard', 'doi_chieu_so_lieu.csv'), encoding='utf-8-sig')
    measures = list(dict.fromkeys(py.measure))
    cong = cong_engine()
    print('Power BI engine: localhost:' + cong)
    cot = ', '.join(f'"{i}", [{m}]' for i, m in enumerate(measures))
    truy_van = [f'EVALUATE CALCULATETABLE ( ROW ( {cot} ){", " + f if f else ""} )' for f in LOC.values()]
    kq = chay_dax(cong, truy_van)
    dong = []
    for (nc, _), h in zip(LOC.items(), kq):
        for i, m in enumerate(measures):
            gia_tri = next((v for k, v in h.items() if k.strip('[]') == str(i)), None)
            dong.append({'ngu_canh': nc, 'measure': m, 'gia_tri_power_bi': None if gia_tri is None else float(gia_tri)})
    pbi = pd.DataFrame(dong)
    bang = py.drop(columns=['gia_tri_power_bi', 'khop'], errors='ignore').merge(pbi, on=['ngu_canh', 'measure'], how='left')
    bang['chenh_lech'] = (bang.gia_tri_power_bi - bang.gia_tri_python).abs()
    nguong = bang.measure.map(lambda m: 0 if m in DEM else 0.01)
    bang['khop'] = (bang.chenh_lech <= nguong + 1e-9).map({True: 'Có', False: 'KHÔNG'})
    bang.to_csv(os.path.join(GOC, 'dashboard', 'ket_qua_doi_chieu.csv'), index=False, encoding='utf-8-sig')
    so_khop = (bang.khop == 'Có').sum()
    print(f'Khớp {so_khop}/{len(bang)} số → dashboard/ket_qua_doi_chieu.csv')
    if so_khop < len(bang):
        print(bang[bang.khop != 'Có'].to_string(index=False))
    return 0 if so_khop == len(bang) else 1


if __name__ == '__main__':
    sys.exit(doi_chieu_voi_power_bi() if '--doi-chieu' in sys.argv else xuat())
