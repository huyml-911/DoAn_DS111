# -*- coding: utf-8 -*-
"""
du_doan_tin_moi.py – Thử mô hình cuối (OLS M2c, huấn luyện lại trên 1498 dòng) trên tin đăng MỚI,
không có trong bộ dữ liệu (lấy sau 19/11/2026).

Đầu vào : data/tin_moi/tin_moi_raw.json – danh sách {"listing": <một listItem của trang tìm kiếm>,
          "detail": <kết quả __lzExtract của scraper/lazada_detail_dom.js>, "ngay_lay": "YYYY-MM-DD HH:MM"}
Đầu ra  : data/tin_moi/ket_qua_tin_moi.csv (giá thật, giá dự đoán, tỉ số, nhãn) và bảng in ra màn hình.

Cách biến đổi giống hệt quá trình thu thập và làm sạch thật:
  listing  -> scraper/lazada_scraper.parse_list_item
  chi tiết -> scraper/merge_dom_details.parse_dom, scraper/sua_loi_dot2 + hoan_thien_du_lieu (bảo hành, số pin, Bluetooth)
  làm sạch -> quy tắc của notebook 01 (mục B.6–B.11) chép lại bên dưới
  đặc trưng -> src/dac_trung.tao_dac_trung; mô hình -> src/mo_hinh_gia.HoiQuyTuyenTinh.tai(Model/...)

Chạy ở thư mục gốc repo:  python tools/du_doan_tin_moi.py
"""
from __future__ import annotations

import json
import os
import re
import sys

import numpy as np
import pandas as pd

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(GOC, "src"), os.path.join(GOC, "scraper")]
sys.stdout.reconfigure(encoding="utf-8")

from dac_trung import tao_dac_trung  # noqa: E402
from hoan_thien_du_lieu import first_num, warranty_months  # noqa: E402
from lazada_scraper import parse_list_item  # noqa: E402
from merge_dom_details import parse_dom  # noqa: E402
from sua_loi_dot2 import bao_hanh_tu_dich_vu  # noqa: E402
from mo_hinh_gia import HoiQuyTuyenTinh  # noqa: E402

FILE_VAO = os.path.join(GOC, "data", "tin_moi", "tin_moi_raw.json")
FILE_RA = os.path.join(GOC, "data", "tin_moi", "ket_qua_tin_moi.csv")
FILE_MO_HINH = os.path.join(GOC, "Model", "ols_M2c_gon_chan_ship_v1.json")
FILE_ABT = os.path.join(GOC, "data", "data_model", "lazada_tai_nghe_abt.csv")
FILE_SACH = os.path.join(GOC, "data", "clean", "lazada_tai_nghe_clean.csv")

# ---- Quy tắc notebook 01 (chép nguyên) ----
KHONG_TH = {'No Brand', 'OEM', 'TWS', 'Nobard'}
LON = {'Apple', 'Sony', 'Bose', 'Sennheiser', 'JBL', 'Marshall', 'Jabra', 'Samsung', 'HUAWEI', 'HONOR', 'Xiaomi', 'Redmi', 'OPPO', 'vivo',
       'Realme', 'Nothing', 'Anker', 'Soundcore', 'UGREEN', 'Shokz', 'EarFun', 'Philips', 'BASEUS', 'Lenovo', 'HTC', 'hoco.', 'Borofone',
       'Monster', 'Vention', 'MoonDrop', 'Edifier', 'QCY', 'SoundPEATS', '1More', 'JLAB', 'Havit', 'Haylou', 'Skullcandy', 'Belkin',
       'Acer', 'HP', 'Black Shark', 'Final Audio Design', 'FIIL', 'KZ', 'Kinera', 'Remax', 'ORICO', 'Defunc', 'Miniso', 'Jeep', 'K-TOUCH'}
DAU_HIEU = {'Apple': r'apple|airpods', 'Sony': r'\bsony\b|wh-1000|wf-1000', 'Bose': r'\bbose\b|quietcomfort', 'JBL': r'\bjbl\b',
            'Samsung': r'samsung|galaxy buds', 'Xiaomi': r'xiaomi', 'Redmi': r'redmi', 'HUAWEI': r'huawei|freebuds', 'OPPO': r'\boppo\b|enco',
            'Anker': r'anker|soundcore', 'Soundcore': r'soundcore|anker', 'BASEUS': r'baseus|\bbs1\b', 'hoco.': r'\bhoco\b', 'Lenovo': r'lenovo|thinkplus|erazer',
            'UGREEN': r'ugreen', 'Marshall': r'marshall', 'Sennheiser': r'sennheiser', 'Jabra': r'jabra', 'Edifier': r'edifier', 'QCY': r'\bqcy\b',
            'Shokz': r'shokz|openfit|openswim|openrun', 'K-TOUCH': r'k-touch|ktouch', 'HTC': r'\bhtc\b', 'Philips': r'philips', 'Monster': r'monster',
            'Vention': r'vention', 'Miniso': r'miniso', 'Jeep': r'\bjeep\b', 'EarFun': r'earfun', 'SoundPEATS': r'soundpeats', 'Borofone': r'borofone',
            'Skullcandy': r'skullcandy', 'Belkin': r'belkin', 'Nothing': r'\bnothing\b', 'vivo': r'\bvivo\b', 'HONOR': r'\bhonor\b', 'Realme': r'realme',
            'Haylou': r'haylou', 'MoonDrop': r'moondrop', 'FIIL': r'\bfiil\b', 'KZ': r'\bkz\b', 'Kinera': r'kinera', 'Havit': r'havit', 'JLAB': r'\bjlab\b',
            '1More': r'1more', 'Acer': r'\bacer\b', 'HP': r'\bhp\b', 'Remax': r'remax', 'ORICO': r'orico', 'Defunc': r'defunc', 'Black Shark': r'black shark',
            'Final Audio Design': r'final audio'}
TU_CHI_TUONG_THICH = re.compile(r'\b(?:cho|for|with)\b|tương thích|dành cho')
CHUAN_LOAI = {'Tai nghe không dây': 'Không dây (TWS)', 'Tai nghe nhét tai': 'Nhét tai',
              'Tai nghe chụp tai cỡ lớn': 'Chụp tai', 'Tai nghe chụp tai': 'Chụp tai',
              'Tai nghe hở tai': 'Hở tai / một bên', 'Tai nghe một bên kèm mic': 'Hở tai / một bên'}
NUOC_NGOAI = {'China', 'Hong Kong', 'Nước ngoài', 'South Korea'}
TU_KHOA = {'kw_anc': r'\banc\b|chống ồn chủ động|khử (?:tiếng )?ồn chủ động|active noise',
           'kw_man_hinh_led': r'màn hình|\blcd\b|\bled\b'}
SUA_BRAND = {'erazer': 'Lenovo', 'fiil': 'FIIL', 'ZOMBIES CAT': 'ZombiesCat', 'SHUKE': 'Shuke'}


def loai_tu_ten(name):
    n = name.lower()
    if re.search(r'chụp tai|over-ear|headphone', n): return 'Chụp tai'
    if re.search(r'mũ bảo hiểm|xe máy|một bên|1 bên|clip-on|kẹp|mở tai|hở tai|xương|\bows\b|không nhét tai', n): return 'Hở tai / một bên'
    if re.search(r'đeo cổ|vòng đeo cổ|vòng cổ|neckband', n): return 'Nhét tai'
    return 'Không dây (TWS)'


def tim_hang(name):
    n = str(name).lower(); tot = None
    for hang, mau in DAU_HIEU.items():
        for mt in re.finditer(mau, n):
            if TU_CHI_TUONG_THICH.search(n[max(0, mt.start() - 30):mt.start()]): continue
            if tot is None or mt.start() < tot[1]: tot = (hang, mt.start())
            break
    return tot[0] if tot else None


def vung(x):
    if x is None or pd.isna(x): return np.nan
    if 'Hồ Chí Minh' in x: return 'TP.HCM'
    if x == 'Hà Nội': return 'Hà Nội'
    if x in NUOC_NGOAI: return 'Nước ngoài'
    return 'Tỉnh khác'


def lam_sach(dong: dict) -> dict:
    d = dict(dong)
    # B.7: điểm và số đánh giá lấy từ trang chi tiết
    d['review_count'] = d.get('rating_count_detail')
    d['rating_score'] = d.get('rating_avg_detail') if (d.get('rating_count_detail') or 0) > 0 else np.nan
    # B.6: lượt bán, % giảm
    d['has_sold'] = int(d.get('sold_num') is not None)
    d['log_sold'] = np.log10(d['sold_num'] + 1) if d.get('sold_num') is not None else np.nan
    if not d.get('original_price') or d.get('discount_pct') is None:
        d['discount_pct'] = 0.0
    # B.9: số pin, Bluetooth, biến thể
    pin = first_num(d.get('battery_hours'))
    d['battery_hours_clean'] = pin if pin is not None and 2 <= pin <= 100 else np.nan
    d['has_battery'] = int(not pd.isna(d['battery_hours_clean']))
    bt = first_num(d.get('bluetooth_version'))
    d['bluetooth_version_num'] = bt if bt is not None and 3 <= bt <= 6 else np.nan
    d['n_variants_capped'] = min(d.get('n_variants') or 1, 20)
    # B.10: bảo hành (0 tháng = không bảo hành), loại tai nghe, thương hiệu, nơi gửi, chống nước
    # như scraper/sua_loi_dot2.py: thiếu thời gian bảo hành thì tách từ mục "Đổi trả và Bảo hành"
    if not d.get('warranty'):
        d['warranty'] = bao_hanh_tu_dich_vu(d.get('service_raw') or '')[0]
    wm = warranty_months(d.get('warranty'))
    d['warranty_months'] = wm if wm is not None else np.nan
    d['product_group'] = CHUAN_LOAI.get(d.get('product_type')) or loai_tu_ten(d['name'])
    brand = d.get('brand') or 'No Brand'
    brand = SUA_BRAND.get(brand, brand)
    if brand == 'HTC' and re.search(r'(?i)lenovo|erazer', d['name']): brand = 'Lenovo'
    d['brand'] = brand
    d['brand_group'] = 'Không thương hiệu' if brand in KHONG_TH else ('Thương hiệu lớn' if brand in LON else 'Thương hiệu nhỏ')
    d['name_mentions_big_brand'] = int(d['brand_group'] == 'Không thương hiệu' and tim_hang(d['name']) is not None)
    d['location_group'] = vung(d.get('location'))
    w = str(d.get('waterproof') or '').upper().strip()
    w = '' if w in ('', 'NOT RATED', 'NAN', 'NONE') else w
    d['waterproof_group'] = 'Không khai báo' if not w else ('Có mã IP' if w.startswith('IP') else 'Có (không rõ cấp)')
    # B.11: từ khóa trong tên
    for cot, mau in TU_KHOA.items():
        d[cot] = int(bool(re.search(mau, d['name'], re.I)))
    return d


def main() -> int:
    with open(FILE_VAO, encoding='utf-8') as f:
        ds = json.load(f)
    sach = pd.read_csv(FILE_SACH, usecols=['item_id'], dtype=str)
    dong = []
    for i, r in enumerate(ds, 1):
        l = parse_list_item(r['listing'], 1, i)
        l.update(parse_dom(r['detail'], l['name']))
        l['service_raw'] = r['detail'].get('service')
        l['ngay_lay'] = r.get('ngay_lay')
        l['co_trong_bo_du_lieu'] = int(l['item_id'] in set(sach.item_id))
        dong.append(lam_sach(l))
    df = tao_dac_trung(pd.DataFrame(dong))
    abt = pd.read_csv(FILE_ABT)
    m = HoiQuyTuyenTinh.tai(FILE_MO_HINH, abt)
    df['gia_du_doan'] = m.du_doan(df).round(-3)
    df['ty_so'] = (df.price / df.gia_du_doan).round(2)
    df['nhan'] = np.select([df.ty_so >= 2, df.ty_so <= 0.5], ['Đắt hơn hẳn', 'Rẻ hơn hẳn'], 'Bình thường')
    df['sai_so_pct'] = ((np.maximum(df.ty_so, 1 / df.ty_so) - 1) * 100).round(1)
    cot = ['item_id', 'co_trong_bo_du_lieu', 'ngay_lay', 'name', 'brand', 'brand_group', 'product_group', 'location_group', 'is_lazmall',
           'warranty_group', 'shipping_fee', 'positive_seller_rating', 'rating_score', 'sold_num', 'price', 'gia_du_doan', 'ty_so', 'sai_so_pct', 'nhan', 'url']
    os.makedirs(os.path.dirname(FILE_RA), exist_ok=True)
    df[cot].to_csv(FILE_RA, index=False, encoding='utf-8-sig')
    with pd.option_context('display.width', 200, 'display.max_colwidth', 45):
        print(df[['name', 'brand_group', 'price', 'gia_du_doan', 'ty_so', 'nhan']].assign(name=df.name.str[:45]).to_string())
    moi = df[df.co_trong_bo_du_lieu == 0]
    print(f'\n{len(moi)}/{len(df)} tin không có trong bộ dữ liệu; sai số trung vị trên các tin này: {moi.sai_so_pct.median():.1f}% '
          f'(trên tập test của báo cáo: 45,7%; ngoài mẫu 1498 tin: 41,8%)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
