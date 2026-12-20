# Nhóm 30 – DS111.R11: Tai nghe Bluetooth trên Lazada

Gói gồm 2 thư mục đặt cạnh nhau, **không tách rời** vì code đọc và ghi dữ liệu ở `../DATA`:

- `CODE/`: toàn bộ code, từ cào dữ liệu đến mô hình cuối và dashboard.
- `DATA/`: dữ liệu thô nhóm tự cào `raw/lazada_tai_nghe_1500.csv` (1550 dòng × 80 cột) và từ điển mô tả 80 cột `raw/data_dictionary_lazada.csv`. Tập sạch (`DATA/clean/`) và bảng đặc trưng (`DATA/data_model/`) **được tạo ra khi chạy code**.

## Cấu trúc

```
CODE/
├─ chay_toan_bo.py    chạy lại mọi bước phân tích bằng một lệnh
├─ scraper/           cào dữ liệu Lazada, gộp và sửa dữ liệu thô
├─ notebooks/         01 → 08: làm sạch, phân tích, mô hình, demo
├─ src/               hàm dùng chung cho notebook, xuất dữ liệu dashboard
├─ ket_qua/           mo_hinh/ (mô hình cuối, hệ số), bang/ (CSV), hinh/ (PNG), tin_moi/ (demo)
└─ dashboard/         file Power BI và dữ liệu của nó
```

## Các bước theo thứ tự

| Bước | Việc | File | Đầu ra |
|---|---|---|---|
| 1a | Cào danh sách sản phẩm | `scraper/lazada_scraper.py` | danh sách sản phẩm (CSV) |
| 1b | Cào trang chi tiết | `scraper/lazada_detail_dom.js` | chi tiết từng đợt (JSON) |
| 1c | Gộp, sửa lỗi, chuẩn hóa | `scraper/gop_du_lieu.py` | `DATA/raw/lazada_tai_nghe_1500.csv` |
| 2 | Làm sạch | `notebooks/01_lam_sach_du_lieu.ipynb` | `DATA/clean/lazada_tai_nghe_clean.csv` |
| 3 | Phân tích khám phá (EDA) | `notebooks/02_eda.ipynb` | `ket_qua/hinh/` |
| 4 | Tương quan, ANOVA | `notebooks/03_tuong_quan_anova.ipynb` | `ket_qua/bang/`, `ket_qua/hinh/` |
| 5 | Tạo đặc trưng, chia train/test | `notebooks/04_chuan_bi_dac_trung.ipynb`, `src/dac_trung.py` | `DATA/data_model/` |
| 6 | **Mô hình cuối: OLS M2c** (21 biến, dự đoán log10 giá) | `notebooks/05_mo_hinh.ipynb`, `src/mo_hinh_gia.py` | `ket_qua/mo_hinh/`, `DATA/clean/ket_qua_du_doan.csv` |
| 7 | So sánh với cây quyết định, Gradient Boosting | `notebooks/06_so_sanh_mo_hinh.ipynb` | `ket_qua/mo_hinh/so_sanh_3_mo_hinh.csv` |
| 8 | Sai số theo nhóm, Bonferroni/Holm, khoảng tin cậy | `notebooks/07_bo_sung_sai_so_va_bonferroni.ipynb` | `ket_qua/bang/nb07_*.csv` |
| 9 | Xuất dữ liệu cho dashboard | `src/power_bi.py` | `dashboard/du_lieu/` |
| 10 | Dashboard Power BI (3 trang) | `dashboard/DS111_Lazada_TaiNghe.pbix` | – |
| 11 | Demo: dự đoán giá tin đăng mới | `notebooks/08_demo_tin_moi.ipynb`, `src/du_doan_tin_moi.py` | `ket_qua/tin_moi/ket_qua_tin_moi.csv` |

## Cách chạy

Cài **Python 3.13**, mở terminal tại thư mục `CODE/`:

```
py -3.13 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -X utf8 chay_toan_bo.py
```

Lệnh cuối chạy bước 2 → 9 từ dữ liệu thô có sẵn, mất khoảng 5–10 phút. **Lần đầu phải chạy đủ**, hoặc mở từng notebook và chạy theo thứ tự 01 → 07, vì bước sau dùng dữ liệu do bước trước tạo ra. Những lần sau có thể thêm `--xem` để chỉ in các con số chính, hoặc `--buoc 1 4` để chỉ chạy vài bước (số bước ở đây là số notebook).

## Dashboard

Mở `dashboard/DS111_Lazada_TaiNghe.pbix` bằng Power BI Desktop là xem được ngay.

Muốn bấm **Refresh**, cần đổi đường dẫn nguồn trước, vì file lưu đường dẫn của máy đã dựng dashboard: *Transform data → Data source settings → Change Source*, trỏ từng file tới `CODE/dashboard/du_lieu/`.

Khi dashboard đang mở, `python src/power_bi.py --doi-chieu` so các chỉ số trên dashboard với Python. Thiết kế và công thức DAX: `dashboard/THIET_KE_DASHBOARD.md`.

## Cào lại dữ liệu (không bắt buộc)

Dữ liệu thô đã gộp sẵn trong `DATA/raw/`; các file trung gian của từng đợt cào không nộp kèm. Nếu cào lại, số liệu sẽ khác vì tin đăng trên Lazada thay đổi. Cần Google Chrome và `pip install requests playwright`, rồi chạy trong `scraper/`:

1. Danh sách: `python lazada_scraper.py --listing-only --pages 12 --max-items 450 --out <file.csv>`
2. Chi tiết: mở một trang sản phẩm Lazada trong Chrome, dán `lazada_detail_dom.js` vào Console, gọi `__lzMaster([...item_id...])`. Script nghỉ 8–20 giây mỗi sản phẩm, 40 sản phẩm tải về một file JSON.
3. Gộp: `python gop_du_lieu.py` (chạy không tham số để xem các lệnh con). Lệnh này **ghi đè** file trong `DATA/raw/`, nên sao lưu trước.

Code không tự giải hay né captcha: gặp captcha thì chờ người dùng hoặc dừng. Nhóm cào 2 đợt: 13/11/2026 (444 sản phẩm) và 19/11/2026 (1106 sản phẩm), bổ sung phần thiếu ngày 28–29/11.
