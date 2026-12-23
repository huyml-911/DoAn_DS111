# Kịch bản phân tích – Đồ án DS111 (tai nghe Bluetooth trên Lazada)

Mục đích: ghi rõ **nhóm sẽ làm gì, theo thứ tự nào, vì sao, ra kết quả gì** ở từng giai đoạn, để người đọc (và thầy khi vấn đáp) thấy được toàn bộ quá trình. Đi kèm `PIPELINE_DO_AN.md` (giai đoạn) và `PHAN_CONG_CONG_VIEC.md` (ai làm, lịch).

Hiện mới có dữ liệu (`data/raw/lazada_tai_nghe_1500.csv`, 1550 dòng × 73 cột): chỉ kịch bản thu thập (KB-T) đã xong, các kịch bản còn lại là **kế hoạch**. Khi làm xong một kịch bản, người phụ trách cập nhật trạng thái và ghi phát hiện/kết quả vào notebook tương ứng.

Mỗi kịch bản viết theo khung: **Câu hỏi → Biến dùng → Kỹ thuật → Đầu ra (bảng/biểu đồ) → Phát hiện → Chuyển sang bước sau**.

**Quy ước:** mã kịch bản KB-T thu thập, KB-L hiểu dữ liệu và làm sạch, KB-E EDA, KB-K kiểm định, KB-M mô hình, KB-D dashboard. Đặt mã kịch bản ở tiêu đề mục tương ứng trong notebook.

## Danh mục kịch bản

| Mã | Kịch bản | Nơi thực hiện | Phụ trách | Trạng thái |
|---|---|---|---|---|
| KB-T1 → T4 | Thu thập 1550 sản phẩm (mục 1) | `scraper/`, `data/raw/` | – | ✅ |
| KB-L1 | Hiểu dữ liệu thô, đánh giá chất lượng, từ điển dữ liệu (mục 2) | notebook 01 mục 0 | TV1 | ⬜ |
| KB-L2 → L7 | Làm sạch, tạo đặc trưng, đánh giá lại chất lượng (mục 2) | notebook 01 | TV1 | ⬜ |
| KB-E1 → E7 | EDA: phân bố, tập trung doanh số, các câu hỏi Q1–Q5 (mục 3) | notebook 02 | TV3 | ⬜ |
| KB-E8 | EDA: giá phụ thuộc vào gì (chuẩn bị biến cho mô hình) | notebook 02 | TV2 | ⬜ |
| KB-K1 → K5 | Tương quan 3 hệ số, ANOVA 1 và 2 yếu tố, Tukey (mục 4) | notebook 03 | TV1 | ✅ 05/12 |
| KB-M0 → M5 | Mô hình: mốc → cơ sở → đầy đủ → tương tác → hộp đen kiểm chứng → chọn cuối (mục 5) | `src/mo_hinh_gia.py`, notebook 05 | TV2 | ✅ |
| KB-M6 | So sánh 3 kiểu mô hình: hồi quy, cây quyết định, Gradient Boosting (cùng biến, chọn tham số bằng CV theo shop) | notebook 06 | TV2 | ✅ |
| KB-D1 → D2 | Dashboard 2 trang (mục 6) | `dashboard/` | TV3 | ⬜ |

---

## 0. Kịch bản tổng (câu chuyện của đồ án)

> Một người bán mới muốn bán tai nghe Bluetooth trên Lazada. **Nên đặt giá bao nhiêu, và yếu tố nào giúp bán được hàng?**

```
Thu thập (1550 sản phẩm thật từ Lazada)                         ✅
  → Hiểu dữ liệu, làm sạch, đánh giá chất lượng
  → EDA: thị trường trông như thế nào? (mô tả)
  → Kiểm định: yếu tố nào thật sự liên quan tới giá / lượt bán? (chẩn đoán)
  → Mô hình giải thích được: ước tính giá từ đặc điểm sản phẩm (dự đoán)
  → Hộp đen kiểm chứng: mô hình đơn giản có bỏ sót nhiều không?
  → Dashboard + khuyến nghị cho người bán / người mua (đề xuất)
```

---

## 1. Kịch bản thu thập (GĐ1) – ✅ đã xong

| Mã | Việc | Công cụ | Kết quả |
|---|---|---|---|
| KB-T1 | Khảo sát trang tìm kiếm, tìm nguồn JSON | `requests` | 40 sản phẩm/trang |
| KB-T2 | Lấy danh sách theo 5 từ khóa × nhiều trang | Python + trình duyệt | 1550 sản phẩm, 0 trùng |
| KB-T3 | Lấy trang chi tiết (shop, thông số, đánh giá) | Agent AI đọc giao diện trong Chrome, nghỉ 8–20 s/sản phẩm, gặp captcha thì dừng | 1396/1550 dòng đủ chi tiết |
| KB-T4 | Gộp, chuẩn hóa | `gop_du_lieu_1500.py` | `data/raw/lazada_tai_nghe_1500.csv` (1550 × 73) |

Minh chứng: `scraper/README.md`, log, `data/raw/details_dom/`.

---

## 2. Kịch bản hiểu dữ liệu và làm sạch (GĐ2–3) – TV1

| Mã | Câu hỏi | Kỹ thuật (Bài 01, 02, 04, TH 01) | Đầu ra |
|---|---|---|---|
| KB-L1 | Dữ liệu thô "khỏe" tới đâu? | `shape`, `info()`, phân loại biến, tỉ lệ thiếu, giá trị bất thường; 6 tiêu chí chất lượng | bảng chất lượng **trước** làm sạch, từ điển dữ liệu |
| KB-L2 | Hàng nào không phải tai nghe? | lọc theo danh mục / từ khóa tên | số dòng bị loại + lý do |
| KB-L3 | Thiếu dữ liệu xử lý thế nào? | chuẩn hóa về NaN, **cờ khuyết** `has_*`, không điền bừa | bảng thiếu trước/sau |
| KB-L4 | Giá trị vô lý? | IQR + hiểu domain (ví dụ giờ pin) | số giá trị bị đặt NaN, quy tắc đã dùng |
| KB-L5 | Biến phân loại lộn xộn? | `replace` với dict: thương hiệu, nơi gửi, chống nước, loại tai nghe | các cột nhóm mới |
| KB-L6 | Biến lệch phải? | log giá, lượt bán, số đánh giá | histogram trước/sau log |
| KB-L7 | Sau làm sạch tốt hơn chưa? | đánh giá lại 6 tiêu chí | bảng chất lượng **sau** làm sạch |

**Bàn giao ①:** `data/clean/lazada_tai_nghe_clean.csv`.

---

## 3. Kịch bản EDA (GĐ4) – TV3 (KB-E8: TV2)

Thứ tự Bài 04: **đơn biến → hai biến → nhiều biến → tổng hợp phát hiện**. Mỗi câu hỏi phải kết thúc bằng **một phát hiện có số liệu** (ghi vào notebook khi làm xong).

| Mã | Câu hỏi | Biến | Kỹ thuật / biểu đồ |
|---|---|---|---|
| KB-E1 | Giá, lượt bán, % giảm phân bố thế nào? | giá, lượt bán, % giảm | mean/median, IQR, skew, kurtosis; histogram + KDE, boxplot |
| KB-E2 | Doanh số tập trung hay phân tán? | lượt bán, shop | tỉ lệ cộng dồn / đường Lorenz |
| KB-E3 (Q1) | Rẻ hơn có bán chạy hơn? | log giá × log lượt bán | scatter, boxplot theo khoảng giá, Spearman |
| KB-E4 (Q2) | Có thương hiệu / không thương hiệu / LazMall khác nhau ra sao? | nhóm thương hiệu, LazMall | boxplot theo nhóm, groupby |
| KB-E5 (Q3) | Điểm sao có đáng tin? | điểm sao × số đánh giá | scatter, tỉ lệ 5,0 sao theo nhóm số đánh giá |
| KB-E6 (Q4) | Giảm sâu có bán chạy hơn? | % giảm × lượt bán | boxplot theo nhóm % giảm |
| KB-E7 (Q5) | Khai đủ thông tin (pin, chống nước, bảo hành…) có bán tốt hơn? | mức khai thông tin × lượt bán | boxplot, bảng trung vị |
| KB-E8 | **Giá phụ thuộc vào gì?** (chuẩn bị cho mô hình) | log giá × thương hiệu, loại tai nghe, Bluetooth, pin, chống nước, LazMall, nơi gửi, bảo hành, số biến thể | boxplot/scatter từng biến với log giá; ma trận phân tán |

**Bàn giao ②** (mục "Tổng hợp cho mô hình" cuối notebook 02): bảng *biến → nên dùng / bỏ → lý do* (liên quan tới giá, thiếu bao nhiêu %, có cần log, có ngoại lai), cộng danh sách giả thuyết chuyển sang kiểm định.

---

## 4. Kịch bản kiểm định (GĐ5) – TV1

| Mã | Câu hỏi | Kỹ thuật | Đầu ra |
|---|---|---|---|
| KB-K1 | Biến định lượng nào tương quan với giá / lượt bán? | **Pearson, Spearman, Kendall** (`pearsonr`, `spearmanr`, `kendalltau`), 3 heatmap | bảng hệ số + p-value |
| KB-K2 | Vì sao các hệ số khác nhau? | so sánh khi có ngoại lệ / quan hệ không tuyến tính | ví dụ giải thích |
| KB-K3 | Nhóm phân loại nào khác nhau về giá? | **ANOVA 1 yếu tố** tự tách nhóm, `stats.f_oneway`, so p với 0,05; η² | bảng F, p, η² |
| KB-K4 | Nhóm nào khác nhóm nào? | Tukey HSD | bảng cặp nhóm |
| KB-K5 | Hai yếu tố có tương tác? | ANOVA 2 yếu tố (ví dụ giá ~ thương hiệu × LazMall) | bảng ANOVA 2 chiều |

**Bàn giao ③** (mục "Tổng hợp cho mô hình" cuối notebook 03): danh sách biến liên quan **có ý nghĩa thống kê** với giá, kèm độ mạnh (|ρ|, η²).

**★ Họp chốt danh sách biến:** từ ② + ③ chốt biến đầu vào cho mô hình, ghi vào đầu notebook 04.

---

## 5. Kịch bản mô hình (GĐ6) – TV2

### 5.1 Yêu cầu của thầy và cách đáp ứng

| Yêu cầu | Cách làm |
|---|---|
| Thuật toán **truyền thống cơ bản, giải thích được** | Hồi quy tuyến tính OLS (statsmodels) trên log giá, từ 1 biến → đa biến → có tương tác. Hệ số b đọc thành "giá thay đổi khoảng (e^b − 1)·100 % khi biến tăng 1 đơn vị / thuộc nhóm này thay vì nhóm tham chiếu" |
| **Hộp đen để kiểm chứng** | Random Forest trên **đúng các biến** của cùng công thức, chỉ để so sánh: nếu không hơn OLS nhiều → OLS đủ tốt; so thứ hạng biến quan trọng (|t| của OLS vs permutation importance) để kiểm tra OLS không bỏ sót biến hay quan hệ phi tuyến |
| Mô hình **dựa trên biến**, quản lý **công thức, mẫu, biến** | Mỗi mô hình là một công thức (ví dụ `np.log(price) ~ C(brand_group) + bluetooth_version_num + ...`) với các biến khai báo rõ (tên, loại, biến đổi, nhóm tham chiếu, xử lý thiếu) |
| **Linh hoạt theo số biến** | Lớp công thức nhận danh sách biến bất kỳ; thêm/bớt biến không phải sửa code |
| **Lưu công thức kiểu serialize** | Công thức, hệ số, chỉ số đánh giá, dữ liệu dùng, ngày huấn luyện lưu ra JSON đọc được bằng mắt; tải lại để dự đoán |
| **Lập trình hướng đối tượng** | các lớp nhỏ, mỗi lớp một vai trò (5.2) |

Hộp đen chỉ là công cụ kiểm chứng; mô hình nâng cao thuộc đồ án CS114, không đưa vào DS111.

### 5.2 Thiết kế lớp (`src/mo_hinh_gia.py`)

```
BienSo             1 biến đầu vào: tên, loại (so/phan_loai), biến đổi (none/log1p/chuan_hoa/onehot),
                   nhóm tham chiếu, xử lý thiếu (bo_dong/trung_vi), mô tả; to_dict/from_dict
MauCongThuc        1 công thức: biến mục tiêu (log giá) + danh sách BienSo (số lượng tùy ý) + tương tác,
                   tên, người tạo, ngày, phiên bản; sinh chuỗi công thức kiểu patsy; to_json/from_json
KhoCongThuc        them / lay / liet_ke / xoa; trùng tên → tự tăng phiên bản; lưu/tải models/kho_cong_thuc.json
MoHinhGia (trừu tượng)  huan_luyen(df), du_doan(df), danh_gia(test, train) → R², R² hiệu chỉnh,
                   RMSE/MAE/MAPE trên giá gốc, R² k-fold CV; luu/tai; mỗi lần đánh giá ghi models/bang_thi_nghiem.csv
  ├─ HoiQuyTuyenTinh   MÔ HÌNH CHÍNH – OLS: bảng hệ số (p-value, khoảng tin cậy, % thay đổi giá),
  │                    diễn giải bằng lời, phương trình, VIF, kiểm tra phần dư (Jarque-Bera, Breusch-Pagan)
  └─ HopDen            KIỂM CHỨNG – Random Forest trên cùng các biến; permutation importance
KiemChungHopDen    chạy OLS và hộp đen trên cùng công thức, cùng train/test → bảng so sánh chỉ số,
                   bảng thứ hạng biến, kết luận
```

### 5.3 Trình tự kịch bản mô hình (mỗi công thức là 1 mục trong kho, mỗi lần chạy là 1 dòng bảng thí nghiệm)

| Mã | Công thức | Mục đích |
|---|---|---|
| KB-M0 | log giá ~ 1 | mốc so sánh (dự đoán bằng trung bình) |
| KB-M1 | log giá ~ 1–2 biến mạnh nhất theo kiểm định | mô hình cơ sở |
| KB-M2 | toàn bộ biến đã chốt ở ★ | mô hình đầy đủ |
| KB-M3 | M2 + tương tác có cơ sở (ví dụ từ ANOVA 2 yếu tố) | kiểm tra tương tác |
| KB-M4 | Random Forest trên cùng biến M2 | **hộp đen kiểm chứng** |
| KB-M5 | chọn công thức cuối, huấn luyện lại toàn bộ, lưu JSON, dự đoán thử | mô hình dùng cho dashboard |

### 5.4 Đánh giá và chọn mô hình
- R² (thang log), R² hiệu chỉnh, RMSE/MAE/MAPE trên giá gốc; distribution plot thực tế vs dự đoán; R² cross-validation.
- Chọn mô hình: cross-validation cao, chênh train–test nhỏ, **ít biến nhất** đạt mức đó (dễ giải thích).
- Diễn giải từng hệ số có ý nghĩa bằng lời.
- Kiểm tra giả định: VIF (đa cộng tuyến), phần dư chuẩn, phương sai đồng nhất; nếu vi phạm thì ghi vào hạn chế.
- Nếu hộp đen hơn rõ rệt: thử biến đổi/tương tác cho các biến hộp đen coi trọng, lưu thành phiên bản công thức mới.

**Bàn giao ④:** `data/clean/ket_qua_du_doan.csv` + file JSON công thức → dashboard trang 2.

---

## 6. Kịch bản dashboard (GĐ7) – TV3

| Mã | Trang | Câu hỏi người xem | Thành phần |
|---|---|---|---|
| KB-D1 | Tổng quan thị trường | Thị trường trông thế nào? Bán chạy nhờ đâu? | KPI (số sản phẩm, giá trung vị, lượt bán trung vị, % LazMall, độ tập trung doanh số); phân bố giá; lượt bán theo nhóm thương hiệu; giá vs lượt bán; slicer loại / thương hiệu / LazMall / khoảng giá |
| KB-D2 | Yếu tố ảnh hưởng và dự đoán | Giá phụ thuộc vào gì? Một mẫu tai nghe nên bán bao nhiêu? | heatmap tương quan, hệ số mô hình (biến làm tăng/giảm giá), thực tế vs dự đoán, bảng tra giá dự đoán |

Chuẩn bị câu "thiết kế theo kỹ thuật nào": Goal–Metric–Key Result; bố cục chữ Z, KPI trên cùng, từ tổng quan tới chi tiết; mỗi biểu đồ trả lời 1 câu hỏi; ít màu, thống nhất với notebook; công cụ Power BI (Power Query, DAX, Python visual), chỗ có dùng AI hỗ trợ.

---

## 7. Cách thể hiện "nhóm đã làm gì"

- **Đầu mỗi notebook:** ô Markdown ghi mục tiêu, dữ liệu vào, đầu ra, người phụ trách, mã kịch bản, câu hỏi sẽ trả lời.
- **Cuối mỗi notebook:** mục "Tổng hợp" (phát hiện có số liệu) + "Bàn giao" (chuyển sang bước sau).
- **Kho công thức** `models/kho_cong_thuc.json`, **bảng thí nghiệm** `models/bang_thi_nghiem.csv` (tự ghi mỗi lần chạy), file mô hình JSON trong `models/`.
- **Nhật ký thu thập:** `scraper/README.md`, log, JSON thô.
- **Bảng danh mục kịch bản** ở đầu file này: cập nhật trạng thái khi làm xong.
- **Báo cáo:** mỗi chương mở đầu bằng câu hỏi, kết thúc bằng phát hiện/quyết định; chương cuối nối phát hiện → khuyến nghị.
- **Lịch sử Git:** mỗi người commit trên nhánh của mình, pull request có mô tả ngắn → thấy rõ ai làm phần nào.
