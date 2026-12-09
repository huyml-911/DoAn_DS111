# -*- coding: utf-8 -*-
"""In tiến độ đợt mở rộng 1550 dòng (đọc lazada_tai_nghe_1500.csv + các file lz1500 trong details_dom)."""
import csv
import glob
import os
import re
import sys
from collections import Counter
from datetime import datetime, timedelta

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "data", "raw")
CSV = os.path.join(RAW, "lazada_tai_nghe_1500.csv")
DOM = os.path.join(RAW, "details_dom")
SEC_PER_ITEM = 32   # đo thực tế đợt 25-28 (gồm trang nạp chậm + nghỉ 8-20 s), cộng ~3 phút nghỉ mỗi 40 SP

rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
st = Counter(r["detail_status"] for r in rows)
ok = sum(v for k, v in st.items() if k.startswith("ok"))
pending, timeout = st.get("pending", 0), st.get("timeout", 0)
files = [f for f in glob.glob(os.path.join(DOM, "lz1500_chitiet_b*.json"))]
nums = [int(m.group(1)) for f in files if (m := re.search(r"_b(\d+)\.json$", f))]
last_b = max(nums) if nums else 0
last_f = max(files, key=os.path.getmtime) if files else None
last_t = datetime.fromtimestamp(os.path.getmtime(last_f)).strftime("%H:%M") if last_f else "-"
stops = sorted(glob.glob(os.path.join(DOM, "lz1500_chitiet_STATUS*")), key=os.path.getmtime)
remain = pending + timeout
eta_min = round(remain * SEC_PER_ITEM / 60 + remain / 40 * 3)
bar_n = round(ok * 30 / len(rows))
print("TIẾN ĐỘ CÀO CHI TIẾT LAZADA - ĐỢT MỞ RỘNG 1550 DÒNG (đồ án DS111)")
print(f"Cập nhật lúc        : {datetime.now():%d/%m %H:%M:%S}")
print(f"[{'█' * bar_n}{'░' * (30 - bar_n)}] {ok * 100 / len(rows):.1f}%")
print(f"Có chi tiết         : {ok} / {len(rows)} dòng")
print(f"Chưa lấy (pending)  : {pending}")
print(f"Timeout (thử lại)   : {timeout}")
print(f"Chỉ xem trên app    : {st.get('app_only', 0)}")
print(f"Đợt đã gộp gần nhất : đợt {last_b} (file lúc {last_t}) - đợt đang chạy: {last_b + 1}")
print(f"Dự kiến xong        : ~{(datetime.now() + timedelta(minutes=eta_min)):%H:%M} (còn ~{eta_min} phút, gồm thử lại timeout)")
if stops and last_f and os.path.getmtime(stops[-1]) > os.path.getmtime(last_f):
    print(f"ĐÃ DỪNG             : {os.path.basename(stops[-1])}")
else:
    print("Trạng thái          : đang chạy (chưa có file dừng mới)")

# --- Đợt cào lại các dòng timeout (28/11) ---
HC = os.path.join(DOM, "hang_cho_cao_lai_2811.json")
if os.path.exists(HC):
    import json
    hc = json.load(open(HC, encoding="utf-8"))
    ids = set(hc["item_id"])
    st_hc = Counter(r["detail_status"] for r in rows if r["item_id"] in ids)
    xong = sum(v for k, v in st_hc.items() if k.startswith("ok"))
    con = st_hc.get("timeout", 0)
    print()
    print(f"CÀO LẠI DÒNG TIMEOUT (bắt đầu {hc.get('bat_dau', '')})")
    print(f"  Đã lấy được chi tiết : {xong} / {len(ids)}   |   còn timeout: {con}   |   app_only: {st_hc.get('app_only', 0)}")
    eta2 = round(con * 25 / 60 + con / 40 * 2.5)
    if con:
        print(f"  Còn lại khoảng       : ~{eta2} phút (nhịp 8-15 s/sp + nghỉ 2-3 phút/40 sp)")
print()
print("Số liệu tăng sau mỗi đợt 40 sản phẩm (khi file được gộp vào CSV).")
print("Tiến độ từng sản phẩm: khung 'Tiến độ cào chi tiết DS111' góc dưới phải tab Lazada (nhóm tab Claude).")
