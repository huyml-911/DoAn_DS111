# Pipeline đồ án DS111 – Phân tích dữ liệu tai nghe Bluetooth trên Lazada

Cập nhật: 05/12/2026 (gộp bản 27/11 của nhóm với bản phân công 26/11). Căn cứ: slide Bài 01–05, Bài giảng TH 01 và ghi chú yêu cầu của thầy (`NOTE DATASET.txt`).
Phân công: `PHAN_CONG_CONG_VIEC.md` · Kịch bản có mã: `KICH_BAN_PHAN_TICH.md`.

Ký hiệu: ✅ xong · 🟡 đã làm một phần / cần cập nhật · ⬜ chưa làm

> **Hiện tại (05/12):** GĐ1–GĐ5 đã xong trên raw đã sửa ngày 29/11 (1550 dòng → tập sạch **1499 dòng**). Notebook 03 lấy bản của Trí (nhánh `Tri/Eda-anova`) chạy lại trên tập mới. Notebook 04 cần chạy lại.
> Các file nháp cũ trên bộ 444 chỉ để tham khảo.

---

## 1. Sơ đồ tổng thể

Pipeline theo quy trình **CRISP-DM** (Bài 01) và chuỗi **Data → Insight → Decision** (Bài 01, Bài 05):

```
[GĐ0] Đặt vấn đề (Business Understanding)                Bài 01
   ↓
[GĐ1] Thu thập dữ liệu: Web Scraping  ✅                  Bài 01
   ↓
[GĐ2] Hiểu dữ liệu + đánh giá chất lượng                  Bài 01, Bài 04
   ↓
[GĐ3] Làm sạch, tạo và biến đổi đặc trưng (ABT)           Bài 02, TH 01
   ↓
[GĐ4] EDA ─────────────┐ (song song)                      Bài 04, Bài 03
[GĐ5] Kiểm định ───────┘ tương quan 3 hệ số, ANOVA        Bài 04
   ↓
     ★ Họp chốt danh sách biến cho mô hình
   ↓
[GĐ6] Mô hình dự đoán giá: OLS giải thích được            Bài 05, Bài 02
      + hộp đen kiểm chứng
   ↓
[GĐ7] Dashboard                                           Bài 03
   ↓
[GĐ8] Báo cáo, khuyến nghị, vấn đáp                       Bài 01, NOTE
```

## 2. Bảng tình trạng

| GĐ | Nội dung | Đầu ra | Phụ trách | Trạng thái |
|---|---|---|---|---|
| 0 | Đặt vấn đề, câu hỏi phân tích | báo cáo mục 1; câu hỏi Q1–Q8 trong notebook 02 | TV1 | 🟡 có câu hỏi, chưa viết mục đặt vấn đề |
| 1 | Thu thập dữ liệu Lazada | `data/raw/lazada_tai_nghe_1500.csv` (1550 × 80, sửa 29/11), `scraper/` | – | ✅ |
| 2 | Hiểu dữ liệu, đánh giá chất lượng | Phần A + mục B.13–B.14 notebook 01, từ điển dữ liệu | TV1 | ✅ 05/12 |
| 3 | Làm sạch, đặc trưng | `notebooks/01_lam_sach_du_lieu.ipynb`, `data/clean/lazada_tai_nghe_clean.csv` (1499 × 66) | TV1 | ✅ 05/12 |
| 4 | EDA | `notebooks/02_eda.ipynb`: 8 câu hỏi, 9 phát hiện, kiểm tra độ vững | TV3 (+ TV2 phần giá) | ✅ 05/12 |
| 5 | Tương quan + ANOVA | `notebooks/03_tuong_quan_anova.ipynb`: 3 hệ số, 10 ANOVA + Tukey, 2 ANOVA 2 yếu tố, độ vững, bàn giao ③ | TV1 | ✅ 05/12 |
| 6 | Mô hình dự đoán giá | `src/mo_hinh_gia.py`, `notebooks/04_mo_hinh.ipynb`, `models/` | TV2 | 🟡 có khung OOP |
| 7 | Dashboard | `dashboard/lazada_tai_nghe.pbix` | TV3 | ⬜ |
| 8 | Báo cáo, slide, vấn đáp | `bao_cao/` | cả nhóm (TV1 ghép) | ⬜ |

---

## 3. Chi tiết từng giai đoạn

### GĐ0. Đặt vấn đề (Bài 01: kịch bản phân tích, CRISP-DM bước 1) – ⬜
- Phát biểu vấn đề kinh doanh: *"Người bán mới muốn bán tai nghe Bluetooth trên Lazada: nên đặt giá bao nhiêu, và yếu tố nào giúp bán được hàng?"*
- Chuyển thành bài toán phân tích: dự đoán gì (log giá), cần insight gì (yếu tố ảnh hưởng tới giá và lượt bán), dữ liệu nào (thẻ sản phẩm + trang chi tiết Lazada).
- Ghi rõ 4 loại phân tích: **mô tả** (EDA), **chẩn đoán** (tương quan, ANOVA), **dự đoán** (hồi quy giá), **đề xuất** (khuyến nghị).
- Lý do dùng 1550 dòng (vượt mức 200–500 thầy gợi ý): mô hình cần nhiều mẫu hơn, các nhóm trong ANOVA đủ lớn.

### GĐ1. Thu thập dữ liệu (Bài 01: Web Scraping & Crawling) – ✅
| Việc | Kỹ thuật / công cụ |
|---|---|
| Danh sách sản phẩm theo trang tìm kiếm (5 từ khóa) | Python `requests` / Playwright đọc JSON trang tìm kiếm |
| Trang chi tiết (thông số, shop, bảo hành, đánh giá) | Agent AI đọc giao diện trong trình duyệt thật (Claude in Chrome), nghỉ 8–20 s/sản phẩm |
| Gộp, chuẩn hóa | `merge_dom_details.py`, `hoan_thien_du_lieu.py`, `gop_du_lieu_1500.py` |

- Kết quả: 1550 dòng × 80 cột (sau khi sửa bằng `scraper/sua_loi_dot2.py` ngày 28–29/11), 1513 dòng có trang chi tiết (33 timeout + 4 chỉ xem trên app). Tập phân tích: bỏ 13 tin lặp và 1 linh kiện → 1499 dòng.
- Minh chứng: `scraper/README.md`, log, JSON thô trong `data/raw/details_dom/`.
- Vấn đáp: vì sao Playwright bị captcha, vì sao chạy chậm và dừng khi gặp captcha (tôn trọng máy chủ, không vượt chống bot).

### GĐ2. Hiểu dữ liệu, đánh giá chất lượng (Bài 01, Bài 04) – ✅
- `shape`, `dtypes`, `info()`, phân loại biến định lượng / định tính, tỉ lệ thiếu, giá trị bất thường.
- Đánh giá 6 tiêu chí: Đầy đủ, Duy nhất, Hợp lệ, Nhất quán, Chính xác, Kịp thời.
- Lưu ý sẵn có: `data/raw/LUU_Y_PHAN_TICH.md` (cột trống, ngoại lai giờ pin, hai nguồn chi tiết…).
- Đầu ra: Phần A + mục B.13–B.14 notebook 01, `data/raw/data_dictionary_lazada.csv` cho bộ 1550.

### GĐ3. Làm sạch và chuẩn bị đặc trưng (Bài 02, TH 01) – ✅
| Kỹ thuật Bài 02 | Áp dụng trong notebook 01 |
|---|---|
| Chuẩn hóa giá trị khuyết về NaN | chuỗi rỗng, "-", "Không"… |
| Xử lý khuyết, không điền bừa | **cờ khuyết** `has_*`, giữ NaN cho thông số thiếu nhiều |
| Xóa cột vô ích | cột hằng (`is_sponsored`), cột ID, cột trống (`chat_response_rate`) |
| Định dạng dữ liệu (`replace` với dict) | chống nước, nơi gửi, thương hiệu, loại tai nghe |
| Tạo đặc trưng mới | nhóm thương hiệu, nhóm nơi gửi, nhóm loại tai nghe, mức khai thông tin |
| Biến đổi log giảm lệch phải | giá, lượt bán, số đánh giá |
| Ngoại lệ theo IQR + hiểu domain | giờ pin, giá |
| Lọc hàng không phải tai nghe | theo danh mục / từ khóa tên |

Mã hóa (one-hot) và chuẩn hóa chỉ cần khi đưa vào mô hình (GĐ6). Đầu ra: **bàn giao ①** `data/clean/lazada_tai_nghe_clean.csv`.

### GĐ4. EDA (Bài 04, biểu đồ theo Bài 03) – ✅
- Đơn biến: mean/median/mode, IQR, phương sai, skew, kurtosis; histogram + KDE, boxplot, violin, countplot.
- Hai biến: scatter, boxplot theo nhóm, groupby.
- Nhiều biến: giá × thương hiệu × lượt bán, ma trận phân tán.
- **9 phát hiện có số liệu** trên tập 1499 dòng (đúng yêu cầu "phải có phát hiện khi trình bày thăm dò"). Ví dụ:
  - giá không quyết định lượt bán (Spearman −0,13; chiều âm chỉ có ở đợt 2), sản phẩm dưới khoảng 223 nghìn bán tốt hơn;
  - thương hiệu lớn đắt khoảng 3,2 lần nhưng lượt bán trung vị thấp nhất;
  - với thương hiệu lớn, LazMall bán gấp khoảng 2,4 lần shop thường cùng giá;
  - 76% sản phẩm có 1–9 đánh giá đạt 5,0 sao;
  - top 10% sản phẩm chiếm 82,5% lượt bán; một shop có 278 sản phẩm (18,5% mẫu) nhưng chỉ đứng thứ 16 về lượt bán;
  - khai đủ thông số đi kèm bán tốt hơn ở hàng không/ít thương hiệu, nhưng chủ yếu ở đợt 1 (không vững).
- Thêm Q7 (tính năng quảng cáo: ANC, AI dịch…), Q8 (hàng mượn tên hãng lớn) và mục **kiểm tra độ vững** theo từng đợt và khi bỏ giá ngoại lai.
- Đầu ra: `notebooks/02_eda.ipynb` (có mục Tổng hợp phát hiện, Giả thuyết cho notebook 03, Hạn chế). Bản cũ 444 dòng còn trong git. Mục "Tổng hợp cho mô hình" = **bàn giao ②**.

### GĐ5. Kiểm định thống kê (Bài 04) – ✅
| Yêu cầu | Cần làm |
|---|---|
| **Pearson, Spearman, Kendall** trên heatmap (không dùng mặc định) | 3 heatmap + bảng hệ số và p-value (`pearsonr`, `spearmanr`, `kendalltau`) |
| Giải thích khi các hệ số khác nhau | ví dụ cặp có ngoại lệ / quan hệ không tuyến tính |
| **ANOVA 1 yếu tố** tự tách nhóm, `stats.f_oneway`, so p với 0,05 | giá ~ nhóm thương hiệu, loại tai nghe, nơi gửi…; η² |
| Tukey HSD | nhóm nào khác nhóm nào |
| ANOVA 2 yếu tố (nếu có thời gian) | ví dụ giá ~ thương hiệu × LazMall |

Đầu ra: notebook 03, mục "Tổng hợp cho mô hình" = **bàn giao ③**.

Kết quả chính (05/12, n = 1499):
- Thương hiệu quyết định giá (η² = 0,342), vững ở cả hai đợt; LazMall đổi chiều theo nhóm thương hiệu (tương tác p < 0,0001).
- Bảo hành – giá hình chữ U (r = +0,21 nhưng ρ = −0,06) → dùng dạng nhóm.
- Mọi yếu tố với lượt bán đều nhỏ (η² ≤ 0,027) và phần lớn **không vững theo đợt** (Phần D).
- Bàn giao ③ đề xuất bỏ trở kháng, tổng bán shop, từ khóa gaming; không dùng % giảm, điểm sao, số đánh giá, lượt bán (rò rỉ). Tùy chọn: Chi-square cho cặp biến phân loại.

### ★ Họp chốt danh sách biến
Từ ② + ③: chốt biến đầu vào, biến đổi (log), cách xử lý thiếu, biến bị loại (rò rỉ: giá gốc, % giảm, lượt bán, số đánh giá).

### GĐ6. Mô hình dự đoán giá (Bài 05) – 🟡

**Hướng làm theo NOTE của thầy:**
- **Mô hình chính, giải thích được:** hồi quy tuyến tính OLS (statsmodels) trên log giá; diễn giải hệ số thành % thay đổi giá (e^b − 1), kèm p-value, khoảng tin cậy, VIF, kiểm tra phần dư.
- **Hộp đen để kiểm chứng:** Random Forest trên đúng các biến của cùng công thức; so chỉ số và thứ hạng biến quan trọng với OLS. Không làm mô hình chính (mô hình nâng cao để cho đồ án CS114).
- **Mô hình dựa trên biến, quản lý công thức:** lớp `BienSo`, `MauCongThuc` (số biến tùy ý, có tương tác), `KhoCongThuc` (lưu JSON, có phiên bản); mô hình lưu ra JSON (serialize); lập trình hướng đối tượng.
- **Bảng thí nghiệm** tự ghi mỗi lần huấn luyện → thấy rõ nhóm đã thử gì.

| Bước | Việc | Kỹ thuật | Bài |
|---|---|---|---|
| 6.1 | Xây khung OOP, thử trên dữ liệu giả (làm trong lúc chờ dữ liệu sạch) | `src/mo_hinh_gia.py` | – |
| 6.2 | Khai báo biến và công thức theo danh sách đã chốt | `BienSo`, `MauCongThuc` | Bài 01 (ABT), Bài 02 |
| 6.3 | Chia dữ liệu cố định | `train_test_split(test_size=0.3, random_state=…)` | Bài 05 |
| 6.4 | Hồi quy mốc → 1 biến → đa biến → có tương tác | OLS, đọc hệ số | Bài 05 |
| 6.5 | Đánh giá | R², MSE/RMSE, MAPE, distribution plot, cross-validation | Bài 05 |
| 6.6 | Kiểm chứng bằng hộp đen | Random Forest, permutation importance | – |
| 6.7 | Chọn mô hình, huấn luyện lại toàn bộ, lưu JSON | "khi đánh giá xong dùng lại tất cả dữ liệu" | Bài 05 |
| 6.8 | Ứng dụng: dự đoán giá cho vài sản phẩm | hàm dự đoán từ mô hình đã lưu | Bài 05 |
| 6.9 | Xử lý khuyết | `SimpleImputer` (trung vị) **bên trong Pipeline**, chỉ học trên train, kèm cờ `has_*` (xem mục 7) | Bài 02, Bài 05 |
| 6.10 | Cập nhật mô hình khi có dữ liệu mới | So sánh bộ 444 dòng và bộ mở rộng; cào lại định kỳ rồi huấn luyện lại | Bài 05 mục 5 |

Đầu ra: `src/mo_hinh_gia.py`, `notebooks/04_mo_hinh.ipynb`, `models/` (kho công thức, bảng thí nghiệm, mô hình), **bàn giao ④** `data/clean/ket_qua_du_doan.csv`.

### GĐ7. Dashboard (Bài 03) – ⬜
1. **Goal – Metric – Key Result** (Bài 03): ví dụ Goal = giúp người bán mới chọn phân khúc giá và cách đăng sản phẩm; Metric = số sản phẩm, giá trung vị, lượt bán trung vị, tỉ lệ LazMall, độ tập trung doanh số; Key Result = vùng giá bán tốt, nhóm có lợi thế, giá ước tính cho một mẫu tai nghe.
2. **Công cụ:** Power BI Desktop (Power Query, DAX, Python visual, AI visuals). Nguồn: `data/clean/lazada_tai_nghe_clean.csv` + `ket_qua_du_doan.csv`.
3. **Bố cục 2 trang:** (1) Tổng quan thị trường: KPI, phân bố giá, lượt bán theo nhóm thương hiệu, giá vs lượt bán, slicer. (2) Yếu tố ảnh hưởng và dự đoán: Key Influencers / Decomposition Tree, heatmap tương quan, hệ số mô hình, thực tế vs dự đoán.
4. **Tương tác:** lọc chéo, drill-down, tooltip.
5. Chuẩn bị câu "thiết kế theo kỹ thuật nào": bố cục chữ Z, KPI trên cùng, mỗi biểu đồ trả lời 1 câu hỏi, ít màu, công cụ và chỗ dùng AI hỗ trợ.

### GĐ8. Báo cáo, khuyến nghị, vấn đáp – ⬜
Khung báo cáo (Data → Insight → Decision):
1. Đặt vấn đề và mục tiêu · 2. Thu thập dữ liệu · 3. Mô tả dữ liệu, chất lượng · 4. Làm sạch · 5. EDA và phát hiện · 6. Kiểm định · 7. Mô hình dự đoán giá · 8. Dashboard và nguyên tắc thiết kế · 9. **Khuyến nghị** (người bán / người mua) · 10. Hạn chế và hướng phát triển.

Theo NOTE: tài liệu đã có trong slide thì không cần trích dẫn.

Chuẩn bị vấn đáp (Google Meet, chia sẻ màn hình), mỗi người tự trả lời được:
- Vì sao dùng cả 3 hệ số tương quan, khi nào Pearson sai lệch?
- Ý nghĩa p-value và F trong ANOVA; vì sao cần Tukey?
- Vì sao log giá? Vì sao bỏ giá gốc, lượt bán, số đánh giá khỏi mô hình (rò rỉ)?
- Vì sao chọn OLS, hộp đen dùng để làm gì, đọc một hệ số thế nào?
- Cách cào dữ liệu, vì sao vượt 500 dòng.

---

## 4. Đối chiếu yêu cầu của thầy (NOTE DATASET.txt)

| Yêu cầu | Trạng thái | Ở đâu |
|---|---|---|
| Dữ liệu tự thu thập bằng script / Agent AI, có cấu trúc | ✅ | `scraper/`, `data/raw/` |
| ≥ 10 (nên ~15) thuộc tính, ~200–500 dòng | ✅ 73 cột, 1550 dòng (cần ghi lý do vượt 500) | `data/raw/` |
| Không dùng một đồ án cho nhiều môn | ⚠️ cần cân nhắc: dữ liệu cũng được dùng ở repo CS114 | |
| EDA phải có phát hiện | ✅ 9 phát hiện | notebook 02 |
| Pearson + Spearman + Kendall trên heatmap | 🟡 | notebook 03 |
| ANOVA 1 yếu tố bằng `stats.f_oneway`, so p với 0,05 (+ 2 yếu tố nếu có thời gian) | 🟡 | notebook 03 |
| Mô hình truyền thống giải thích được + hộp đen kiểm chứng, OOP, lưu công thức, linh hoạt số biến | ⬜ | `src/`, notebook 04 |
| Kịch bản EDA, mô hình… thấy rõ nhóm đã làm gì | ⬜ (khung kịch bản đã viết) | `KICH_BAN_PHAN_TICH.md` |
| Dashboard + giải thích kỹ thuật thiết kế | ⬜ | `dashboard/` |
| Trình bày qua Google Meet, trả lời vấn đáp | ⬜ | GĐ8 |

## 5. Thứ tự làm (chi tiết lịch ở `PHAN_CONG_CONG_VIEC.md`, khoảng 21 ngày)

1. ✅ GĐ1–GĐ4: raw đã sửa 29/11, tập sạch 1499 dòng, notebook 01, 02 đã chạy lại và sửa phần chữ (05/12).
2. ✅ GĐ5: notebook 03 chạy lại trên tập 1499 dòng, có bàn giao ③ (05/12) → **họp chốt biến**.
3. GĐ6: mô hình trên danh sách biến đã chốt → bàn giao ④.
4. GĐ7: dashboard (trang 1 dùng kết quả EDA, trang 2 sau mô hình).
5. GĐ0 + GĐ8: báo cáo (đặt vấn đề, khuyến nghị), slide, tập vấn đáp.

## 6. Lộ trình (roadmap)

Thứ tự bắt buộc: mỗi mốc chỉ bắt đầu khi mốc trước đạt tiêu chí "xong". Ngày hạn: **điền khi biết lịch nộp của thầy** (chưa có thông tin, không tự đặt).

| Mốc | Nội dung | Tiêu chí "xong" (kiểm được) | Trạng thái | Hạn |
|---|---|---|---|---|
| M1 | Dữ liệu: thu thập + chốt bộ | `lazada_tai_nghe_1500.csv` cố định, README scraper đúng số liệu | ✅ 29/11 | |
| M2 | Làm sạch + chất lượng (GĐ2–3) | notebook 01 chạy hết, 16 kiểm tra tự động đạt | ✅ 05/12 | |
| M3 | EDA (GĐ4) | notebook 02 chạy hết, mọi nhận xét có số từ output, có kiểm tra độ vững | ✅ 05/12 | |
| M4 | Kiểm định (GĐ5) | notebook 03 làm lại trên tập mới: 3 hệ số tương quan + p-value, ANOVA 1 yếu tố (+Tukey), ANOVA 2 yếu tố | ✅ 05/12 | |
| M5 | Dự đoán giá (GĐ6) | notebook 04: hồi quy đơn/đa biến/đa thức, Pipeline + SimpleImputer, CV 5-fold, R²/MSE train-test | ⬜ | |
| M6 | Dashboard (GĐ7) | file .pbix 2 trang + đoạn giải thích kỹ thuật thiết kế | ⬜ | |
| M7 | Báo cáo + slide (GĐ8) | báo cáo 10 mục, khuyến nghị, hạn chế; số liệu khớp notebook | ⬜ | |
| M8 | Ôn vấn đáp | tự trả lời được danh sách câu hỏi ở GĐ8 | ⬜ | |

Sau mỗi mốc: chạy `python tools/kiem_tra_tien_do.py`, cập nhật bảng này, `../HANDOFF.md` và `../WORKLOG.md`.

## 7. Quy tắc kỹ thuật đã chốt (không làm ngược khi chưa hỏi nhóm)

1. **Xử lý khuyết – khi nào mới điền?** File sạch **cố ý giữ NaN** (19/66 cột) và có cờ `has_*`. Chỉ điền ở **GĐ6 (mô hình dự đoán giá)**, vì `LinearRegression` không chạy được với NaN. Lúc đó điền **bên trong Pipeline** bằng `SimpleImputer`, **học từ tập train rồi áp sang tập test**, đi kèm các cờ `has_*`. Điền sẵn trong file sạch sẽ **làm rò rỉ thông tin từ tập test vào tập train**, và **làm sai các phân tích mô tả ở GĐ4** (méo phân phối, tương quan).
2. **EDA/kiểm định không điền khuyết:** mỗi phép tính chỉ dùng dòng có dữ liệu và ghi rõ n. Câu hỏi về lượt bán dùng tập `has_sold == 1` (n = 976).
3. **Rò rỉ:** không dùng `review_count`, `log_reviews`, `search_page` để giải thích/dự đoán lượt bán. Không dùng giá gốc, lượt bán, số đánh giá để dự đoán giá.
4. **Đa cộng tuyến:** `is_lazmall` và `is_authentic_guarantee` gần như trùng nhau (khớp 99,2–100%), nên không đưa cả hai vào một mô hình.
5. **Thương hiệu** là thông tin shop khai. Không suy từ tên sản phẩm, vì không tách được hàng thật với hàng mượn tên (notebook 01, B.10.2). Notebook 01 đưa về trống các thương hiệu mà `sua_loi_dot2.py` đã suy từ tên; cờ `brand_missing` (74 dòng) dùng để kiểm tra độ vững.
6. **Độ vững:** kết luận quan trọng phải kiểm tra theo `dot_thu_thap` và khi bỏ `price_outlier == 1`.
7. Dùng `log_price`, `log_sold` (log10(x)), `log_reviews` (log10(1+x)) và tương quan hạng cho biến lệch phải / bị làm tròn.
8. **Giá trị script sửa lỗi điền:** `sold_num = 0` suy ra → NaN (không hiện lượt bán); `warranty_months = 0` nghĩa là không bảo hành (giữ); `is_lazmall` suy từ huy hiệu → giữ, cờ `lazmall_inferred`.

## 8. Cấu trúc thư mục cuối cùng (giữ ít file)

```
DoAn_DS111/
├─ PIPELINE_DO_AN.md, PHAN_CONG_CONG_VIEC.md, KICH_BAN_PHAN_TICH.md
├─ data/
│  ├─ raw/                       dữ liệu thô 1550 dòng + từ điển dữ liệu + lưu ý
│  └─ clean/                     lazada_tai_nghe_clean.csv, ket_qua_du_doan.csv
├─ scraper/                      code cào dữ liệu (minh chứng)
├─ tools/kiem_tra_tien_do.py     harness: kiểm tra notebook lỗi/cũ, đầu ra còn thiếu
├─ notebooks/
│  ├─ 01_lam_sach_du_lieu.ipynb  ✅ (TV1)
│  ├─ 02_eda.ipynb               ✅ (TV3, TV2)
│  ├─ 03_tuong_quan_anova.ipynb  🟡 (TV1)
│  └─ 04_mo_hinh.ipynb           🟡 (TV2)
├─ src/mo_hinh_gia.py            khung mô hình hướng đối tượng (TV2)
├─ models/                       kho công thức, bảng thí nghiệm, mô hình đã lưu
├─ dashboard/ (1 file .pbix)     ⬜ (TV3)
└─ bao_cao/ (báo cáo + slide)    ⬜
```
