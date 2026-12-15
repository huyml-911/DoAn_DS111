# GIỚI THIỆU

Người mua tai nghe Bluetooth trên Lazada thường gặp cùng một loại sản phẩm với mức giá chênh nhau nhiều lần, trong khi điểm sao gần như sản phẩm nào cũng cao. Đồ án đứng ở góc nhìn người mua để trả lời hai câu hỏi: yếu tố nào đi cùng giá và lượt bán, và một tin đăng có đang bán ở mức giá hợp lý hay không. Nhóm tự thu thập 1550 tin đăng trên Lazada Việt Nam trong hai đợt (13/11 và 19/11/2026), làm sạch còn 1498 tin, rồi phân tích thăm dò, kiểm định bằng tương quan Pearson, Spearman, Kendall và ANOVA, và xây mô hình hồi quy tuyến tính (OLS) dự đoán log giá, có mô hình hộp đen để kiểm chứng. Nhóm thương hiệu giải thích phần lớn nhất khác biệt về giá (η² = 0,344), điểm sao bị thổi phồng ở sản phẩm ít đánh giá, và giá hầu như không quyết định lượt bán. Mô hình OLS đạt R² 0,562 trên tập kiểm tra và 0,478 với các shop chưa gặp; từ đó nhóm đánh dấu những tin có giá cao hoặc thấp hơn hẳn mức dự đoán để người mua xem lại.

Bộ dữ liệu do nhóm tự thu thập từ các tin đăng công khai trên lazada.vn [1] bằng script do nhóm xây dựng; code thu thập, nhật ký chạy và dữ liệu thô được nộp kèm làm minh chứng. Đề tài do nhóm tự chọn, không dựa trên đề tài hay bộ dữ liệu có sẵn. Nhóm có sử dụng trợ lý AI Claude (Anthropic) để hỗ trợ viết và rà soát code (kể cả script thu thập dữ liệu, chạy qua tiện ích Claude in Chrome trên trình duyệt của nhóm), chuẩn bị dữ liệu cho dashboard và workbook, soạn bản nháp một số đoạn văn và đối chiếu số liệu trong báo cáo với kết quả chạy. Mọi kết quả đều do nhóm chạy lại, kiểm tra và chịu trách nhiệm; các thành viên giải thích được từng bước đã làm.

# MÔ TẢ BỘ DỮ LIỆU

Bộ dữ liệu do nhóm tự thu thập trên Lazada Việt Nam [1]. Đợt 1 (13/11/2026) lấy 444 sản phẩm với từ khóa "tai nghe bluetooth"; đợt 2 (19/11/2026) lấy thêm 1106 sản phẩm với 5 từ khóa về tai nghe không dây, nhét tai, chụp tai và true wireless. Mỗi sản phẩm được lấy qua hai bước: trang kết quả tìm kiếm (tên, giá, giá gốc, % giảm, lượt bán, điểm sao, nơi gửi, LazMall) và trang chi tiết (thông tin shop, số đánh giá, phí giao hàng, bảo hành, thông số kỹ thuật). Script nghỉ ngẫu nhiên 8–20 giây giữa hai sản phẩm và dừng khi gặp captcha, không tự giải hay né. Vì trình duyệt tự động bị captcha, nhóm chuyển sang script JavaScript đọc phần chữ hiển thị trong Chrome thật. Nhóm cũng cào lại 149 trang chi tiết bị quá thời gian chờ (lấy thêm được 116). Do lấy từ chữ trên thẻ sản phẩm, danh sách đợt 2 ban đầu thiếu mã sản phẩm, thương hiệu và LazMall, nên ngày 28–29/11 nhóm lấy lại theo đúng nguồn JSON của đợt 1 (khớp 788/1106 sản phẩm), rồi đồng nhất hai đợt (múi giờ, định dạng số, cách viết thương hiệu). Dữ liệu thô từng đợt, nhật ký chạy và ảnh chụp captcha được giữ làm minh chứng.

Bộ thô có **1550 dòng × 80 cột**. Sau khi làm sạch còn **1498 dòng × 66 cột** (441 dòng đợt 1, 1057 dòng đợt 2) của 333 shop: loại 37 dòng không có trang chi tiết, 1 linh kiện không phải tai nghe, 13 tin trùng và 1 tin giá cực đoan (Kinera Verdandi 77,2 triệu, 0 lượt bán, nhóm quyết định loại). Tập sạch có 55 cột số và 11 cột chữ; 19 cột còn ô trống. Thông số do shop tự khai được để trống kèm cờ `has_*`; ô trống chỉ được điền bằng trung vị bên trong bước mô hình, học từ tập huấn luyện. Bảng 1 mô tả 16 cột cốt lõi dùng trong phân tích; đủ 80 cột của bộ thô nằm trong từ điển dữ liệu nộp kèm.

**Bảng 1. Mười sáu cột cốt lõi của tập dữ liệu sạch (1498 dòng; phạm vi và % khuyết tính bằng code)**

| STT | Tên cột | Kiểu dữ liệu | Phạm vi | % khuyết | Giải thích |
|-----------|----------------------|------------|----------------------------------|-----------|----------------------------------|
| 1 | price | Số nguyên | 15.000 – 14.990.000; trung vị 223.439 đồng | 0 | Giá bán đang hiển thị (biến mục tiêu của mô hình, dùng log10) |
| 2 | discount_pct | Số thực | 0 – 91; trung vị 27 % | 0 | % giảm so với giá gốc hiển thị |
| 3 | sold_num | Số nguyên | 0 – 60.100; trung vị 25 lượt | 7,7 | Lượt bán hiển thị trên trang (0 là bán 0 thật) |
| 4 | rating_score | Số thực | 1 – 5; trung vị 4,9 sao | 34,2 | Điểm sao trung bình (trống khi chưa có đánh giá) |
| 5 | review_count | Số nguyên | 0 – 8.018; trung vị 4 lượt | 0 | Số lượt đánh giá |
| 6 | brand_group | Phân loại | 3 nhóm: Không thương hiệu (512); Thương hiệu nhỏ (503); Thương hiệu lớn (483) | 0 | Nhóm thương hiệu theo thông tin shop khai |
| 7 | product_group | Phân loại | 4 nhóm: Không dây (TWS) (1052); Chụp tai (234); Nhét tai (153); Hở tai / một bên (59) | 0 | Loại tai nghe |
| 8 | location_group | Phân loại | 4 nhóm: Nước ngoài (908); TP.HCM (342); Hà Nội (186); Tỉnh khác (62) | 0 | Nơi gửi hàng |
| 9 | is_lazmall | 0/1 | 0 (570), 1 (928) | 0 | Shop thuộc LazMall |
| 10 | positive_seller_rating | Số thực | 67 – 100; trung vị 96 % | 1,4 | % đánh giá tích cực của shop |
| 11 | ship_on_time_rate | Số thực | 61 – 100; trung vị 98 % | 13,1 | % đơn giao đúng hạn của shop |
| 12 | shop_age_years | Số thực | 3 – 15; trung vị 5 năm | 53,3 | Số năm shop hoạt động |
| 13 | shipping_fee | Số nguyên | 0 – 1.928.000; trung vị 32.700 đồng | 7,2 | Phí giao hàng tiêu chuẩn |
| 14 | bluetooth_version_num | Số thực | 3 – 6; trung vị 5,3 | 24,4 | Phiên bản Bluetooth khai trên trang |
| 15 | battery_hours_clean | Số thực | 2 – 100; trung vị 14 giờ | 70,8 | Thời lượng pin khai (đã bỏ giá trị phi lý) |
| 16 | warranty_months | Số thực | 0 – 24; trung vị 0 tháng | 1 | Số tháng bảo hành (0 = không bảo hành) |

Giá lệch phải rất mạnh (từ 15 nghìn đến 14,99 triệu đồng) nên mọi phân tích về giá dùng log10 của giá; 20 tin có giá ngoài ngưỡng IQR được gắn cờ `price_outlier` nhưng vẫn giữ lại. Các thông số kỹ thuật do shop tự khai nên khuyết nhiều (pin khuyết 70,8%, Bluetooth 24,4%); việc shop có khai hay không cũng là thông tin, nên mô hình dùng thêm cờ `has_battery`, `has_bluetooth` bên cạnh giá trị.

# PHƯƠNG PHÁP PHÂN TÍCH

Đề tài đi theo chuỗi các bước ở Hình 1: thu thập; làm sạch và đánh giá 6 tiêu chí chất lượng (Duy nhất, Hợp lệ, Nhất quán đạt 100% sau làm sạch; Đầy đủ tăng từ 82,6% lên 85,6%; Chính xác từ 93,8% lên 95,8%; Kịp thời 60,7%, vẫn cần lưu ý vì hai đợt chụp ở hai ngày khác nhau); phân tích thăm dò song song với kiểm định thống kê, cả hai đều kiểm tra độ vững theo đợt; chốt biến; tạo bảng đặc trưng (1498 dòng, 28 biến đầu vào theo góc nhìn người mua); chọn công thức OLS bằng cross-validation theo shop; so với các mô hình đối chứng; đánh giá trên tập test một lần; ứng dụng chấm giá cho người mua.

![Hình 1. Quy trình thực hiện đề tài.](../../bao_cao/hinh/hinh_00_quy_trinh.png){width=14cm}

Phần mô hình được viết theo hướng đối tượng trong `src/mo_hinh_gia.py`: `BienSo` khai báo từng biến; `MauCongThuc` lưu một công thức (danh sách biến, phiên bản) ra JSON; `KhoCongThuc` quản lý các phiên bản từ M0 đến M2c và ghi nhật ký thí nghiệm; lớp trừu tượng `MoHinhGia` có hai lớp con `HoiQuyTuyenTinh` (OLS, mô hình chính) và `HopDen` (Random Forest kiểm chứng). Mô hình cuối được lưu và nạp lại, cho dự đoán khớp mô hình gốc.

Để tránh rò rỉ dữ liệu, nhóm bỏ giá gốc (ρ = 0,944 với giá, vì giá = giá gốc × (1 − % giảm)); chia train/test trước mọi bước học theo hai cách: `tap` (1198/300, phân tầng theo thương hiệu × đợt) và `tap_shop` (1191/307, không shop nào ở cả hai tập, vì một shop chiếm 18,6% mẫu); điền thiếu, chuẩn hóa và mã hóa one-hot đặt trong `Pipeline` nên chỉ học từ phần train của từng fold. Công thức và tham số được chọn bằng CV theo shop; tập test chỉ dùng một lần.

# PHÂN TÍCH THĂM DÒ

Phân tích thăm dò làm trên 1498 sản phẩm (1382 sản phẩm có số liệu lượt bán), không điền giá trị khuyết, và mỗi phát hiện đều được kiểm tra lại riêng trong từng đợt. Mục này nêu 4 phát hiện chính trong 9 phát hiện của notebook 02.

**Giá, lượt bán lệch phải và doanh số rất tập trung.** Giá có trung bình khoảng 432 nghìn nhưng trung vị chỉ khoảng 223 nghìn; lượt bán trung bình khoảng 516 nhưng trung vị 25. Vì vậy nhóm so sánh bằng trung vị và dùng thang log10. 10% sản phẩm bán chạy nhất chiếm 87,2% tổng lượt bán (hệ số Gini khoảng 0,91); shop có nhiều sản phẩm nhất (278 sản phẩm, 18,6% mẫu) lại có 79% sản phẩm bán 0 (Hình 2). Ở cấp shop, 5 trong 308 shop có số liệu chiếm 61,1% lượt bán; phát hiện này giữ ở cả hai đợt (top 10% sản phẩm chiếm 81–87% lượt bán).

![Hình 2. Mức độ tập trung lượt bán theo sản phẩm và theo shop.](../../bao_cao/hinh/hinh_02_tap_trung_doanh_so.png){width=11cm}

**Thương hiệu lớn đắt hơn khoảng 3,2 lần nhưng không bán nhiều hơn.** Giá trung vị của thương hiệu lớn là 476 nghìn, so với 147 nghìn của hàng không thương hiệu, nhưng lượt bán trung vị chỉ 25 so với 31,5; thương hiệu nhỏ thấp nhất với 17 (Hình 3). LazMall không đồng nghĩa với cao cấp: thương hiệu nhỏ có 84% là shop LazMall nhưng giá trung vị chỉ khoảng 170 nghìn.

![Hình 3. Phân phối giá, lượt bán và % giảm theo nhóm thương hiệu.](../../bao_cao/hinh/hinh_04_so_sanh_nhom_thuong_hieu.png){width=15cm}

**Điểm sao bị thổi phồng khi ít đánh giá.** 76% sản phẩm có 1–9 đánh giá đạt tròn 5,0 sao, so với chỉ 10% ở nhóm từ 200 đánh giá, nơi điểm hội tụ về khoảng 4,8 (Hình 4). Điểm sao còn tương quan âm với lượt bán (Spearman −0,25), trong khi số lượt đánh giá (0,84) gắn chặt hơn nhiều.

![Hình 4. Tỉ lệ đạt tròn 5,0 sao và điểm từng sản phẩm theo số lượt đánh giá.](../../bao_cao/hinh/hinh_05_diem_sao_theo_so_danh_gia.png){width=14cm}

**Giá và mức giảm giá không quyết định lượt bán.** Giá chỉ tương quan âm yếu với lượt bán (Spearman −0,17); chỉ nhóm rẻ nhất (đến 124 nghìn) bán tốt hơn rõ, với lượt bán trung vị 64,5 so với 9–18 ở ba nhóm giá còn lại (Hình 5). Khi tính riêng từng đợt, tương quan này gần bằng 0 (+0,05 ở đợt 1, −0,00 ở đợt 2): chiều âm chung đến từ việc đợt 1 vừa rẻ hơn vừa ít sản phẩm bán 0 hơn. % giảm gắn với giá (Spearman −0,45: hàng giảm sâu là hàng rẻ) và dồn bất thường ở đúng 50% và 23%, nên nhãn giảm giá lớn chủ yếu là cách trình bày giá của hàng rẻ.

![Hình 5. Giá và lượt bán theo nhóm thương hiệu (trái), lượt bán trung vị theo tứ phân vị giá (phải).](../../bao_cao/hinh/hinh_03_gia_va_luot_ban.png){width=14cm}

Các phát hiện vững qua hai đợt là chênh giá theo thương hiệu, điểm sao bị thổi phồng khi ít đánh giá, lượt bán gắn chặt với số đánh giá và doanh số tập trung; quan hệ giữa giá, % giảm và lượt bán thì không vững. Đây là quan hệ tương quan, chưa phải nhân quả; lượt bán là số tích lũy và bị Lazada làm tròn (ví dụ "7.9K"), và sản phẩm bán 0 tập trung ở đợt 2 (40% so với 5% ở đợt 1).

# KẾT QUẢ PHÂN TÍCH

## Kiểm định tương quan và ANOVA

Nhóm tính cả ba hệ số Pearson, Spearman và Kendall (Hình 6). Log giá tương quan khá mạnh với giờ pin (ρ = 0,529), trung bình với % đánh giá tích cực của shop (0,488) và phiên bản Bluetooth (0,410), âm với % giảm giá (−0,450); giá và lượt bán chỉ tương quan âm yếu (ρ = −0,168) và mất hẳn trong từng đợt. Ba hệ số cho thấy chỗ khác nhau quan trọng: điểm sao – lượt bán có Pearson dương (r = +0,069) nhưng Spearman âm (ρ = −0,248), vì 31 sản phẩm dưới 4 sao kéo đường thẳng; bảo hành – giá có r = +0,21 nhưng ρ = −0,056 do quan hệ hình chữ U, nên bảo hành được đưa vào mô hình dưới dạng nhóm.

![Hình 6. Ma trận tương quan Pearson, Spearman và Kendall giữa 12 biến định lượng.](../../bao_cao/hinh/hinh_07_heatmap_pearson_spearman_kendall.png){width=16cm}

Mười kiểm định ANOVA một yếu tố (`stats.f_oneway` với các nhóm tự tách, đối chiếu Kruskal–Wallis, Tukey HSD) cho kết quả ở Hình 7 (bảng đầy đủ ở Phụ lục, Bảng PL2). Nhóm thương hiệu khác biệt lớn về giá (F = 391,9; η² = 0,344), vững ở mọi tập con; LazMall ở mức trung bình (η² = 0,068); với lượt bán, nơi gửi (η² = 0,077) và mức khai thông tin (0,053) có hiệu ứng vững qua hai đợt, còn mức giảm giá (0,137) giảm còn 0,051 khi bỏ một shop lớn. LazMall không liên quan đến lượt bán (p = 0,34). Hiệu chỉnh Bonferroni cho 10 kiểm định không làm đổi kết luận nào. ANOVA hai yếu tố cho thấy tương tác thương hiệu × LazMall có ý nghĩa (F = 20,1): LazMall đắt hơn ở hàng không thương hiệu, rẻ hơn ở thương hiệu nhỏ và không khác ở thương hiệu lớn; tương tác nguồn hàng × mức khai thông tin (F = 13,78) cho thấy ở hàng trong nước, khai càng nhiều thông số thì lượt bán càng cao. Tương tác thương hiệu × LazMall chỉ có ý nghĩa ở đợt 1, nên độ lớn của nó cần đọc thận trọng (Hình 8).

![Hình 7. Kết quả 10 kiểm định ANOVA một yếu tố.](../../bao_cao/hinh/hinh_08_ket_qua_10_anova.png){width=12cm}

![Hình 8. Tương tác giữa nhóm thương hiệu và LazMall lên log giá (ANOVA hai yếu tố).](../../bao_cao/hinh/hinh_09_tuong_tac_thuong_hieu_lazmall.png){width=10cm}

## Mô hình dự đoán giá

Mục tiêu là log10(giá), nên hệ số b đọc thành giá thay đổi (10^b − 1) × 100%. Trên tập train, nhóm thử các công thức từ mốc M0, chỉ thương hiệu (M1, CV theo shop 0,315), đầy đủ 28 biến (M2, 0,555) đến M2c: bỏ biến không có ý nghĩa theo F-test HC3 và chặn phí ship ở 100 nghìn để tránh ngoại suy (giá dự đoán lớn nhất trên train giảm từ 10,8 xuống 2,9 triệu). **M2c (21 biến)** có CV theo shop cao nhất (0,573). Giữ các biến khác như nhau, thương hiệu lớn đắt hơn hàng không thương hiệu 131,4%, hàng không thương hiệu mượn tên hãng lớn đắt hơn 116,3%, bảo hành từ 12 tháng đắt hơn 57,3%, mỗi phiên bản Bluetooth thêm 20,0%, có chống ồn thêm 19,1%, mỗi điểm % shop tích cực thêm 8,8%, còn mỗi điểm % giảm đi kèm giá thấp hơn 0,9% (Hình 9). Phần dư có đuôi dày và phương sai không đồng nhất (Breusch–Pagan p ≈ 0), nên p-value dùng sai số chuẩn HC3; không có đa cộng tuyến (VIF lớn nhất 2,44). Kiểm tra độ nhạy: khi bỏ 15 dòng giá ngoại lai trong train hoặc bỏ biến phí ship, cả 8 biến cốt lõi giữ nguyên dấu và vẫn có ý nghĩa (p ≤ 0,0312). Nested CV theo shop (lọc biến ngay trong từng fold) cho 0,528, nằm trong khoảng 0,482 – 0,571.

![Hình 9. Hệ số OLS M2c đọc theo % thay đổi giá (khoảng tin cậy 95%, HC3).](../../bao_cao/hinh/hinh_10_he_so_ols_m2c.png){width=10.5cm}

**Bảng 2. So sánh các mô hình trên cùng 21 biến (R² trên thang log10)**

| Mô hình | CV theo shop | Test `tap` | Test `tap_shop` (shop mới) | Sai số trung vị (shop mới) |
|---------------------------|-----------:|----------:|-------------------------:|-------------------------:|
| **Hồi quy OLS M2c (chính)** | 0,573 | 0,562 | **0,478** | 61,3% |
| Cây quyết định (sâu 7) | 0,430 | 0,612 | −0,105 | 61,6% |
| Gradient Boosting (300 cây) | **0,597** | 0,707 | 0,425 | 55,7% |
| Random Forest (kiểm chứng) | 0,569 | 0,705 | 0,474 | 47,5% |

Trên tập test `tap`, M2c đạt R² 0,562 với sai số trung vị 45,7% giá, so với 93,5% của mốc dự đoán bằng giá trung bình. Mô hình có xu hướng kéo giá về giữa: hàng rất rẻ bị đoán cao lên, hàng rất đắt bị đoán thấp xuống (Hình 10).

![Hình 10. Giá thật so với giá dự đoán của OLS M2c trên tập test.](../../bao_cao/hinh/hinh_11_test_gia_that_va_du_doan.png){width=10.5cm}

Mô hình cây đạt điểm cao khi gặp lại shop đã thấy nhưng tụt mạnh với shop mới (Bảng 2). Gradient Boosting chỉ hơn OLS 0,025 ở CV theo shop, chưa tới ngưỡng 0,03 đặt trước, nên nhóm giữ OLS vì giải thích được bằng hệ số. OLS có R² cao nhất với shop mới nhưng sai số trung vị % kém hơn Gradient Boosting và Random Forest; sai số lớn nhất ở hai đầu giá (trên 455 nghìn: 68,2%; đến 124 nghìn: 52,8%). Ba mô hình cùng xếp thương hiệu, % shop tích cực và phí ship lên đầu (tương quan thứ hạng permutation importance 0,76 – 0,91). Hình 11 cho thấy vì sao phải chia theo shop: CV ngẫu nhiên đánh giá mô hình cây quá cao so với CV theo shop.

![Hình 11. R² CV ngẫu nhiên và CV theo shop của 3 kiểu mô hình trên train.](../../bao_cao/hinh/hinh_12_so_sanh_3_mo_hinh_cv.png){width=11cm}

## Ứng dụng và khuyến nghị cho người mua

Giá dự đoán ngoài mẫu (5-fold) cho 1498 tin có sai số trung vị 41,8%. Tỉ số giá thật / giá dự đoán ≥ 2 đánh dấu 181 tin "đắt hơn hẳn", đứng đầu là các mẫu cao cấp chính hãng (như AirPods Max 2) vì dữ liệu không có thông tin dòng sản phẩm; tỉ số ≤ 0,5 đánh dấu 155 tin "rẻ hơn hẳn", ví dụ tin "Wh-1000XM5" giá 250 nghìn trong khi mô hình dự đoán khoảng 1,19 triệu. Khuyến nghị cho người mua:

- Xem số lượt đánh giá thay vì điểm sao khi sản phẩm ít đánh giá: 76% sản phẩm có 1–9 đánh giá đạt tròn 5,0 sao.
- Cảnh giác tin mượn tên hãng lớn (54 tin, giá trung vị khoảng 365 nghìn nhưng lượt bán trung vị 9,5) và nhãn "-50%", vốn chủ yếu là cách trình bày giá của hàng rẻ.
- Với thương hiệu lớn nên chọn LazMall: giá gần như shop thường (490 so với 469 nghìn) nhưng lượt bán trung vị 32 so với 7.
- Ưu tiên tin khai đủ thông số; chỉ bảo hành từ 12 tháng mới đi kèm mức giá cao hơn rõ (+57,3%), bảo hành 1–11 tháng không khác không bảo hành.
- Dùng nhãn "đắt/rẻ hơn hẳn" để xem kỹ tin (ảnh thật từ người mua, uy tín shop), không coi là kết luận tin bán sai giá: mô hình chỉ giải thích khoảng 56% biến động log giá và không thấy chất lượng thật.

## Dashboard Power BI và workbook

Dashboard Power BI có ba trang: thị trường, yếu tố đi cùng giá và lượt bán, và "giá này có hợp lý không" (lọc ra 181 tin đắt và 155 tin rẻ hơn hẳn, Hình 12). Dữ liệu được Python xuất theo mô hình hình sao (một bảng sự kiện 1498 sản phẩm, tám bảng phân loại). Nhóm đối chiếu 9 chỉ số ở 8 ngữ cảnh lọc: số do Power BI tính khớp Python ở 72/72 phép so. Workbook Excel 13 sheet tập hợp từ điển dữ liệu, nhật ký làm sạch, kết quả kiểm định và hệ số mô hình.

![Hình 12. Trang "Giá này có hợp lý không?" của dashboard.](../../bao_cao/hinh/dashboard_trang3.png){width=13cm}

# KẾT LUẬN

Đồ án phân tích 1498 tin đăng tai nghe Bluetooth trên Lazada do nhóm tự thu thập, đi từ đánh giá chất lượng, làm sạch, thăm dò, kiểm định đến mô hình dự đoán giá viết theo hướng đối tượng. Thương hiệu là yếu tố đi cùng giá mạnh nhất (η² = 0,344; thương hiệu lớn đắt hơn khoảng 131,4% khi các yếu tố khác như nhau), tiếp theo là uy tín và loại shop, bảo hành từ 12 tháng. Doanh số rất tập trung, điểm 5,0 sao bị thổi phồng ở tin ít đánh giá, và giá hay mức giảm giá hầu như không quyết định lượt bán. Mô hình OLS M2c giải thích khoảng 56% biến động log giá trên tập test, khoảng 48% với shop mới, và được giữ thay cho Gradient Boosting vì phần hơn của mô hình này chưa tới ngưỡng đặt trước. Hạn chế chính: kết quả là liên hệ, không phải nhân quả; dữ liệu chụp ở hai thời điểm; mô hình không biết dòng sản phẩm cao cấp hay phổ thông nên định giá thấp các mẫu cao cấp. Hướng phát triển là bổ sung thông tin dòng sản phẩm và thu thập thêm nhiều shop.

# TÀI LIỆU THAM KHẢO

[1] Lazada Việt Nam, danh mục và trang chi tiết sản phẩm tai nghe Bluetooth do nhóm tự thu thập, https://www.lazada.vn, truy cập 13/11/2026 và 19/11/2026.

[2] F. Pedregosa, G. Varoquaux, A. Gramfort, V. Michel, B. Thirion et al., "Scikit-learn: Machine Learning in Python", *Journal of Machine Learning Research*, vol. 12, pp. 2825–2830, 2011.

[3] S. Seabold, J. Perktold, "Statsmodels: Econometric and Statistical Modeling with Python", *Proceedings of the 9th Python in Science Conference (SciPy)*, 2010.

[4] P. Virtanen, R. Gommers, T. E. Oliphant, M. Haberland, T. Reddy et al., "SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python", *Nature Methods*, vol. 17, pp. 261–272, 2020.

[5] W. McKinney, "Data Structures for Statistical Computing in Python", *Proceedings of the 9th Python in Science Conference (SciPy)*, pp. 56–61, 2010.

[6] Slide bài giảng môn DS111 – Phân tích dữ liệu, Bài 01–05.

# PHỤ LỤC PHÂN CÔNG NHIỆM VỤ

Nhóm 30, lớp DS111.R11, ngành Khoa học máy tính (KHMT).

| STT | Thành viên | MSSV | Nhiệm vụ |
|----------:|-----------------|-----------|----------------------------------|
| 1 | Đào Xuân Minh Trí | 24521826 | Viết lại notebook làm sạch và EDA (01, 02); bổ sung notebook 04, bản đầu notebook 05, 06; dashboard Power BI và đối chiếu số; mục 5.4; kịch bản demo; công cụ kiểm tra tiến độ, README. Làm thay Trí Phan: gộp bộ hỏi–đáp, phân tích bổ sung I1, I2 (notebook 07). |
| 2 | Phan Minh Trí | 24521843 | Kiểm định tương quan và ANOVA (notebook 03); cải tiến mô hình (notebook 05, 06); báo cáo mục 3, 5.1–5.3 (kết quả và khuyến nghị cho người mua), mục 6. |
| 3 | Lê Minh Huy | 24520667 | Viết scraper và thu thập dữ liệu 2 đợt; chạy lại notebook 01–03, notebook 04 (chuẩn bị đặc trưng); báo cáo mục 1, 2, 4 và hình quy trình; rà workbook; gộp slide. |

# PHỤ LỤC BẢNG SỐ LIỆU

**Bảng PL1. Kết quả 10 kiểm định ANOVA một yếu tố (ANOVA và Kruskal–Wallis cùng kết luận ở cả 10 giả thuyết)**

| Mã | Giả thuyết kiểm định | $n$ | $F$ | $p$-value | $\eta^2$ | Kết luận chính (Tukey HSD & độ vững) |
|-----------|-------------------------------|----------:|----------:|----------:|----------:|----------------------------------|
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
