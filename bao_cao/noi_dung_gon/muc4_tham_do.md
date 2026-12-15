<!-- BẢN GỌN. Rút từ bao_cao/noi_dung/muc4_tham_do.md (Huy Lê); bỏ hình 01, 02, 03 (số liệu vẫn giữ trong lời). Claude rút gọn 16/12; Huy đọc lại. -->
# PHÂN TÍCH THĂM DÒ

Phân tích thăm dò làm trên 1498 sản phẩm (1382 sản phẩm có số liệu lượt bán), không điền giá trị khuyết, và mỗi phát hiện đều được kiểm tra lại riêng trong từng đợt. Mục này nêu 4 phát hiện chính trong 9 phát hiện của notebook 02.

**Giá, lượt bán lệch phải và doanh số rất tập trung.** Giá có trung bình khoảng 432 nghìn nhưng trung vị chỉ khoảng 223 nghìn; lượt bán trung bình khoảng 516 nhưng trung vị 25. Vì vậy nhóm so sánh bằng trung vị và dùng thang log10. 10% sản phẩm bán chạy nhất chiếm 87,2% tổng lượt bán (hệ số Gini khoảng 0,91); shop có nhiều sản phẩm nhất (278 sản phẩm, 18,6% mẫu) lại có 79% sản phẩm bán 0 (Hình 02). Ở cấp shop, 5 trong 308 shop có số liệu chiếm 61,1% lượt bán; phát hiện này giữ ở cả hai đợt (top 10% sản phẩm chiếm 81–87% lượt bán).

![Hình 02](../hinh/hinh_02_tap_trung_doanh_so.png){width=11cm}

**Hình 02.** Mức độ tập trung lượt bán theo sản phẩm và theo shop

**Thương hiệu lớn đắt hơn khoảng 3,2 lần nhưng không bán nhiều hơn.** Giá trung vị của thương hiệu lớn là 476 nghìn, so với 147 nghìn của hàng không thương hiệu, nhưng lượt bán trung vị chỉ 25 so với 31,5; thương hiệu nhỏ thấp nhất với 17 (Hình 04). LazMall không đồng nghĩa với cao cấp: thương hiệu nhỏ có 84% là shop LazMall nhưng giá trung vị chỉ khoảng 170 nghìn.

![Hình 04](../hinh/hinh_04_so_sanh_nhom_thuong_hieu.png){width=15cm}

**Hình 04.** Phân phối giá, lượt bán và % giảm theo nhóm thương hiệu

**Điểm sao bị thổi phồng khi ít đánh giá.** 76% sản phẩm có 1–9 đánh giá đạt tròn 5,0 sao, so với chỉ 10% ở nhóm từ 200 đánh giá, nơi điểm hội tụ về khoảng 4,8 (Hình 05). Điểm sao còn tương quan âm với lượt bán (Spearman −0,25), trong khi số lượt đánh giá (0,84) gắn chặt hơn nhiều.

![Hình 05](../hinh/hinh_05_diem_sao_theo_so_danh_gia.png){width=14cm}

**Hình 05.** Tỉ lệ đạt tròn 5,0 sao và điểm từng sản phẩm theo số lượt đánh giá

**Giá và mức giảm giá không quyết định lượt bán.** Giá chỉ tương quan âm yếu với lượt bán (Spearman −0,17); chỉ nhóm rẻ nhất (đến 124 nghìn) bán tốt hơn rõ, với lượt bán trung vị 64,5 so với 9–18 ở ba nhóm giá còn lại (Hình 03). Khi tính riêng từng đợt, tương quan này gần bằng 0 (+0,05 ở đợt 1, −0,00 ở đợt 2): chiều âm chung đến từ việc đợt 1 vừa rẻ hơn vừa ít sản phẩm bán 0 hơn. % giảm gắn với giá (Spearman −0,45: hàng giảm sâu là hàng rẻ) và dồn bất thường ở đúng 50% và 23%, nên nhãn giảm giá lớn chủ yếu là cách trình bày giá của hàng rẻ.

![Hình 03](../hinh/hinh_03_gia_va_luot_ban.png){width=14cm}

**Hình 03.** Giá và lượt bán theo nhóm thương hiệu (trái), lượt bán trung vị theo tứ phân vị giá (phải)

Các phát hiện vững qua hai đợt là chênh giá theo thương hiệu, điểm sao bị thổi phồng khi ít đánh giá, lượt bán gắn chặt với số đánh giá và doanh số tập trung; quan hệ giữa giá, % giảm và lượt bán thì không vững. Đây là quan hệ tương quan, chưa phải nhân quả; lượt bán là số tích lũy và bị Lazada làm tròn (ví dụ "7.9K"), và sản phẩm bán 0 tập trung ở đợt 2 (40% so với 5% ở đợt 1).
