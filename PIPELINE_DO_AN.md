# Pipeline đồ án DS111 – Phân tích dữ liệu tai nghe Bluetooth trên Lazada

Cập nhật: 22/11/2026. Căn cứ: slide Bài 01–05, Bài giảng TH 01 và ghi chú yêu cầu của thầy (`NOTE DATASET.txt`).

Ký hiệu trạng thái: ✅ đã xong · 🟡 đã làm một phần / cần cập nhật · ⬜ chưa làm

---

## 1. Sơ đồ tổng thể

Pipeline đi theo quy trình **CRISP-DM** (Bài 01) và chuỗi **Data → Insight → Decision** (Bài 01, Bài 05):

```
[GĐ0] Xác định bài toán (Business Understanding)        Bài 01
   ↓
[GĐ1] Thu thập dữ liệu: Web Scraping                     Bài 01
   ↓
[GĐ2] Hiểu dữ liệu + đánh giá chất lượng                 Bài 01, Bài 04
   ↓
[GĐ3] Làm sạch, tạo và biến đổi đặc trưng (ABT)          Bài 02, TH 01
   ↓
[GĐ4] EDA: đơn biến → hai biến → nhiều biến → phát hiện  Bài 04, Bài 03 (biểu đồ)
   ↓
[GĐ5] Kiểm định: tương quan Pearson/Spearman/Kendall,    Bài 04
      ANOVA 1 yếu tố (+ Tukey), ANOVA 2 yếu tố
   ↓
[GĐ6] Phân tích dự đoán: dự đoán giá                     Bài 05, Bài 02 (mã hóa, chuẩn hóa)
   ↓
[GĐ7] Dashboard                                          Bài 03
   ↓
[GĐ8] Báo cáo, khuyến nghị và chuẩn bị vấn đáp           Bài 01 (Decision), NOTE của thầy
```

CRISP-DM là chu trình lặp: khi có dữ liệu mở rộng (~900–1500 dòng) thì quay lại GĐ3 và chạy lại GĐ3 → GĐ5 trước khi làm GĐ6.

## 2. Bảng tình trạng nhanh

| GĐ | Nội dung | Đầu ra | Trạng thái |
|---|---|---|---|
| 0 | Xác định bài toán, câu hỏi phân tích | Mục "Đặt vấn đề" trong báo cáo, câu hỏi Q1–Q6 trong notebook 02 | 🟡 có câu hỏi, chưa viết thành mục đặt vấn đề |
| 1 | Thu thập dữ liệu Lazada | `data/raw/lazada_tai_nghe.csv` (444 × 72), `scraper/` | ✅ (đang mở rộng lên ~1500) |
| 2 | Hiểu dữ liệu, đánh giá chất lượng | Mục 0 và 9 của notebook 01, từ điển dữ liệu | ✅ |
| 3 | Làm sạch, đặc trưng | `notebooks/01_lam_sach_du_lieu.ipynb`, `data/clean/lazada_tai_nghe_clean.csv` (444 × 49) | ✅ (cần chạy lại khi gộp dữ liệu mới) |
| 4 | EDA | `notebooks/02_eda.ipynb`, 9 phát hiện | ✅ |
| 5 | Tương quan + ANOVA | `notebooks/03_tuong_quan_anova.ipynb` | ✅ |
| 6 | Dự đoán giá | `notebooks/04_du_doan_gia.ipynb` | ⬜ |
| 7 | Dashboard | file `.pbix` (hoặc Looker Studio) | ⬜ |
| 8 | Báo cáo + vấn đáp | file báo cáo, slide trình bày | ⬜ |

---

## 3. Chi tiết từng giai đoạn

### GĐ0. Xác định bài toán (Bài 01: kịch bản phân tích, CRISP-DM bước 1) – 🟡

**Việc cần làm**
- Phát biểu vấn đề kinh doanh, ví dụ: *"Người bán mới muốn bán tai nghe Bluetooth trên Lazada: nên đặt giá bao nhiêu, và yếu tố nào giúp bán được hàng?"* Bài 01 dùng đúng kiểu này với ví dụ "ước tính giá laptop".
- Chuyển thành bài toán phân tích (Bài 01, mục "Định nghĩa giải pháp phân tích"): dự đoán gì (log giá), cần insight gì (yếu tố ảnh hưởng tới giá và lượt bán), dùng dữ liệu nào (thẻ sản phẩm + trang chi tiết Lazada).
- Ghi rõ 4 loại phân tích sẽ có (Bài 01): **mô tả** (EDA), **chẩn đoán** (tương quan, ANOVA), **dự đoán** (hồi quy giá), **đề xuất** (khuyến nghị cho người bán/người mua).
- Gom các câu hỏi Q1–Q6 của notebook 02 vào đây.

**Đầu ra:** mục 1 "Đặt vấn đề" trong báo cáo (không cần file riêng).

### GĐ1. Thu thập dữ liệu (Bài 01: Web Scraping & Crawling) – ✅

| Việc | Kỹ thuật / công cụ | Bài |
|---|---|---|
| Lấy danh sách sản phẩm theo trang tìm kiếm | Python `requests` gọi JSON của trang tìm kiếm (crawling theo trang) | Bài 01 – Requests |
| Lấy trang chi tiết (thông số, shop, bảo hành…) | Đọc DOM trên trình duyệt thật bằng Agent AI (Claude in Chrome) | Bài 01 – Selenium / web động; NOTE: "Dùng Agent AI để thu thập" |
| Gộp, chuẩn hóa cột số | `merge_dom_details.py`, `hoan_thien_du_lieu.py`, `gop_du_lieu_1500.py` | TH 01 (pandas) |

- Kết quả: 444 dòng × 72 cột, vượt yêu cầu tối thiểu ~15 thuộc tính và 200–500 dòng.
- Minh chứng: `scraper/README.md` + log + JSON thô trong `data/raw/details_dom/`.
- 🟡 **Đang làm:** mở rộng lên ~1500 dòng (913 dòng đã có chi tiết). Cần chốt dùng bộ nào và **ghi lý do vượt 500 dòng** (mô hình dự đoán cần nhiều mẫu hơn, ANOVA có ô đủ lớn), vì thầy chỉ gợi ý 200–500.
- Nên nói được khi vấn đáp: vì sao Playwright bị captcha, vì sao nghỉ 8–20 giây/sản phẩm (tôn trọng máy chủ, không vượt chống bot).

### GĐ2. Hiểu dữ liệu và đánh giá chất lượng (Bài 01 "Phương pháp hiểu bộ dữ liệu", Bài 04 "Thăm dò cấu trúc") – ✅

- `shape`, `dtypes`, `info()`, phân loại biến định lượng / định tính, tỉ lệ thiếu, giá trị bất thường (giờ pin tới 300h).
- Đánh giá 6 tiêu chí chất lượng: Đầy đủ, Duy nhất, Hợp lệ, Nhất quán, Chính xác, Kịp thời (trước và sau làm sạch).
- Đầu ra: mục 0 và mục 9 của notebook 01, `data/raw/data_dictionary_lazada.csv`, `data/raw/LUU_Y_PHAN_TICH.md`.

### GĐ3. Làm sạch và chuẩn bị đặc trưng (Bài 02, TH 01) – ✅

| Kỹ thuật Bài 02 | Đã áp dụng trong notebook 01 |
|---|---|
| Chuẩn hóa giá trị khuyết tự nhiên về NaN | Có (chuỗi rỗng, "-", "Không" …) |
| Xử lý khuyết: không điền bừa, dùng **cờ khuyết (Missingness Indicator)** | Có: cột `has_*`, giữ NaN cho giờ pin, bảo hành… |
| Xóa cột vô ích (phương sai thấp, theo hiểu domain) | Có: `is_sponsored` toàn 0, cột ID |
| Định dạng dữ liệu (`replace` với dict) | Có: chống nước, nơi gửi, thương hiệu |
| Tạo đặc trưng mới | Có: `product_group`, `brand_group`, `location_group`, điểm mức khai thông tin |
| Biến đổi log giảm lệch phải | Có: log10 giá, lượt bán, số đánh giá |
| Ngoại lệ theo IQR + hiểu domain | Có: giờ pin hợp lệ [2; 100] |

Phần **mã hóa (One-hot/Ordinal) và chuẩn hóa (StandardScaler)** của Bài 02 sẽ làm ở GĐ6, vì chỉ cần khi đưa vào mô hình.

🟡 Khi chốt bộ dữ liệu mở rộng: lọc hàng không phải tai nghe, chạy lại notebook 01–03 và sửa các con số trong phần chữ.

### GĐ4. EDA (Bài 04, biểu đồ theo Bài 03) – ✅

- Đơn biến: mean/median/mode, IQR, phương sai, skew, kurtosis; histogram + KDE, boxplot, violin, countplot.
- Hai biến: scatter, boxplot theo nhóm, groupby.
- Nhiều biến: giá × thương hiệu × lượt bán, ma trận phân tán.
- **9 phát hiện có số liệu** (đúng yêu cầu "phải có phát hiện khi trình bày thăm dò"), ví dụ: giá gần như không liên quan tới lượt bán (Spearman 0,02); thương hiệu lớn đắt ~5,9 lần nhưng bán không kém; 64% sản phẩm có dưới 10 đánh giá đạt 5,0 sao; top 10% sản phẩm chiếm 81% lượt bán.
- Đầu ra: `notebooks/02_eda.ipynb` (có mục Tổng hợp phát hiện, Giả thuyết, Hạn chế).

### GĐ5. Kiểm định thống kê (Bài 04: tương quan, ANOVA) – ✅

| Yêu cầu thầy / bài giảng | Đã làm trong notebook 03 |
|---|---|
| Dùng cả **Pearson, Spearman, Kendall** trên heatmap, không dùng mặc định | 3 heatmap + bảng hệ số và p-value (`pearsonr`, `spearmanr`, `kendalltau`) |
| Giải thích khi các hệ số khác nhau | Mục A.4: điểm sao – lượt bán, Pearson +0,12 nhưng Spearman −0,17 (do ngoại lệ) |
| **ANOVA 1 yếu tố** tự tách nhóm, `stats.f_oneway`, so p với 0,05 | Phần B: giá ~ thương hiệu (η² = 0,52), lượt bán ~ nơi gửi, mức khai thông tin… |
| Tukey HSD (Bài 04 "tự tìm hiểu") | Mục B.2 |
| ANOVA 2 yếu tố (thầy nói "có thời gian làm") | Phần C: lượt bán ~ nguồn hàng × mức thông tin; giá ~ thương hiệu × LazMall |

Tùy chọn cộng điểm (Bài 02 liệt kê trong chọn lọc đặc trưng): **Chi-square** cho cặp biến phân loại (ví dụ nhóm thương hiệu × LazMall), Mutual Information. Không bắt buộc.

### GĐ6. Phân tích dự đoán: dự đoán giá (Bài 05) – ⬜ VIỆC CHÍNH TIẾP THEO

**Bài toán:** dự đoán `log10(giá)` của một tai nghe từ đặc điểm của nó. Lý do chọn: ANOVA cho thấy giá phụ thuộc mạnh vào thương hiệu (η² = 0,52), còn lượt bán gần như không dự đoán được (R² thử nhanh ≈ 0,17).

**Các bước trong `notebooks/04_du_doan_gia.ipynb`** (bám đúng thứ tự Bài 05):

| Bước | Việc | Kỹ thuật / hàm | Bài |
|---|---|---|---|
| 6.1 | Tạo ABT cho mô hình: chọn đặc trưng, bỏ biến rò rỉ | Chọn theo kết quả tương quan/ANOVA ở GĐ5; **không** dùng giá gốc, số đánh giá, lượt bán | Bài 01 (ABT), Bài 02 (loại đặc trưng) |
| 6.2 | Mã hóa biến phân loại | `OneHotEncoder` + `ColumnTransformer` (thương hiệu, loại tai nghe, nơi gửi); `OrdinalEncoder` cho biến có thứ tự (mức chống nước) | Bài 02 |
| 6.3 | Chia dữ liệu | `train_test_split(test_size=0.3, random_state=0)` | Bài 05 |
| 6.4 | Hồi quy tuyến tính đơn | `LinearRegression` với 1 biến (ví dụ nhóm thương hiệu hoặc phiên bản Bluetooth); đọc `intercept_`, `coef_` | Bài 05 |
| 6.5 | Hồi quy tuyến tính đa biến | Nhiều đặc trưng; diễn giải hệ số (đặc trưng nào làm giá tăng/giảm) | Bài 05 |
| 6.6 | Hồi quy đa thức + Pipeline | `Pipeline([StandardScaler, PolynomialFeatures(include_bias=False), LinearRegression])` | Bài 05, Bài 02 (chuẩn hóa) |
| 6.7 | Đánh giá | **R², MSE** trên tập train và test; **Distribution plot** (KDE thực tế vs dự đoán) | Bài 05 |
| 6.8 | Kiểm chứng chéo + chọn mô hình | `cross_val_score(cv=5)`; vẽ R² theo bậc đa thức 1→4 để chỉ ra underfitting / overfitting, chọn bậc tốt nhất | Bài 05 |
| 6.9 | Huấn luyện lại trên toàn bộ dữ liệu | Bài 05: "khi hoàn thành đánh giá nên dùng lại tất cả dữ liệu" | Bài 05 |
| 6.10 | Ứng dụng | Hàm `du_doan_gia(ten_san_pham)` tách đặc trưng từ tên, thử với vài sản phẩm ngoài mẫu (thử nhanh R² ≈ 0,51) | Bài 05 "Ứng dụng: dự đoán giá" |
| 6.11 | Cập nhật mô hình khi có dữ liệu mới | So sánh kết quả trên bộ 444 dòng và bộ mở rộng; nói cách cào lại định kỳ rồi huấn luyện lại | Bài 05 mục 5 |

**Đầu ra:** 1 notebook. Bảng so sánh mô hình hiển thị trong notebook, không xuất file riêng.

Lưu ý: đồ án môn Machine Learning dùng chung bộ dữ liệu này có pipeline riêng trong `PIPELINE_DO_AN_ML.md`. Thầy DS111 không cho một đồ án dùng cho nhiều môn, nên phần dự đoán ở DS111 giữ ở mức Bài 05 (hồi quy tuyến tính/đa thức), còn các mô hình nâng cao để bên đồ án ML.

### GĐ7. Dashboard (Bài 03) – ⬜

**Việc cần làm**
1. **Xác định mục tiêu theo Goal – Metric – Key Result** (Bài 03), ví dụ:
   - Goal: giúp người bán mới chọn phân khúc giá và cách đăng sản phẩm.
   - Metric (KPI): số sản phẩm, giá trung vị, lượt bán trung vị, tỉ lệ LazMall, mức độ tập trung doanh số.
   - Key Result: nêu vùng giá bán tốt nhất, nhóm thương hiệu/nguồn hàng có lợi thế, ước tính giá cho một mẫu tai nghe.
   - Có thể diễn đạt thêm theo SMART (Bài 03).
2. **Chọn công cụ:** khuyến nghị **Power BI Desktop** (Bài 03 dành nhiều nội dung nhất: Power Query, DAX, Python visual, AI visuals). Nguồn dữ liệu: `data/clean/lazada_tai_nghe_clean.csv`.
3. **Bố cục gợi ý (2 trang):**
   - Trang 1 "Tổng quan thị trường": thẻ KPI ở hàng trên; phân bố giá (histogram); lượt bán theo nhóm thương hiệu (bar); giá vs lượt bán (scatter); nơi gửi hàng; bộ lọc (slicer) theo loại tai nghe, thương hiệu, LazMall, khoảng giá.
   - Trang 2 "Yếu tố ảnh hưởng và dự đoán": Key Influencers hoặc Decomposition Tree (AI visuals, Bài 03) cho lượt bán; heatmap tương quan (Python visual với seaborn); bảng kết quả dự đoán giá từ GĐ6.
4. **Tương tác** (Bài 03): lọc chéo, drill-down, tooltip.

**Chuẩn bị câu trả lời** vì thầy sẽ hỏi "thiết kế theo kỹ thuật nào": bố cục (KPI trên cùng, đi từ tổng quan tới chi tiết, đọc theo hình chữ Z), triết lý (mỗi biểu đồ trả lời một câu hỏi, ít màu, màu nhất quán với notebook), thư viện/công cụ (Power BI, Power Query, DAX, Python visual), có dùng AI hỗ trợ ở đâu.

**Đầu ra:** 1 file `.pbix` (nếu dùng Looker Studio thì 1 đường link).

### GĐ8. Báo cáo, khuyến nghị, vấn đáp – ⬜

**Khung báo cáo gợi ý** (bám chuỗi Data → Insight → Decision):
1. Đặt vấn đề và mục tiêu (GĐ0)
2. Thu thập dữ liệu: nguồn, công cụ, quy trình, đạo đức thu thập (GĐ1)
3. Mô tả bộ dữ liệu và đánh giá chất lượng (GĐ2)
4. Làm sạch và xử lý đặc trưng (GĐ3)
5. EDA và các phát hiện (GĐ4)
6. Kiểm định tương quan và ANOVA (GĐ5)
7. Mô hình dự đoán giá (GĐ6)
8. Dashboard và nguyên tắc thiết kế (GĐ7)
9. **Khuyến nghị (phân tích đề xuất)**: cho người bán (vùng giá, khai đủ thông tin, nguồn hàng), cho người mua (không tin điểm 5 sao khi ít đánh giá)
10. Hạn chế và hướng phát triển (lượt bán làm tròn, thiếu dữ liệu giờ pin, chỉ chụp một thời điểm…)

Theo NOTE: tài liệu đã có trong slide thì không cần trích dẫn.

**Chuẩn bị vấn đáp (Google Meet, chia sẻ màn hình):** thầy hỏi thẳng để kiểm tra mình hiểu. Nên tự trả lời được:
- Vì sao dùng cả 3 hệ số tương quan, khi nào Pearson sai lệch?
- Ý nghĩa p-value và F trong ANOVA; vì sao cần Tukey sau ANOVA?
- Vì sao log giá? Vì sao không dùng số đánh giá để dự đoán (rò rỉ)?
- R² test thấp hơn train bao nhiêu thì là overfitting? Chọn bậc đa thức thế nào?
- Cách cào dữ liệu, vì sao vượt 500 dòng.

---

## 4. Đối chiếu yêu cầu của thầy (NOTE DATASET.txt)

| Yêu cầu | Trạng thái | Ở đâu |
|---|---|---|
| Dữ liệu tự thu thập bằng script / Agent AI, có cấu trúc | ✅ | `scraper/`, `data/raw/` |
| ≥ 10 (nên ~15) thuộc tính, ~200–500 dòng | ✅ 72 cột thô, 49 cột sạch, 444 dòng | notebook 01 |
| Không dùng một đồ án cho nhiều môn | ✅ bộ dữ liệu mới, chỉ dùng cho DS111 | |
| EDA phải có phát hiện | ✅ 9 phát hiện | notebook 02 |
| Pearson + Spearman + Kendall trên heatmap | ✅ | notebook 03, phần A |
| ANOVA 1 yếu tố bằng `stats.f_oneway`, so p với 0,05 | ✅ | notebook 03, phần B |
| ANOVA 2 yếu tố (nếu có thời gian) | ✅ | notebook 03, phần C |
| Phân tích sâu (điểm cao dựa vào kỹ thuật) | 🟡 cần thêm GĐ6 dự đoán | notebook 04 |
| Dashboard + giải thích kỹ thuật thiết kế | ⬜ | GĐ7 |
| Trình bày qua Google Meet, trả lời vấn đáp | ⬜ | GĐ8 |

## 5. Thứ tự làm tiếp đề xuất

1. **Chốt bộ dữ liệu** (444 dòng hay bộ mở rộng ~900 dòng). Nếu dùng bộ mở rộng: lọc hàng không phải tai nghe, chạy lại notebook 01–03, sửa số liệu trong phần chữ.
2. **GĐ6:** làm `notebooks/04_du_doan_gia.ipynb`.
3. **GĐ7:** dựng dashboard Power BI 2 trang.
4. **GĐ0 + GĐ8:** viết báo cáo (gồm mục đặt vấn đề và khuyến nghị), làm slide, ôn câu hỏi vấn đáp.

## 6. Cấu trúc thư mục cuối cùng (giữ ít file)

```
DoAn_DS111/
├─ PIPELINE_DO_AN.md            ← file này
├─ data/
│  ├─ raw/                       dữ liệu thô + từ điển dữ liệu
│  └─ clean/lazada_tai_nghe_clean.csv
├─ scraper/                      code cào dữ liệu (minh chứng)
├─ notebooks/
│  ├─ 01_lam_sach_du_lieu.ipynb  ✅
│  ├─ 02_eda.ipynb               ✅
│  ├─ 03_tuong_quan_anova.ipynb  ✅
│  └─ 04_du_doan_gia.ipynb       ⬜
├─ dashboard/ (1 file .pbix)     ⬜
└─ bao_cao/ (báo cáo + slide)    ⬜
```
