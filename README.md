# Tai nghe Bluetooth trên Lazada – Đồ án DS111 (Phân tích dữ liệu)

Đồ án môn **DS111 – Phân tích dữ liệu**, nhóm 30, lớp DS111.R11 (ngành Khoa học máy tính). Nhóm tự cào dữ liệu tai nghe Bluetooth trên Lazada Việt Nam, rồi làm sạch, phân tích khám phá (EDA), kiểm định (tương quan, ANOVA) và xây mô hình dự đoán giá.

## 1. Đề tài

Đề tài đứng ở **góc nhìn người mua** (nhóm chốt ngày 05/12/2026, xem `PIPELINE_DO_AN.md` GĐ0):

> Người mua tai nghe Bluetooth trên Lazada: sản phẩm này có đang bán ở giá hợp lý so với những gì trang sản phẩm cho thấy không? Yếu tố nào đi cùng giá và lượt bán?

Bốn loại phân tích theo Bài 01: **mô tả** (EDA, notebook 02), **chẩn đoán** (tương quan, ANOVA, notebook 03), **dự đoán** (hồi quy log giá, notebook 05–06), **đề xuất** (khuyến nghị cho người mua, báo cáo mục 5.3: `bao_cao/noi_dung/muc5_3_khuyen_nghi.md`).

## 2. Dữ liệu

| | File | Kích thước |
|---|---|---|
| Dữ liệu thô (tự cào, 2 đợt 13/11 và 19/11/2026, 5 từ khóa) | `data/raw/lazada_tai_nghe_1500.csv` | 1550 dòng × 80 cột, 1513 dòng có trang chi tiết |
| Tập sạch (notebook 01) | `data/clean/lazada_tai_nghe_clean.csv` | 1498 dòng × 66 cột; 1382 dòng có lượt bán (nhóm đã loại tin Kinera 77,2 triệu ngày 15/12) |
| Bảng đặc trưng cho mô hình (notebook 04 hoặc `src/tao_abt.py`) | `data/data_model/lazada_tai_nghe_abt.csv` | chia train/test 80/20, thêm cột chia theo shop `tap_shop` |
| Kết quả dự đoán giá (bàn giao cho dashboard) | `data/clean/ket_qua_du_doan.csv` | 1498 dòng |

Cách cào, từng đợt, từng từ khóa: `scraper/README.md`. Từ điển dữ liệu: `data/raw/data_dictionary_lazada.csv`.

**Link công khai (ghi trong báo cáo, tài liệu tham khảo [2] và [3]):**
- Bộ dữ liệu (thô, đã làm sạch, từ điển dữ liệu): https://drive.google.com/drive/folders/1Qt5JwFgUKDeSqMfsnfHv5PjvHtQj4HHK?usp=sharing
- Mã nguồn: https://github.com/huyml-911/DoAn_DS111 (gói nộp gọn: nhánh `NỘP`, thư mục `Nhom30_DS111/CODE` và `Nhom30_DS111/DATA`)

## 3. Câu hỏi và câu trả lời

Q1–Q8 lấy từ ô đầu của `notebooks/02_eda.ipynb`. Số liệu lấy từ output notebook đã chạy (n = 1498; câu hỏi về lượt bán dùng 1382 dòng có lượt bán). Đây là **liên hệ thống kê, không phải nhân quả**.

| # | Câu hỏi | Chỉ số dùng để trả lời | Notebook / mục | Câu trả lời ngắn |
|---|---|---|---|---|
| Q1 | Giá có quyết định lượt bán không? | Spearman ρ, Pearson, Kendall; lượt bán trung vị theo tứ phân vị giá; tách theo đợt | 02 mục 3.1; 03 A.3, D | **Không.** ρ = −0,168 trên toàn bộ nhưng ≈ 0 trong từng đợt. Lượt bán trung vị theo 4 nhóm giá: 64,5 / 9 / 13,5 / 18, chỉ nhóm rẻ nhất (≤ 124 nghìn) bán tốt hơn rõ. |
| Q2 | Nhóm thương hiệu, LazMall, nơi gửi khác nhau thế nào? | Giá, lượt bán trung vị; ANOVA một yếu tố (η²) + Tukey; ANOVA hai yếu tố | 02 mục 3.2, 4.2; 03 B, C.2 | Thương hiệu khác biệt lớn về giá (**η² = 0,344**; giá trung vị thương hiệu lớn 476 nghìn, hàng không thương hiệu 147 nghìn) nhưng rất nhỏ về lượt bán (η² = 0,011). LazMall không có nghĩa là đắt hơn (tương tác thương hiệu × LazMall p < 0,0001). Nơi gửi liên quan tới lượt bán (η² = 0,077), hàng nước ngoài bán thấp nhất. |
| Q3 | Điểm sao có đáng tin không? | Tỉ lệ đạt 5,0 sao theo số đánh giá; so Pearson với Spearman/Kendall | 02 mục 3.3; 03 A.4 | **Ít đáng tin khi ít đánh giá:** 76% đạt 5,0 sao khi có 1–9 đánh giá, so với 10% khi có từ 200 đánh giá (n = 986). Nên xem số đánh giá trước. |
| Q4 | Giảm giá sâu có giúp bán chạy hơn không? | Phân bố % giảm; Spearman; ANOVA + Tukey | 02 mục 3.4; 03 B | **Chưa có bằng chứng.** % giảm dồn ở 50% và 23%; ρ(% giảm, giá) = −0,45, tức giảm sâu là cách trình bày của hàng rẻ. η² = 0,137 nhưng chủ yếu do một shop giảm đồng loạt 23%; bỏ shop đó còn 0,051. |
| Q5 | Niêm yết đầy đủ thông tin có liên quan tới lượt bán không? | Lượt bán trung vị theo số thông số khai (0–5); ANOVA + ANOVA hai yếu tố | 02 mục 4.1; 03 C.1 | **Có nhưng nhỏ:** khai đủ 5/5 bán trung vị 123,5 so với 17 khi khai 0 (hàng không thương hiệu); η² = 0,053, rõ nhất ở hàng trong nước. Chỉ vững ở đợt 1. |
| Q6 | Doanh số tập trung hay phân tán? | Tỉ lệ lượt bán của top sản phẩm, top shop; hệ số Gini | 02 mục 2.3 | **Rất tập trung:** top 10% sản phẩm chiếm 87,2% lượt bán; 5/308 shop chiếm 61,1%; Gini khoảng 0,91. |
| Q7 | Tính năng quảng cáo trong tên gắn với mức giá nào? | Giá và lượt bán trung vị có / không có từ khóa | 02 mục 3.5 | ANC đắt khoảng 1,6 lần (350 so với 219 nghìn), AI dịch khoảng 1,9 lần (395 so với 207 nghìn), nhưng không bán hơn. Màn hình/LED là dấu hiệu hàng rẻ (159 so với 236 nghìn). |
| Q8 | Hàng không thương hiệu "mượn tên" hãng lớn bán giá nào, có chạy không? | Như Q7 | 02 mục 3.5 | 54 sản phẩm, giá trung vị khoảng 365 nghìn (đắt hơn hàng thường) nhưng bán kém: trung vị 9,5 so với 27. n nhỏ, chỉ là gợi ý. |
| Q9 | Dự đoán giá được tới đâu, yếu tố nào quyết định giá? | R² trên log10 giá (CV trên train, test, test shop mới); sai số trung vị theo % giá; hệ số OLS | 05 mục 3–6; 06 mục 5–7 | OLS M2c (21 biến) đạt **R² test 0,562**, với shop mới **0,478**; sai số trung vị 45,7% / 61,3% giá. Thương hiệu đứng đầu (thương hiệu lớn đắt khoảng 2,3 lần hàng không thương hiệu), sau đó là uy tín shop, nơi gửi, phí ship. Gradient Boosting hơn 0,025 ở CV theo shop, chưa tới ngưỡng 0,03 đặt trước nên giữ OLS; với shop mới, Random Forest và Gradient Boosting không hơn OLS về R². |

## 4. Kết quả chính

| Kết quả | Giá trị | Nguồn |
|---|---|---|
| Ảnh hưởng của nhóm thương hiệu tới log giá (ANOVA) | η² = 0,344 | notebook 03, Tổng kết |
| Ảnh hưởng của nhóm thương hiệu tới log lượt bán | η² = 0,011 | notebook 03, Tổng kết |
| Tương quan giá – lượt bán (Spearman) | ρ = −0,168 toàn bộ, ≈ 0 trong từng đợt | notebook 03, Tổng kết |
| OLS M2c: CV ngẫu nhiên / CV theo shop trên train | R² 0,624 / 0,573 | notebook 05, Tổng kết |
| OLS M2c: test `tap` / test shop mới `tap_shop` | R² **0,562** / **0,478** | notebook 05, Tổng kết |
| Mốc M0 (chỉ dự đoán trung bình) trên test `tap` | R² −0,000 | notebook 05, Tổng kết |
| Cây quyết định (sâu 7): CV theo shop / test `tap` / test `tap_shop` | 0,430 / 0,612 / −0,105 | notebook 06, Tổng kết |
| Gradient Boosting (300 cây): CV theo shop / test `tap` / test `tap_shop` | 0,597 / 0,707 / 0,425 | notebook 06, Tổng kết |
| Tin "đáng xem lại" cho người mua (giá thật / dự đoán ≥ 2 hoặc ≤ 0,5) | 181 + 155 trên 1498 tin | notebook 05, Tổng kết |
| Dashboard Power BI: đối chiếu measure DAX với Python (9 chỉ số × 8 ngữ cảnh lọc) | khớp **72/72** (chạy lại 15/12 trên dữ liệu 1498 dòng) | `dashboard/ket_qua_doi_chieu.csv` |

## 4b. Dashboard Power BI và workbook Excel

| Sản phẩm | File | Ghi chú |
|---|---|---|
| Dashboard 3 trang: Thị trường, Yếu tố đi cùng giá, Giá có hợp lý không | `dashboard/DS111_Lazada_TaiNghe.pbix` (bản nộp); `dashboard/DS111_Lazada_TaiNghe.pbix.pbip` (project, sửa được bằng văn bản) | thiết kế, DAX, cách dựng: `dashboard/THIET_KE_DASHBOARD.md`; ảnh: `bao_cao/hinh/dashboard_trang1–3.png` |
| Dữ liệu cho dashboard (hình sao: 1 Fact, 8 Dim, 4 bảng kết quả) | `dashboard/du_lieu/*.csv` | tạo bằng `python src/xuat_power_bi.py` (tự kiểm tra khóa) |
| Đối chiếu số | `dashboard/ket_qua_doi_chieu.csv` | `python tools/doi_chieu_power_bi.py` khi Power BI đang mở dashboard |
| Workbook 18 sheet (từ điển, chất lượng, nhật ký làm sạch, kiểm định, mô hình, mẫu đối chiếu thô/sạch, Bonferroni, khoảng tin cậy tương quan, sai số theo nhóm, dự đoán tin mới, đối chiếu Power BI) | `bao_cao/Workbook_DS111_Lazada.xlsx` | tạo bằng `python tools/tao_workbook.py`; mọi ô là giá trị, không có công thức |

## 5. Cách chạy

Môi trường: **Python 3.13** (bản 3.14 chưa cài được seaborn). Các lệnh chạy ở thư mục gốc repo (riêng notebook chạy trong `notebooks/`).

```
python -m pip install -r requirements.txt
python -m pip install openpyxl          # chỉ cần cho tools/tao_workbook.py
```

1. Chạy notebook theo thứ tự `01 → 02 → 03 → 04 → 05 → 06` (phải chạy 05 trước 06, vì 06 đọc công thức M2c do 05 lưu trong `Model/`):
   ```
   cd notebooks
   python -m jupyter nbconvert --to notebook --execute --inplace 01_lam_sach_du_lieu.ipynb
   ```
   Có thể thay notebook 04 bằng `python src/tao_abt.py` (ra bảng đặc trưng giống hệt notebook 04).
2. Bảng mô tả 16 cột và hình quy trình: `python tools/bang_mo_ta_du_lieu.py`, `python tools/ve_hinh_quy_trinh.py`.
3. Dữ liệu cho dashboard: `python src/xuat_power_bi.py` (ghi `dashboard/du_lieu/`, tự kiểm tra khóa).
4. Workbook: `python tools/tao_workbook.py` (ghi `bao_cao/Workbook_DS111_Lazada.xlsx`).
5. Dashboard: mở `dashboard/DS111_Lazada_TaiNghe.pbix` bằng Power BI Desktop, bấm **Refresh**; khi dashboard đang mở, chạy `python tools/doi_chieu_power_bi.py` để đối chiếu số.
6. Phân tích bổ sung: notebook `07_bo_sung_sai_so_va_bonferroni.ipynb` (sai số theo nhóm giá, Bonferroni/Holm cho 10 ANOVA, khoảng tin cậy tương quan).
7. Demo dự đoán giá cho tin đăng mới: notebook `08_demo_tin_moi.ipynb` đọc 10 tin cào ngày 19–20/12 (`data/tin_moi/tin_moi_raw.json`), làm sạch và dự đoán bằng OLS M2c qua `tools/du_doan_tin_moi.py`, ghi `data/tin_moi/ket_qua_tin_moi.csv`. Ô mở Power BI (`os.startfile`) chỉ chạy khi demo, không chạy bằng "Run All".

Kiểm tra tình trạng notebook, dữ liệu và checklist nộp bài: `python tools/kiem_tra_tien_do.py`.

## 6. Cấu trúc thư mục

```
DoAn_DS111/
├─ README.md                  ← file này
├─ CHECKLIST.md               ← việc còn lại, người làm, hạn
├─ PIPELINE_DO_AN.md          ← kế hoạch GĐ0–GĐ8, quy tắc kỹ thuật
├─ PHAN_CONG_CONG_VIEC.md     ← phân công, trạng thái
├─ TIEN_DO.md                 ← nhật ký theo ngày
├─ KICH_BAN_PHAN_TICH.md      ← kịch bản phân tích có mã
├─ GOP_Y_NOTEBOOK_04.md       ← góp ý cho notebook 04
├─ NOTE DATASET.txt           ← ghi chú yêu cầu đồ án
├─ requirements.txt
├─ scraper/                   ← code cào dữ liệu, log, README mô tả cách cào
├─ data/
│  ├─ raw/                    ← dữ liệu thô, từ điển dữ liệu, trang chi tiết (details_dom/)
│  ├─ clean/                  ← tập sạch, kết quả dự đoán
│  └─ data_model/             ← bảng đặc trưng (ABT), từ điển đặc trưng
├─ notebooks/                 ← 01 làm sạch, 02 EDA, 03 tương quan + ANOVA, 04 đặc trưng, 05 mô hình, 06 so sánh mô hình
├─ src/                       ← dac_trung.py, mo_hinh_gia.py (lớp OOP), tao_abt.py, xuat_power_bi.py
├─ Model/                     ← mô hình M2c dùng thật (JSON), trọng số, so sánh 3 mô hình
├─ models/                    ← kho công thức, mô hình đã lưu (JSON), bảng thí nghiệm
├─ dashboard/
│  ├─ DS111_Lazada_TaiNghe.pbix          ← bản nộp
│  ├─ DS111_Lazada_TaiNghe.pbix.pbip     ← project (kèm thư mục .Report, .SemanticModel)
│  ├─ du_lieu/                ← 1 Fact, 8 Dim, 4 bảng Ref (CSV)
│  ├─ doi_chieu_so_lieu.csv, ket_qua_doi_chieu.csv   ← số đúng từ Python và kết quả đối chiếu
│  ├─ theme_ds111.json, THIET_KE_DASHBOARD.md
│  └─ _sao_luu_*              ← bản sao lưu khi dựng
├─ bao_cao/
│  ├─ noi_dung/               ← bản nháp từng mục báo cáo (Markdown)
│  ├─ hinh/                   ← hình quy trình, 12 hình từ notebook, 3 ảnh dashboard
│  ├─ bang/                   ← bảng notebook 01, 03 xuất ra (cho workbook)
│  ├─ so_lieu/                ← bảng mô tả 16 cột cốt lõi
│  └─ Workbook_DS111_Lazada.xlsx
├─ docs/                      ← kế hoạch báo cáo/slide, hỏi–đáp, slide và kịch bản demo, tài liệu họp, hướng dẫn
└─ tools/                     ← kiểm tra tiến độ, bảng mô tả, hình quy trình, tạo workbook, dựng/đối chiếu dashboard
```

### Hình cho báo cáo (`bao_cao/hinh/`)

Các hình từ notebook được lưu tự động khi chạy notebook (hàm `luu_hinh` ở ô đầu mỗi notebook). Hình quy trình `hinh_00_quy_trinh.png` vẽ bằng `tools/ve_hinh_quy_trinh.py`; ảnh `dashboard_trang1–3.png` chụp từ Power BI.

| File | Nội dung | Notebook |
|---|---|---|
| `hinh_01_phan_bo_gia_luot_ban_danh_gia.png` | Phân bố giá, lượt bán, số đánh giá | 02, mục 2.1 |
| `hinh_02_tap_trung_doanh_so.png` | Mức tập trung doanh số (Q6) | 02, mục 2.3 |
| `hinh_03_gia_va_luot_ban.png` | Giá và lượt bán (Q1) | 02, mục 3.1 |
| `hinh_04_so_sanh_nhom_thuong_hieu.png` | So sánh ba nhóm thương hiệu (Q2) | 02, mục 3.2 |
| `hinh_05_diem_sao_theo_so_danh_gia.png` | Điểm sao theo số đánh giá (Q3) | 02, mục 3.3 |
| `hinh_06_khai_thong_tin_va_luot_ban.png` | Mức khai thông tin và lượt bán (Q5) | 02, mục 4.1 |
| `hinh_07_heatmap_pearson_spearman_kendall.png` | Ba ma trận tương quan | 03, A.2 |
| `hinh_08_ket_qua_10_anova.png` | Kết quả 10 ANOVA một yếu tố (−log10 p-value, ngưỡng 0,05) | 03, B |
| `hinh_09_tuong_tac_thuong_hieu_lazmall.png` | Tương tác thương hiệu × LazMall với giá | 03, C.2 |
| `hinh_10_he_so_ols_m2c.png` | Hệ số OLS M2c | 05, mục 4.1 |
| `hinh_11_test_gia_that_va_du_doan.png` | Giá thật và giá dự đoán trên test | 05, mục 6 |
| `hinh_12_so_sanh_3_mo_hinh_cv.png` | So sánh 3 kiểu mô hình bằng CV | 06, mục 5 |

## 7. Nhóm và phân công

Nhóm 30, lớp DS111.R11, ngành Khoa học máy tính (KHMT). Chi tiết việc và hạn: `CHECKLIST.md` (mục "Phân công") và `PHAN_CONG_CONG_VIEC.md`.

| Họ tên | MSSV | Phần đã làm | Phần báo cáo, slide (GĐ7–GĐ8) |
|---|---|---|---|
| Đào Xuân Minh Trí | 24521826 | làm sạch, EDA (27/11); notebook 04 bổ sung, 05, 06 bản đầu; README, công cụ kiểm tra; **dashboard Power BI** | báo cáo mục 5.4; slide dashboard; kịch bản demo; gom thông tin nhóm; xuất PDF, merge lên `main` |
| Lê Minh Huy | 24520667 | cào dữ liệu (scraper), chạy lại notebook 01–03, notebook 04 | báo cáo mục 1, 2, 4; hình quy trình; rà workbook sheet dữ liệu; slide dữ liệu + EDA, **gộp slide**; kiểm tra tên file nộp |
| Phan Minh Trí | 24521843 | ANOVA (notebook 03), cải tiến mô hình (notebook 05, 06) | báo cáo mục 3, 5.1–5.3, 6; **khuyến nghị cho người mua**; rà workbook sheet mô hình; slide kiểm định + mô hình (gộp hỏi–đáp và I1, I2 do Trí Đào làm thay) |

## 8. Tài liệu liên quan

- [`PIPELINE_DO_AN.md`](PIPELINE_DO_AN.md): pipeline, lộ trình, trạng thái từng giai đoạn.
- [`TIEN_DO.md`](TIEN_DO.md): nhật ký công việc theo ngày.
- [`scraper/README.md`](scraper/README.md): cách thu thập dữ liệu.
- [`dashboard/THIET_KE_DASHBOARD.md`](dashboard/THIET_KE_DASHBOARD.md): thiết kế dashboard, DAX, cách đối chiếu số.
