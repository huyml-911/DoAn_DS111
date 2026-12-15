<!-- Bản nháp mục 5.1–5.2 – người phụ trách: Trí Phan.
     Nguồn: bản Trí Phan gửi qua Zalo 15/12 (giữ nguyên ở docs/tri_phan_zip_15_12/), viết trên dữ liệu cũ 1499 dòng.
     15/12 Claude (phiên Trí Đào) thay toàn bộ số theo dữ liệu 1498 dòng (đã bỏ tin Kinera, A4) và sửa các câu kết luận bị đổi.
     Mọi số lấy từ output notebook 03, 05, 06 và bao_cao/bang/, Model/so_sanh_3_mo_hinh.csv. Trí Phan cần đọc lại và sửa thành lời của mình.
     Hình dùng bản trong bao_cao/hinh/ (đã vẽ lại 15/12), KHÔNG dùng 6 hình trong file zip (vẽ trên dữ liệu cũ).
     Mục 5.3 (khuyến nghị) ở muc5_3_khuyen_nghi.md; mục 5.4 ở muc5_4_dashboard_workbook.md.
     Lưu ý độ dài: cả báo cáo 5–10 trang; mục này đang dài (2 bảng + 6 hình), khi đổ vào Word có thể phải bớt hình 07, 12 hoặc rút gọn bảng. -->

## 5.1 Kiểm định thống kê: tương quan và ANOVA

Các phát hiện từ EDA được kiểm chứng bằng cả ba hệ số tương quan (**Pearson $r$, Spearman $\rho$, Kendall $\tau$**, mức $\alpha = 0,05$), **10 kiểm định ANOVA một yếu tố** (`stats.f_oneway`, đối chiếu phi tham số Kruskal–Wallis và Levene), hậu nghiệm **Tukey HSD**, **ANOVA hai yếu tố** (tổng bình phương loại II) và kiểm tra độ vững trên 4 tập con (đợt 1, đợt 2, bỏ shop lớn nhất chiếm 18,6% mẫu, bỏ 20 dòng giá ngoại lai).

### 5.1.1 Tương quan theo ba phương pháp

![Hình 07. Ba ma trận tương quan Pearson, Spearman và Kendall giữa 12 biến định lượng chính.](../hinh/hinh_07_heatmap_pearson_spearman_kendall.png)
_Hình 07. Ba ma trận tương quan Pearson ($r$), Spearman ($\rho$) và Kendall ($\tau$) giữa 12 biến định lượng chính._

- **Nhóm biến gắn với giá (`log_price`):** tương quan khá mạnh với giờ pin ($\rho = +0,529$; $n = 438$), trung bình với % đánh giá tích cực của shop ($+0,488$), phiên bản Bluetooth ($+0,410$), điểm sao ($+0,308$), và tương quan âm với % giảm giá ($-0,450$), tuổi shop ($-0,30$). Liên hệ giá – lượt bán rất yếu ($\rho = -0,168$) và biến mất khi xét riêng từng đợt ($+0,053$ ở đợt 1; $-0,002$ ở đợt 2, đều không có ý nghĩa).
- **Hai trường hợp các hệ số khác dấu (lý do cần so sánh 3 hệ số):**
  1. _Điểm sao – lượt bán:_ Pearson dương yếu ($r = +0,069$; $p = 0,041$) nhưng Spearman/Kendall âm ($\rho = -0,248$; $\tau = -0,174$; $p < 10^{-11}$) do 31 sản phẩm dưới 4,0 sao kéo đường thẳng lên; bỏ 31 dòng này Pearson đổi dấu thành $-0,111$ (sản phẩm 5,0 sao bán trung vị 28 so với 127 ở nhóm dưới 5,0 sao).
  2. _Bảo hành – giá:_ $r = +0,21$ nhưng $\rho = -0,056$ do quan hệ **chữ U** (0 tháng: 241 nghìn; 1–11 tháng: 131 nghìn; $\ge 12$ tháng: 640 nghìn) $\rightarrow$ bảo hành đưa vào mô hình ở dạng nhóm (`warranty_group`).

### 5.1.2 ANOVA một yếu tố, ANOVA hai yếu tố và độ vững

![Hình 08. Kết quả 10 kiểm định ANOVA một yếu tố.](../hinh/hinh_08_ket_qua_10_anova.png)
_Hình 08. Kết quả 10 kiểm định ANOVA một yếu tố (`-log10(p-value)`)._

| Mã | Giả thuyết kiểm định | $n$ | $F$ | $p$-value | $\eta^2$ | Kết luận chính (Tukey HSD & độ vững) |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **H1** | `log Giá` ~ Nhóm thương hiệu | 1.498 | 391,89 | 1,4e-137 | **0,344** | **Lớn (vững):** TH lớn gấp ~3,8× không TH; ~3,2× TH nhỏ |
| **H2** | `log Giá` ~ LazMall / thường | 1.498 | 109,91 | 7,3e-25 | 0,068 | Trung bình khi xét riêng (xem tương tác C.2) |
| **H3** | `log Giá` ~ Loại tai nghe | 1.498 | 5,73 | 6,7e-04 | 0,011 | Có ý nghĩa nhưng hiệu ứng nhỏ |
| **H4** | `log Lượt bán` ~ Thương hiệu | 1.382 | 7,86 | 4,0e-04 | 0,011 | Rất nhỏ (không vững khi bỏ shop lớn, $p = 0,83$) |
| **H5** | `log Lượt bán` ~ LazMall | 1.382 | 0,92 | 0,339 | 0,001 | Không có khác biệt có ý nghĩa |
| **H6** | `log Lượt bán` ~ Nơi gửi hàng | 1.382 | 38,10 | 1,2e-23 | **0,077** | **Trung bình (vững):** nước ngoài thấp nhất; TP.HCM/tỉnh khác cao nhất |
| **H7** | `log Lượt bán` ~ Loại tai nghe | 1.382 | 6,62 | 1,9e-04 | 0,014 | Có ý nghĩa nhưng hiệu ứng nhỏ |
| **H8** | `log Lượt bán` ~ Mức giảm giá | 1.382 | 54,87 | 5,7e-43 | 0,137 | 21–40% thấp nhất (do 1 shop lớn; bỏ shop $\eta^2 = 0,051$) |
| **H9** | `log Lượt bán` ~ Khai thông tin | 1.382 | 38,72 | 4,3e-17 | **0,053** | **Vững:** khai nhiều (4–5) bán cao hơn vừa (3) và ít (0–2) |
| **H10** | `Điểm sao` ~ Nhóm thương hiệu | 986 | 7,95 | 3,8e-04 | 0,016 | TH lớn cao hơn không TH (+0,127) và TH nhỏ (+0,100) |

_Bảng 1. Tóm tắt 10 kiểm định ANOVA một yếu tố (ANOVA và Kruskal–Wallis cùng kết luận ở cả 10 giả thuyết)._

![Hình 09. Biểu đồ tương tác giữa nhóm thương hiệu và loại shop lên log giá.](../hinh/hinh_09_tuong_tac_thuong_hieu_lazmall.png)
_Hình 09. ANOVA hai yếu tố (C.2): tương tác giữa nhóm thương hiệu và LazMall lên `log Giá` ($F = 20,08$; $p < 0,0001$)._

- **ANOVA hai yếu tố C.1 – lượt bán ~ nguồn hàng × mức khai thông tin:** tương tác có ý nghĩa ($F = 13,78$; $p < 0,0001$; vững ở cả 2 đợt). Ở hàng trong nước ($n = 557$), khai càng nhiều thông số bán càng cao (`log_sold`: 1,29 $\rightarrow$ 1,58 $\rightarrow$ 2,00; $F = 23,74$; $p < 10^{-9}$); hàng nước ngoài không theo thứ tự và 58% khai ít thông số.
- **ANOVA hai yếu tố C.2 – giá ~ thương hiệu × LazMall (Hình 09):** thương hiệu chi phối áp đảo ($F = 325,6$), tương tác có ý nghĩa ($F = 20,08$; $p < 0,0001$). Ảnh hưởng chính của LazMall cũng có ý nghĩa ($F = 5,46$; $p = 0,020$) nhưng là trung bình của các ảnh hưởng ngược chiều nên không đọc riêng. Xét trong từng nhóm: LazMall đắt hơn ở không thương hiệu (204 so với 125 nghìn), **rẻ hơn** ở thương hiệu nhỏ (167 so với 203 nghìn) và **không khác biệt** ở thương hiệu lớn (490 so với 469 nghìn, $p = 0,39$). Tương tác chỉ có ý nghĩa ở đợt 1 ($p = 0,021$), nên độ lớn cần đọc thận trọng. Bỏ 20 dòng giá ngoại lai gần như không đổi kết luận.

---

## 5.2 Mô hình dự đoán giá và so sánh 3 mô hình

### 5.2.1 Xây dựng mô hình OLS M2c và diễn giải hệ số theo %

Từ bảng đặc trưng ABT (1.498 dòng × 42 cột, 28 biến đầu vào theo góc nhìn người mua, loại `original_price` vì rò rỉ, $\rho = 0,944$ với giá), dữ liệu được chia 80/20 theo hai cách song song: `tap` (1.198/300, phân tầng thương hiệu × đợt) và `tap_shop` (1.191/307, **0 shop trùng**). Mục tiêu dự đoán là $\log_{10}(\text{giá})$, nên hệ số $b$ đọc thành phần trăm thay đổi giá: $(10^b - 1) \times 100\%$.

Trên tập train, nhóm thử các công thức bằng 5-fold CV (CV theo shop lặp 10 lần): mốc M0 (CV theo shop $-0,061$), cơ sở M1 chỉ có thương hiệu (0,315), đầy đủ M2 28 biến (0,555), rút gọn bằng F-test HC3 còn M2b 21 biến (0,570), và chặn trên phí vận chuyển ở 100 nghìn tạo **M2c (21 biến)** để tránh ngoại suy vô lý từ tin có phí ship 1,93 triệu (giá dự đoán lớn nhất trên train giảm từ 10,8 triệu xuống 2,9 triệu). **M2c** đạt CV tốt nhất (ngẫu nhiên 0,624; theo shop 0,573). Nested CV theo shop (lọc biến bên trong từng fold) cho 0,528 (0,482 – 0,571); điểm test `tap_shop` (0,478) còn thấp hơn mức này một chút.

![Hình 10. Hệ số hồi quy OLS M2c quy đổi theo % thay đổi giá.](../hinh/hinh_10_he_so_ols_m2c.png)
_Hình 10. Hệ số mô hình OLS M2c đọc theo % thay đổi giá (khoảng tin cậy 95%, sai số chuẩn bền HC3)._

- **Diễn giải hệ số OLS M2c theo % (các biến khác giữ nguyên, HC3):**
  - _Tăng giá mạnh nhất:_ **thương hiệu lớn** đắt hơn không thương hiệu **+131,4%** (~2,3 lần; KTC 95%: 109% – 157%); thương hiệu nhỏ **+12,7%**; **mượn tên hãng lớn** trong tiêu đề **+116,3%**; **bảo hành $\ge 12$ tháng** **+57,3%** (1–11 tháng không khác 0 tháng, $p = 0,63$). Phí ship chặn 100 nghìn (**+314,3%**) và nơi gửi TP.HCM (**+28,4%** so với nước ngoài) phản ánh loại shop, không đọc riêng từng biến.
  - _Thuộc tính kỹ thuật & shop:_ phiên bản Bluetooth (**+20,0%**/phiên bản); chống ồn ANC (**+19,1%**); nhét tai / chụp tai (**+21,2% / +19,1%** so với TWS); điểm sao (**+12,6%**/sao, $p = 0,023$); trang có khai giờ pin (**+12,5%**), có % giao đúng hạn (**+22,2%**); % shop tích cực (**+8,8%**/điểm). Ngược lại, % giảm giá đi kèm giá thấp hơn (**$-0,9\%$**/điểm %), lượt bán gấp 10 lần đi kèm giá thấp hơn 8,1% (liên hệ, không phải nhân quả).
- **Kiểm tra giả định & độ nhạy:** không đa cộng tuyến (VIF lớn nhất $= 2,44 < 5$). Phần dư đuôi dày (Jarque–Bera $= 193,1$) và phương sai không đồng nhất (Breusch–Pagan $= 174,0$; $p \approx 0$) $\rightarrow$ dùng sai số chuẩn bền **HC3** và ngưỡng tỉ số giá (2× / 0,5×) thay vì khoảng dự đoán chuẩn. Khi bỏ 15 dòng giá ngoại lai trong train ($R^2_{\text{hiệu chỉnh}}$ 0,646 $\rightarrow$ 0,654) hoặc bỏ `phi_ship_chan` ($R^2_{\text{hiệu chỉnh}} = 0,591$), cả 8 biến cốt lõi giữ nguyên dấu và $p \le 0,0312$.

### 5.2.2 Đánh giá trên tập test và so sánh 3 kiểu mô hình (+ hộp đen kiểm chứng)

Trên cùng 21 biến của M2c và cùng Pipeline chống rò rỉ, nhóm so **hồi quy tuyến tính OLS M2c** với **cây quyết định** (thử độ sâu 1–12 $\rightarrow$ chọn sâu 7, 45 lá), **Gradient Boosting** (lưới 8 tổ hợp $\rightarrow$ chọn 300 cây, tốc độ học 0,05, sâu 3) và hộp đen kiểm chứng **Random Forest** (notebook 05). Quy tắc chọn đặt trước: chỉ thay OLS nếu mô hình khác hơn ít nhất **0,03 $R^2$ ở CV theo shop**.

| Mô hình (cùng 21 biến M2c) | CV ngẫu nhiên | CV theo shop | Test `tap` ($R^2$ / RMSE log) | Test `tap_shop` ($R^2$ / RMSE log) | MAE log (`tap_shop`) | Sai số TV % (`tap_shop`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| M0 mốc (chỉ hệ số chặn) | $-0,004$ | $-0,061$ | 0,000 / 0,442 | 0,000 / 0,402 | 0,321 | 86,6% |
| **1. Hồi quy OLS M2c (chính) ★** | 0,624 | 0,573 | 0,562 / 0,293 | **0,478 / 0,290** | 0,232 | 61,3% |
| 2. Cây quyết định (sâu 7, 45 lá) | 0,603 | 0,430 | 0,612 / 0,275 | $-0,105$ / 0,422 | 0,303 | 61,6% |
| 3. Gradient Boosting (300 cây) | 0,714 | **0,597** | 0,707 / 0,239 | 0,425 / 0,305 | 0,237 | 55,7% |
| 4. Random Forest (kiểm chứng) | 0,706 | 0,569 | 0,705 / 0,240 | 0,474 / 0,291 | **0,224** | **47,5%** |

_Bảng 2. So sánh các mô hình trên train (CV 5-fold; theo shop lặp 10 lần) và trên tập test `tap` ($n = 300$), `tap_shop` ($n = 307$)._

![Hình 11. Giá thật so với dự đoán của OLS M2c trên tập test.](../hinh/hinh_11_test_gia_that_va_du_doan.png)
_Hình 11. Kết quả trên tập test của mô hình OLS M2c: giá thật so với dự đoán._

![Hình 12. So sánh R² CV ngẫu nhiên và CV theo shop của 3 kiểu mô hình.](../hinh/hinh_12_so_sanh_3_mo_hinh_cv.png)
_Hình 12. $R^2$ CV ngẫu nhiên và CV theo shop của 3 kiểu mô hình trên train (cho thấy hiệu ứng "nhớ shop" của mô hình cây)._

- **Kết luận chọn mô hình:** các mô hình cây đạt điểm cao ở CV ngẫu nhiên và `tap` (0,61–0,71) nhờ "nhớ" shop đã gặp, nhưng với shop mới (`tap_shop`) cây đơn tụt xuống $-0,105$ (kém cả lấy giá trung bình). Gradient Boosting hơn OLS **0,025** ở CV theo shop (0,597 so với 0,573) – gần nhưng **chưa tới** ngưỡng 0,03 đặt trước – nên **giữ OLS M2c**. Trên `tap_shop`, OLS có $R^2$ và RMSE log tốt nhất (0,478; 0,290), nhưng **không thắng mọi chỉ số**: Gradient Boosting và Random Forest có sai số trung vị % thấp hơn (55,7% và 47,5% so với 61,3%), tức đoán sát hơn ở sản phẩm điển hình nhưng sai lớn hơn ở một số sản phẩm khó. Ba mô hình đồng ý về các biến quan trọng nhất (thương hiệu, % shop tích cực, phí ship; tương quan thứ hạng permutation importance 0,76 – 0,91). Vì vậy chọn OLS M2c vì đúng quy tắc đặt trước và **giải thích được bằng hệ số**, không phải vì chính xác hơn hẳn với shop mới.
