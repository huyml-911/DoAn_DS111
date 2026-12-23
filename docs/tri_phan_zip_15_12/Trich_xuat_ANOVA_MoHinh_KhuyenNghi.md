# Trích xuất Báo cáo Đồ án DS111: Phương pháp, Kiểm định (Tương quan – ANOVA), Mô hình dự đoán giá & Khuyến nghị người mua

> **Nguồn:** `Bao_cao_DoAn_DS111.docx` (bổ sung đầy đủ Phương pháp, Hình 08–10, Ứng dụng – Khuyến nghị, Kết luận, Tài liệu tham khảo và Phụ lục phân công).  
> **Dữ liệu:** `lazada_tai_nghe_clean.csv` ($n = 1.499$ tai nghe Bluetooth trên Lazada Việt Nam; Đợt 1: 441, Đợt 2: 1.058).  
> **Thư mục hình ảnh rời:** `hinh_trich_xuat/` (`hinh_07` đến `hinh_12`).

---

## 1. Phương pháp phân tích

### 1.1. Quy trình thực hiện (CRISP-DM)

Đề tài triển khai khép kín theo chuỗi:  
**Thu thập** (2 đợt Lazada Việt Nam, 1.550 SP thô × 80 cột) $\rightarrow$ **Làm sạch & đánh giá 6 tiêu chí chất lượng** (Duy nhất, Hợp lệ và Nhất quán đạt 100%; Đầy đủ tăng 82,6% $\rightarrow$ 84,4%; Chính xác 94,2%; Kịp thời 60% do độ trễ Đợt 2 $\rightarrow$ tập sạch 1.499 × 66 cột, giữ NaN kèm cờ `has_*`) $\rightarrow$ **EDA $\parallel$ Kiểm định thống kê** (chạy song song, đối chiếu độ vững theo 2 đợt và khi loại ngoại lai) $\rightarrow$ **Chốt biến** (họp thống nhất từ bàn giao EDA & kiểm định) $\rightarrow$ **Bảng đặc trưng ABT** (1.499 × 42 cột, 28 biến đầu vào góc nhìn người mua) $\rightarrow$ **OLS chọn công thức bằng CV theo shop** (5-fold lặp 10 lần trên train, rút gọn F-test HC3 & chặn phí ship 100k tạo M2c 19 biến) $\rightarrow$ **Hộp đen kiểm chứng** (Random Forest, Cây quyết định, Gradient Boosting trên cùng 19 biến) $\rightarrow$ **Đánh giá tập test đúng một lần** (`tap` và `tap_shop`) $\rightarrow$ **Ứng dụng chấm giá & khuyến nghị người mua**.

### 1.2. Khung mô hình hướng đối tượng (4 lớp cốt lõi, lưu JSON)

Toàn bộ phần mô hình hóa được chuẩn hóa bằng lập trình hướng đối tượng trong `src/mo_hinh_gia.py` với **4 lớp nền tảng** cho phép thay đổi tập biến linh hoạt và tái lập tuyệt đối:
1. **`BienSo`:** khai báo đặc tả từng biến đầu vào (kiểu định lượng/phân loại/cờ, phép biến đổi, nhóm tham chiếu, cách xử lý khuyết).
2. **`MauCongThuc`:** đóng gói danh sách biến, phiên bản công thức và **lưu/nạp chuẩn hóa dạng JSON** (`models/`, kiểm chứng sai lệch nạp lại 0 đồng).
3. **`KhoCongThuc`:** quản lý kho các phiên bản công thức (`M0` $\rightarrow$ `M2c`) và tự động ghi nhật ký thí nghiệm (17 dòng).
4. **`MoHinhGia`** *(lớp cơ sở trừu tượng)*: kế thừa sang **`HoiQuyTuyenTinh`** (mô hình chính OLS giải thích được) và **`HopDen`** (Random Forest kiểm chứng), phối hợp lớp `KiemChungHopDen` để đối chiếu điểm số và thứ hạng biến.

### 1.3. Quy tắc chống rò rỉ dữ liệu

- **Loại biến rò rỉ mục tiêu:** loại `original_price` vì tương quan trực tiếp với giá bán ($\rho = 0,945$).
- **Chia dữ liệu trước mọi bước học — ưu tiên chia theo shop:** tách 80/20 song song theo `tap` (1.199/300, phân tầng thương hiệu × đợt, KS $p = 0,83$) và **`tap_shop`** (1.170/329, **0 shop trùng** giữa train/test do shop lớn nhất chiếm 18,5% mẫu). Mọi lựa chọn công thức và siêu tham số đều lấy **CV theo shop** làm tiêu chí quyết định để tránh ảo giác hiệu năng từ việc mô hình "nhớ" shop cũ.
- **Tiền xử lý khép kín trong Pipeline:** bước điền khuyết trung vị (`SimpleImputer`), chuẩn hóa (`StandardScaler`) và mã hóa (`OneHotEncoder`) được đóng gói trong `Pipeline`, **chỉ học tham số từ tập train** trong từng fold CV và chỉ áp dụng lên tập test **một lần duy nhất** sau khi chốt mô hình.

---

## 2. Kiểm định thống kê: Tương quan và ANOVA

Các phát hiện từ EDA được kiểm chứng bằng cả ba hệ số tương quan (**Pearson $r$, Spearman $\rho$, Kendall $\tau$** ở mức $\alpha = 0,05$), **10 kiểm định ANOVA một yếu tố** (`stats.f_oneway`, đối chiếu phi tham số Kruskal–Wallis và Levene), hậu nghiệm **Tukey HSD**, **ANOVA hai yếu tố** (Type II SS) và kiểm tra độ vững trên 4 tập con (Đợt 1, Đợt 2, bỏ shop lớn nhất chiếm 18,5% mẫu, bỏ 21 ngoại lai giá).

### 2.1. Phân tích tương quan đa phương pháp

![Hình 07. Ba ma trận tương quan Pearson, Spearman và Kendall giữa 12 biến định lượng chính.](hinh_trich_xuat/hinh_07_heatmap_pearson_spearman_kendall.png)  
*Hình 07. Ba ma trận tương quan Pearson ($r$), Spearman ($\rho$) và Kendall ($\tau$) giữa 12 biến định lượng chính.*

- **Nhóm biến gắn với giá (`log_price`):** tương quan khá mạnh với giờ pin ($\rho = +0,529$; $n = 438$), trung bình với % đánh giá tích cực của shop ($+0,489$), phiên bản Bluetooth ($+0,410$), điểm sao ($+0,308$), và tương quan âm với % giảm giá ($-0,450$), tuổi shop ($-0,301$). Liên hệ giá – lượt bán rất yếu ($\rho = -0,169$) và biến mất hoàn toàn khi xét riêng từng đợt ($+0,053$ ở Đợt 1; $-0,004$ ở Đợt 2).
- **Hai trường hợp ngược dấu / phi tuyến (lý do cần so sánh 3 hệ số):**
  1. *Điểm sao – Lượt bán:* Pearson dương yếu ($r = +0,069$; $p = 0,041$) nhưng Spearman/Kendall âm mạnh ($\rho = -0,248$; $\tau = -0,174$; $p < 10^{-11}$) do 31 sản phẩm dưới 4,0 sao kéo đường tuyến tính lên; bỏ 31 dòng này Pearson lập tức đổi dấu sang $-0,111$ (sản phẩm 5,0 sao bán trung vị 28 so với 127 ở nhóm dưới 5,0 sao).
  2. *Bảo hành – Giá:* $r = +0,207$ nhưng $\rho = -0,057$ do quan hệ **chữ U** (0 tháng: 241k; 1–11 tháng: 131k; $\ge 12$ tháng: 640k) $\rightarrow$ biến bảo hành phải đưa vào mô hình ở dạng phân loại 4 nhóm (`warranty_group`).

### 2.2. ANOVA một yếu tố, ANOVA hai yếu tố và Độ vững

![Hình 08. Kết quả 10 kiểm định ANOVA một yếu tố theo mức ý nghĩa thống kê.](hinh_trich_xuat/hinh_08_ket_qua_10_anova.png)  
*Hình 08. Kết quả 10 kiểm định ANOVA một yếu tố (`-log10(p-value)`).*

| Mã | Giả thuyết kiểm định | $n$ | $F$ | $p$-value | $\eta^2$ | Kết luận chính (Tukey HSD & Độ vững) |
|---|---|---:|---:|---:|---:|---|
| **H1** | `log Giá` ~ Nhóm thương hiệu | 1.499 | 389,38 | 7,2e-137 | **0,342** | **Lớn (vững):** TH lớn gấp ~3,8× Không TH; ~3,2× TH nhỏ |
| **H2** | `log Giá` ~ LazMall / thường | 1.499 | 102,99 | 1,9e-23 | 0,064 | TB: LazMall đắt hơn khi xét riêng (xem tương tác C.2) |
| **H3** | `log Giá` ~ Loại tai nghe | 1.499 | 5,45 | 1,0e-03 | 0,011 | Có ý nghĩa nhưng hiệu ứng nhỏ |
| **H4** | `log Lượt bán` ~ Thương hiệu | 1.383 | 7,82 | 4,2e-04 | 0,011 | Rất nhỏ (không vững khi bỏ shop lớn, $p = 0,83$) |
| **H5** | `log Lượt bán` ~ LazMall | 1.383 | 0,84 | 0,360 | 0,001 | Không có khác biệt có ý nghĩa thống kê |
| **H6** | `log Lượt bán` ~ Nơi gửi hàng | 1.383 | 38,27 | 9,4e-24 | **0,077** | **TB (vững):** Nước ngoài thấp nhất; TP.HCM/Tỉnh cao nhất |
| **H7** | `log Lượt bán` ~ Loại tai nghe | 1.383 | 6,61 | 2,0e-04 | 0,014 | Có ý nghĩa nhưng hiệu ứng nhỏ |
| **H8** | `log Lượt bán` ~ Mức giảm giá | 1.383 | 55,11 | 3,8e-43 | 0,138 | 21–40% thấp nhất (do 1 shop lớn; bỏ shop $\eta^2 = 0,051$) |
| **H9** | `log Lượt bán` ~ Khai thông tin | 1.383 | 38,84 | 3,9e-17 | **0,053** | **Vững:** Khai nhiều (4–5) bán cao hơn hẳn vừa (3) & ít (0–2) |
| **H10** | `Điểm sao` ~ Nhóm thương hiệu | 986 | 7,95 | 3,8e-04 | 0,016 | TH lớn cao hơn Không TH (+0,127) và TH nhỏ (+0,100) |

*Bảng 1. Tóm tắt 10 kiểm định ANOVA một yếu tố (ANOVA và Kruskal–Wallis đồng nhất 10/10 giả thuyết).*

![Hình 09. Biểu đồ tương tác giữa nhóm thương hiệu và loại shop (LazMall/thường) lên log Giá.](hinh_trich_xuat/hinh_09_tuong_tac_thuong_hieu_lazmall.png)  
*Hình 09. ANOVA hai yếu tố (C.2): tương tác giữa Nhóm thương hiệu và LazMall lên `log Giá` ($F = 20,02$; $p < 0,0001$).*

- **ANOVA hai yếu tố (C.1 – Lượt bán ~ Nguồn hàng × Mức khai thông tin):** Tương tác có ý nghĩa ($F = 13,68$; $p < 0,0001$; vững cả 2 đợt). Ở hàng trong nước ($n = 557$), khai càng nhiều thông số bán càng cao (`log_sold`: 1,29 $\rightarrow$ 1,58 $\rightarrow$ 2,00; $F = 23,74$; $p < 10^{-9}$); hàng nước ngoài không theo thứ tự và 58% khai ít thông số.
- **ANOVA hai yếu tố (C.2 – Giá ~ Thương hiệu × LazMall, Hình 09):** Thương hiệu chi phối áp đảo ($F = 326,7$), tương tác có ý nghĩa ($F = 20,02$; $p < 0,0001$): LazMall đắt hơn ở Không thương hiệu (204k vs 125k), **rẻ hơn** ở Thương hiệu nhỏ (167k vs 203k) và **không khác biệt** ở Thương hiệu lớn (490k vs 469k, $p = 0,86$). Loại 21 dòng giá ngoại lai không làm thay đổi bất kỳ kết luận nào.

---

## 3. Mô hình dự đoán giá và So sánh 3 mô hình

### 3.1. Xây dựng mô hình OLS M2c và Diễn giải hệ số theo %

Mục tiêu dự đoán là $\log_{10}(\text{giá})$, giúp hệ số hồi quy $b$ đọc trực tiếp thành phần trăm thay đổi giá: $(10^b - 1) \times 100\%$. Trên tập train (1.199 dòng), nhóm thử 8 công thức bằng 5-fold CV lặp 10 lần: từ mốc M0 (CV shop $-0,045$), cơ sở M1 chỉ thương hiệu (0,327), đầy đủ M2 28 biến (0,561), rút gọn F-test HC3 còn M2b 19 biến (0,572), và chặn trên phí vận chuyển ở 100k tạo **M2c (19 biến)** để khắc phục ngoại suy vô lý từ tin có phí ship 1,93 triệu (giá dự đoán max giảm từ 10,46 triệu về 3,09 triệu). **M2c** đạt CV tốt nhất (ngẫu nhiên 0,618; theo shop 0,575; Nested CV theo shop 0,524 — khớp sát điểm test `tap_shop` 0,523).

![Hình 10. Hệ số hồi quy OLS M2c quy đổi theo % thay đổi giá (khoảng tin cậy 95%, sai số chuẩn bền HC3).](hinh_trich_xuat/hinh_10_he_so_ols_M2c.png)  
*Hình 10. Hệ số mô hình OLS M2c đọc theo % thay đổi giá (cam: $p < 0,05$, sai số chuẩn bền HC3).*

- **Diễn giải hệ số OLS M2c theo % (giữ các biến khác cố định, HC3):**
  - *Tăng giá mạnh nhất:* **Thương hiệu lớn** đắt hơn Không thương hiệu **+140,7%** (~2,4×, $p = 1,3\times 10^{-52}$); Thương hiệu nhỏ **+12,9%**; **mượn tên hãng lớn** trong tiêu đề **+119,7%**; **bảo hành $\ge 12$ tháng** **+57,6%** (1–11 tháng không khác 0 tháng, $p = 0,90$); phí ship chặn 100k (**+299,9%**) và nơi gửi TP.HCM (**+27,9%**) phản ánh phân khúc shop quốc tế/chính hãng.
  - *Thuộc tính kỹ thuật & shop:* phiên bản Bluetooth (**+18,6%**/phiên bản); chống ồn ANC (**+15,8%**); tai nghe nhét tai / chụp tai (**+20,2% / +15,2%** so với TWS); có khai giờ pin (**+11,7%**); % shop tích cực (**+9,0%**/điểm); % giao đúng hạn (**+21,2%**). Ngược lại, % giảm giá đi kèm giá bán thấp hơn (**$-0,9\%$**/điểm %).
- **Kiểm tra giả định & Độ nhạy:** Không đa cộng tuyến (VIF max $= 2,11 < 5$). Phần dư đuôi dày (Jarque–Bera $= 985,7$) và phương sai không đồng nhất (Breusch–Pagan $= 117,3$; $p \approx 0$) $\rightarrow$ sử dụng sai số chuẩn bền **HC3** và ngưỡng tỉ số giá (2× / 0,5×) thay vì khoảng dự đoán chuẩn. Khi bỏ 16 ngoại lai giá ($R^2_{\text{adj}}$ tăng 0,637 $\rightarrow$ 0,653) hoặc bỏ `phi_ship_chan` ($R^2_{\text{adj}} = 0,587$), cả 8 biến cốt lõi giữ nguyên dấu và $p \le 0,0224$.

### 3.2. Đánh giá tập test và So sánh 3 họ mô hình (+ hộp đen kiểm chứng)

Trên cùng 19 biến M2c và cùng Pipeline chống rò rỉ, nhóm đối chiếu **Hồi quy tuyến tính OLS M2c** với **Cây quyết định** (tinh chỉnh độ sâu 1–12 $\rightarrow$ chọn sâu 5, 26 lá), **Gradient Boosting** (lưới 8 tổ hợp $\rightarrow$ chọn 100 cây, lr $= 0,10$, sâu 3 để tránh quá khớp shop sau 123 cây) và hộp đen kiểm chứng **Random Forest**. Quy tắc chọn đặt trước: chỉ thay OLS nếu mô hình khác vượt tối thiểu **$+0,03$ $R^2$ ở CV theo shop**.

| Mô hình (cùng 19 biến M2c) | CV ngẫu nhiên | CV theo shop | Test `tap` ($R^2$ / RMSE) | Test `tap_shop` ($R^2$ / RMSE) | MAE log (`shop`) | Sai số TV % (`shop`) |
|---|---:|---:|---:|---:|---:|---:|
| M0 mốc (chỉ hệ số chặn) | $-0,004$ | $-0,045$ | $-0,001$ / 0,439 | $-0,013$ / 0,415 | 0,312 | 81,1% |
| **1. Hồi quy OLS M2c (Chính) ★** | 0,618 | 0,575 | 0,551 / 0,294 | 0,523 / 0,285 | **0,196 ★** | **37,5% ★** |
| 2. Cây quyết định (sâu 5, 26 lá) | 0,574 | 0,410 | 0,570 / 0,287 | 0,376 / 0,326 | 0,223 | 45,7% |
| 3. Gradient Boosting (100 cây) | 0,687 | 0,583 | 0,675 / 0,250 | 0,552 / 0,276 | 0,200 | 46,1% |
| 4. Random Forest (Kiểm chứng) | 0,700 | 0,569 | 0,689 / 0,245 | 0,488 / 0,295 | 0,212 | 45,7% |

*Bảng 2. So sánh hiệu năng các mô hình trên train (5-fold CV lặp 10 lần) và tập test `tap` ($n = 300$), `tap_shop` ($n = 329$).*

![Hình 11. Giá thật so với dự đoán (trái) và Distribution plot KDE (phải) của OLS M2c trên tập test.](hinh_trich_xuat/hinh_11_test_that_vs_du_doan_M2c.png)  
*Hình 11. Kết quả kiểm thử tập test của mô hình OLS M2c: giá thật vs dự đoán và phân phối KDE.*

![Hình 12. So sánh R² CV ngẫu nhiên và CV theo shop của 3 kiểu mô hình trên tập train.](hinh_trich_xuat/hinh_12_so_sanh_3_mo_hinh_cv.png)  
*Hình 12. So sánh $R^2$ giữa CV ngẫu nhiên và CV theo shop của 3 họ mô hình (cho thấy hiệu ứng "nhớ shop" ở mô hình cây).*

- **Kết luận chọn mô hình:** Các mô hình cây đạt điểm rất cao ở CV ngẫu nhiên và `tap` (0,675–0,689) nhờ "nhớ" đặc trưng shop cũ, nhưng khi gặp shop mới (`tap_shop`), Cây đơn tụt còn 0,376 và Random Forest (0,488) thua OLS (0,523). Gradient Boosting chỉ hơn OLS **$+0,008$** ở CV theo shop (thấp xa ngưỡng $+0,03$) và dù nhỉnh hơn về $R^2$ trên `tap_shop`, lại kém OLS ở **MAE log** (0,200 vs 0,196) và **sai số trung vị theo % giá** (46,1% vs 37,5%). Thứ hạng Permutation Importance đồng thuận rất cao giữa các họ mô hình (Spearman 0,74–0,86; dẫn đầu là thương hiệu, % shop tích cực, phí ship) $\rightarrow$ **chốt OLS M2c** nhờ cân bằng tối ưu giữa khả năng tổng quát hóa và giải thích định lượng.

---

## 4. Ứng dụng chấm giá và Khuyến nghị cho người mua

### 4.1. Ứng dụng chấm giá bất thường ngoài mẫu (1.499 sản phẩm)

Mô hình OLS M2c sau khi huấn luyện lại trên toàn bộ 1.499 sản phẩm (lưu JSON/CSV trọng số, sai lệch nạp lại 0 đồng) được chạy dự đoán ngoài mẫu 5-fold (`ket_qua_du_doan.csv`, sai số trung vị 41,3%) để gắn nhãn tham khảo cho người mua theo tỉ số **giá niêm yết / giá dự đoán**:
- **1.167 sản phẩm (77,9%) — Giá bình thường** (tỉ số trong khoảng $0,5\times$ đến $2,0\times$ giá dự đoán).
- **177 sản phẩm (11,8%) — Đắt hơn hẳn ($\ge 2\times$ giá dự đoán):** gồm hai tình huống: (a) các dòng **flagship cao cấp** (như *AirPods Max 2*, *Sony WF-1000XM6*) vốn có giá thị trường cao nhưng tập dữ liệu chưa có biến phân cấp dòng sản phẩm; và (b) các tin đăng **niêm yết giá cao bất hợp lý** so với cấu hình/uy tín shop.
- **155 sản phẩm (10,3%) — Rẻ hơn hẳn ($\le 0,5\times$ giá dự đoán):** vùng **cảnh báo rủi ro hàng giả/hàng nhái** hoặc tin mồi câu click. Ví dụ điển hình: tin rao *"Wh-1000XM5"* chỉ **250.000 đ** trong khi mô hình dự đoán **1,59 triệu đ** (thấp hơn 6 lần) — dấu hiệu rõ rệt của hàng nhái mượn tên Sony.

### 4.2. Khuyến nghị thực tế dành cho người mua tai nghe trên Lazada

1. **Không tin tuyệt đối vào điểm 5,0 sao khi ít đánh giá:** Có tới **76%** sản phẩm nhóm 1–9 đánh giá đạt tròn 5,0 sao (so với chỉ **10%** ở nhóm $\ge 200$ đánh giá, nơi điểm hội tụ thực tế về 4,8 sao). Người mua nên ưu tiên **số lượng đánh giá** ($\rho = 0,84$ với lượt bán) và **đánh giá có hình ảnh/video thực tế** ($\rho = 0,58$) thay vì chỉ nhìn điểm sao.
2. **Cảnh giác với tin mượn tên hãng lớn và nhãn giảm giá sâu ("-50%"):**
   - 54 tin đăng mượn tên thương hiệu lớn có giá niêm yết cao hơn hẳn (+119,7% theo OLS, trung vị 365k) nhưng lượt bán rất thấp (trung vị 9,5) $\rightarrow$ luôn kiểm tra cột **Thương hiệu chính thức** và đối chiếu với vùng cảnh báo **155 tin rẻ bất thường**.
   - `% giảm giá` tương quan âm với giá bán ($\rho = -0,45$; hai đỉnh nhân tạo tại 23% và 50%) $\rightarrow$ nhãn "-50%" chủ yếu là kỹ thuật kê giá gốc của phân khúc giá rẻ, không đồng nghĩa với món hời.
3. **Hiểu đúng vai trò của LazMall và nguồn hàng:**
   - **LazMall không đồng nghĩa với hàng cao cấp:** Ở nhóm thương hiệu nhỏ, 84% là LazMall (87% gửi từ nước ngoài) nhưng giá trung vị chỉ 170k (thậm chí rẻ hơn shop thường cùng nhóm, Hình 09). Tuy nhiên, khi mua **thương hiệu lớn**, nên ưu tiên **LazMall** vì cùng mức giá (~470–490k) nhưng lượng mua tin cậy cao gấp ~4,5 lần shop thường (trung vị 32 vs 7).
   - **Ưu tiên shop trong nước khai đầy đủ thông số kỹ thuật:** Hàng gửi từ TP.HCM/nội địa có lượt bán và độ tin cậy cao hơn hẳn hàng nước ngoài (ANOVA H6, C.1); bảo hành chính hãng **$\ge 12$ tháng** mới thực sự đi kèm phân khúc chất lượng cao, còn bảo hành ngắn 1–11 tháng không tạo khác biệt giá so với 0 tháng.
4. **Dùng giá dự đoán như công cụ sàng lọc nhanh:** Khi gặp tai nghe nằm trong nhóm **177 tin đắt $\ge 2\times$**, hãy xác minh xem đó có phải dòng flagship chính hãng không; khi gặp nhóm **155 tin rẻ $\le 0,5\times$**, cần kiểm tra kỹ ảnh thật từ người mua và uy tín shop (`positive_seller_rating`) trước khi đặt hàng.

---

## 5. Kết luận

Đề tài đã hoàn thành trọn vẹn chuỗi phân tích dữ liệu tai nghe Bluetooth trên Lazada Việt Nam ($n = 1.499$ sản phẩm tự thu thập qua 2 đợt) từ đánh giá 6 tiêu chí chất lượng, làm sạch, EDA, kiểm định thống kê đến xây dựng khung mô hình hướng đối tượng và so sánh 4 họ mô hình dự đoán giá theo quy trình CRISP-DM. Kết quả khẳng định **thương hiệu** là yếu tố chi phối mạnh nhất đến giá bán (ANOVA $\eta^2 = 0,342$; OLS $+140,7\%$), tiếp theo là uy tín shop, bảo hành $\ge 12$ tháng và nhóm shop/phí ship; trong khi đó doanh số cực kỳ tập trung (top 10% sản phẩm chiếm 87,2% lượt bán) và điểm 5,0 sao bị thổi phồng mạnh ở tin ít đánh giá. Mô hình hồi quy tuyến tính **OLS M2c (19 biến)** đạt $R^2 = 0,551$ trên tập test chính (`tap`) và $R^2 = 0,523$, sai số trung vị **37,5%** trên kịch bản shop mới (`tap_shop`), cân bằng tốt nhất giữa khả năng tổng quát hóa và giải thích định lượng so với Cây quyết định, Random Forest và Gradient Boosting.

- **Hạn chế:** dữ liệu quan sát tại hai thời điểm (phản ánh liên hệ thống kê, chưa phải nhân quả); lượt bán bị sàn làm tròn; thiếu biến phân cấp dòng flagship; tồn tại rò rỉ chéo nhẹ ở `tap_shop` khi chọn công thức trên tập train `tr`.
- **Hướng phát triển:** bổ sung thuộc tính phân cấp dòng sản phẩm, khuyến khích người bán nội địa niêm yết đầy đủ thông số thay vì đăng dàn trải, và tích hợp mô hình chấm giá vào dashboard tương tác.

---

## Tài liệu tham khảo

- **[1]** Lazada Việt Nam, *Dữ liệu danh mục và chi tiết sản phẩm tai nghe Bluetooth tự thu thập*. Link: https://www.lazada.vn (Truy cập ngày 13/11/2026 và 19/11/2026).
- **[2]** F. Pedregosa, G. Varoquaux, A. Gramfort, V. Michel, B. Thirion, et al., *Scikit-learn: Machine Learning in Python*, Journal of Machine Learning Research, vol. 12, pp. 2825–2830, 2011.
- **[3]** S. Seabold, J. Perktold, *Statsmodels: Econometric and Statistical Modeling with Python*, Proceedings of the 9th Python in Science Conference (SciPy), 2010.
- **[4]** P. Virtanen, R. Gommers, T. E. Oliphant, M. Haberland, T. Reddy, et al., *SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python*, Nature Methods, vol. 17, pp. 261–272, 2020.

---

## Phụ lục phân công nhiệm vụ

| STT | Thành viên | Nhiệm vụ |
|---:|---|---|
| 1 | [Thành viên 1] | Thu thập dữ liệu Lazada (2 đợt), đánh giá 6 tiêu chí chất lượng, làm sạch dữ liệu (NB 01), kiểm định tương quan & ANOVA 1/2 yếu tố + độ vững (NB 03), tổng hợp báo cáo. |
| 2 | [Thành viên 2] | Thiết kế bảng đặc trưng ABT & Pipeline chống rò rỉ (NB 04), xây dựng khung OOP mô hình OLS & hộp đen Random Forest (NB 05), so sánh 3 họ mô hình (NB 06), xuất kết quả dự đoán. |
| 3 | [Thành viên 3] | Phân tích khám phá EDA 8 câu hỏi & 9 phát hiện có kiểm tra độ vững (NB 02), thiết kế trực quan hóa / dashboard, chuẩn bị slide thuyết trình và rà soát báo cáo. |
