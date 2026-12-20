"""K4 – Đối chiếu số giữa dashboard Power BI và Python.

Chạy khi Power BI Desktop ĐANG MỞ file dashboard:   python tools/doi_chieu_power_bi.py
Script hỏi thẳng engine của Power BI (Analysis Services cục bộ, qua thư viện AdomdClient có sẵn trong bộ cài Power BI),
tính đúng các measure DAX của dashboard ở từng ngữ cảnh lọc, rồi so với dashboard/doi_chieu_so_lieu.csv (Python).
Đầu ra: dashboard/ket_qua_doi_chieu.csv (cột gia_tri_power_bi, chenh_lech, khop).
"""
import glob
import json
import os
import subprocess
import sys
import tempfile

import pandas as pd

GOC = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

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


DLL = tim_dll()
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
    ps = ["Add-Type -Path '" + DLL + "'",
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


def main():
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
    sys.exit(main())
