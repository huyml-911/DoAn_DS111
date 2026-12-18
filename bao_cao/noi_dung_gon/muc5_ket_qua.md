<!-- BẢN GỌN. Rút từ bao_cao/noi_dung/muc5_ket_qua.md, muc5_3_khuyen_nghi.md (Trí Phan), muc5_4_dashboard_workbook.md (Trí Đào), bo_sung_i1_i2.md.
     Bỏ hình 09, 11, 12; bảng 10 ANOVA chuyển xuống phụ lục. Claude rút gọn 16/12; người phụ trách đọc lại. -->
# KẾT QUẢ PHÂN TÍCH

## Kiểm định tương quan và ANOVA

Nhóm tính cả ba hệ số Pearson, Spearman và Kendall (Hình 07). Log giá tương quan khá mạnh với giờ pin (ρ = 0,529), trung bình với % đánh giá tích cực của shop (0,488) và phiên bản Bluetooth (0,410), âm với % giảm giá (−0,450); giá và lượt bán chỉ tương quan âm yếu (ρ = −0,168) và mất hẳn trong từng đợt. Ba hệ số cho thấy chỗ khác nhau quan trọng: điểm sao – lượt bán có Pearson dương (r = +0,069) nhưng Spearman âm (ρ = −0,248), vì 31 sản phẩm dưới 4 sao kéo đường thẳng; bảo hành – giá có r = +0,21 nhưng ρ = −0,056 do quan hệ hình chữ U, nên bảo hành được đưa vào mô hình dưới dạng nhóm.

![Hình 07](../hinh/hinh_07_heatmap_pearson_spearman_kendall.png){width=16cm}

**Hình 07.** Ma trận tương quan Pearson, Spearman và Kendall giữa 12 biến định lượng

Mười kiểm định ANOVA một yếu tố (`stats.f_oneway` với các nhóm tự tách, đối chiếu Kruskal–Wallis, Tukey HSD) cho kết quả ở Hình 08 (bảng đầy đủ ở Phụ lục, Bảng PL2). Nhóm thương hiệu khác biệt lớn về giá (F = 391,9; η² = 0,344), vững ở mọi tập con; LazMall ở mức trung bình (η² = 0,068); với lượt bán, nơi gửi (η² = 0,077) và mức khai thông tin (0,053) có hiệu ứng vững qua hai đợt, còn mức giảm giá (0,137) giảm còn 0,051 khi bỏ một shop lớn. LazMall không liên quan đến lượt bán (p = 0,34). Hiệu chỉnh Bonferroni cho 10 kiểm định không làm đổi kết luận nào. ANOVA hai yếu tố cho thấy tương tác thương hiệu × LazMall có ý nghĩa (F = 20,1): LazMall đắt hơn ở hàng không thương hiệu, rẻ hơn ở thương hiệu nhỏ và không khác ở thương hiệu lớn; tương tác nguồn hàng × mức khai thông tin (F = 13,78) cho thấy ở hàng trong nước, khai càng nhiều thông số thì lượt bán càng cao. Tương tác thương hiệu × LazMall chỉ có ý nghĩa ở đợt 1, nên độ lớn của nó cần đọc thận trọng (Hình 09).

![Hình 08](../hinh/hinh_08_ket_qua_10_anova.png){width=12cm}

**Hình 08.** Kết quả 10 kiểm định ANOVA một yếu tố

![Hình 09](../hinh/hinh_09_tuong_tac_thuong_hieu_lazmall.png){width=10cm}

**Hình 09.** Tương tác giữa nhóm thương hiệu và LazMall lên log giá (ANOVA hai yếu tố)

## Mô hình dự đoán giá

Mục tiêu là log10(giá), nên hệ số b đọc thành giá thay đổi (10^b − 1) × 100%. Trên tập train, nhóm thử các công thức từ mốc M0, chỉ thương hiệu (M1, CV theo shop 0,315), đầy đủ 28 biến (M2, 0,555) đến M2c: bỏ biến không có ý nghĩa theo F-test HC3 và chặn phí ship ở 100 nghìn để tránh ngoại suy (giá dự đoán lớn nhất trên train giảm từ 10,8 xuống 2,9 triệu). **M2c (21 biến)** có CV theo shop cao nhất (0,573). Giữ các biến khác như nhau, thương hiệu lớn đắt hơn hàng không thương hiệu 131,4%, hàng không thương hiệu mượn tên hãng lớn đắt hơn 116,3%, bảo hành từ 12 tháng đắt hơn 57,3%, mỗi phiên bản Bluetooth thêm 20,0%, có chống ồn thêm 19,1%, mỗi điểm % shop tích cực thêm 8,8%, còn mỗi điểm % giảm đi kèm giá thấp hơn 0,9% (Hình 10). Phần dư có đuôi dày và phương sai không đồng nhất (Breusch–Pagan p ≈ 0), nên p-value dùng sai số chuẩn HC3; không có đa cộng tuyến (VIF lớn nhất 2,44). Kiểm tra độ nhạy: khi bỏ 15 dòng giá ngoại lai trong train hoặc bỏ biến phí ship, cả 8 biến cốt lõi giữ nguyên dấu và vẫn có ý nghĩa (p ≤ 0,0312). Nested CV theo shop (lọc biến ngay trong từng fold) cho 0,528, nằm trong khoảng 0,482 – 0,571.

![Hình 10](../hinh/hinh_10_he_so_ols_m2c.png){width=10.5cm}

**Hình 10.** Hệ số OLS M2c đọc theo % thay đổi giá (khoảng tin cậy 95%, HC3)

| Mô hình | CV theo shop | Test `tap` | Test `tap_shop` (shop mới) | Sai số trung vị (shop mới) |
|---|---:|---:|---:|---:|
| **Hồi quy OLS M2c (chính)** | 0,573 | 0,562 | **0,478** | 61,3% |
| Cây quyết định (sâu 7) | 0,430 | 0,612 | −0,105 | 61,6% |
| Gradient Boosting (300 cây) | **0,597** | 0,707 | 0,425 | 55,7% |
| Random Forest (kiểm chứng) | 0,569 | 0,705 | 0,474 | 47,5% |

**Bảng 2. So sánh các mô hình trên cùng 21 biến (R² trên thang log10)**

Trên tập test `tap`, M2c đạt R² 0,562 với sai số trung vị 45,7% giá, so với 93,5% của mốc dự đoán bằng giá trung bình. Mô hình có xu hướng kéo giá về giữa: hàng rất rẻ bị đoán cao lên, hàng rất đắt bị đoán thấp xuống (Hình 11).

![Hình 11](../hinh/hinh_11_test_gia_that_va_du_doan.png){width=10.5cm}

**Hình 11.** Giá thật so với giá dự đoán của OLS M2c trên tập test

Mô hình cây đạt điểm cao khi gặp lại shop đã thấy nhưng tụt mạnh với shop mới (Bảng 2). Gradient Boosting chỉ hơn OLS 0,025 ở CV theo shop, chưa tới ngưỡng 0,03 đặt trước, nên nhóm giữ OLS vì giải thích được bằng hệ số. OLS có R² cao nhất với shop mới nhưng sai số trung vị % kém hơn Gradient Boosting và Random Forest; sai số lớn nhất ở hai đầu giá (trên 455 nghìn: 68,2%; đến 124 nghìn: 52,8%). Ba mô hình cùng xếp thương hiệu, % shop tích cực và phí ship lên đầu (tương quan thứ hạng permutation importance 0,76 – 0,91). Hình 12 cho thấy vì sao phải chia theo shop: CV ngẫu nhiên đánh giá mô hình cây quá cao so với CV theo shop.

![Hình 12](../hinh/hinh_12_so_sanh_3_mo_hinh_cv.png){width=11cm}

**Hình 12.** R² CV ngẫu nhiên và CV theo shop của 3 kiểu mô hình trên train

## Ứng dụng và khuyến nghị cho người mua

Giá dự đoán ngoài mẫu (5-fold) cho 1498 tin có sai số trung vị 41,8%. Tỉ số giá thật / giá dự đoán ≥ 2 đánh dấu 181 tin "đắt hơn hẳn", đứng đầu là các mẫu cao cấp chính hãng (như AirPods Max 2) vì dữ liệu không có thông tin dòng sản phẩm; tỉ số ≤ 0,5 đánh dấu 155 tin "rẻ hơn hẳn", ví dụ tin "Wh-1000XM5" giá 250 nghìn trong khi mô hình dự đoán khoảng 1,19 triệu. Khuyến nghị cho người mua:

- Xem số lượt đánh giá thay vì điểm sao khi sản phẩm ít đánh giá: 76% sản phẩm có 1–9 đánh giá đạt tròn 5,0 sao.
- Cảnh giác tin mượn tên hãng lớn (54 tin, giá trung vị khoảng 365 nghìn nhưng lượt bán trung vị 9,5) và nhãn "-50%", vốn chủ yếu là cách trình bày giá của hàng rẻ.
- Với thương hiệu lớn nên chọn LazMall: giá gần như shop thường (490 so với 469 nghìn) nhưng lượt bán trung vị 32 so với 7.
- Ưu tiên tin khai đủ thông số; chỉ bảo hành từ 12 tháng mới đi kèm mức giá cao hơn rõ (+57,3%), bảo hành 1–11 tháng không khác không bảo hành.
- Dùng nhãn "đắt/rẻ hơn hẳn" để xem kỹ tin (ảnh thật từ người mua, uy tín shop), không coi là kết luận tin bán sai giá: mô hình chỉ giải thích khoảng 56% biến động log giá và không thấy chất lượng thật.

## Dashboard Power BI và workbook

Dashboard Power BI có ba trang: thị trường, yếu tố đi cùng giá và lượt bán, và "giá này có hợp lý không" (lọc ra 181 tin đắt và 155 tin rẻ hơn hẳn, Hình 13). Dữ liệu được Python xuất theo mô hình hình sao (một bảng sự kiện 1498 sản phẩm, tám bảng phân loại). Nhóm đối chiếu 9 chỉ số ở 8 ngữ cảnh lọc: số do Power BI tính khớp Python ở 72/72 phép so. Workbook Excel 13 sheet tập hợp từ điển dữ liệu, nhật ký làm sạch, kết quả kiểm định và hệ số mô hình.

![Hình 13](../hinh/dashboard_trang3.png){width=13cm}

**Hình 13.** Trang "Giá này có hợp lý không?" của dashboard
