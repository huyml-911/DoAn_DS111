# 4. PHÂN TÍCH THĂM DÒ

> Số cập nhật 15/12/2026 sau khi loại tin Kinera (theo output notebook 02 chạy lại).
>
> Bản nháp (Claude soạn 14/12/2026). Mọi con số lấy từ output đã chạy của `notebooks/02_eda.ipynb` (mục ghi trong ngoặc vuông ở cuối mỗi đoạn để Huy Lê kiểm lại, xóa khi đổ vào template). Hình lấy từ `bao_cao/hinh/`; số thứ tự hình sẽ đánh lại khi ghép báo cáo. Huy Lê đọc lại, sửa thành lời của mình rồi mới tick E4.

Phân tích thăm dò được làm trên tập sạch 1498 sản phẩm, theo thứ tự đơn biến, hai biến, nhiều biến, rồi kiểm tra độ vững. Nhóm đặt 8 câu hỏi trước khi phân tích (giá có quyết định lượt bán không, thương hiệu và LazMall khác nhau thế nào, điểm sao có đáng tin không, giảm giá có giúp bán chạy không, khai đủ thông tin có liên quan đến lượt bán không, doanh số tập trung hay phân tán, tính năng quảng cáo trong tên gắn với mức giá nào, hàng mượn tên hãng lớn bán ra sao). Phần thăm dò không điền giá trị khuyết: mỗi phép tính chỉ dùng các dòng có dữ liệu ở cột đó. Các câu hỏi về lượt bán dùng 1382 sản phẩm có số liệu lượt bán. Vì dữ liệu gồm hai đợt khác nhau về từ khóa và thời điểm, mỗi phát hiện đều được kiểm tra lại riêng trong từng đợt và khi bỏ các tin giá ngoại lai. Mục này trình bày 5 phát hiện chính; bảng đủ 9 phát hiện nằm ở notebook 02, mục 6.

## 4.1. Giá, lượt bán và số đánh giá lệch phải rất mạnh

Giá có trung bình khoảng 432 nghìn đồng nhưng trung vị chỉ khoảng 223 nghìn (hệ số bất đối xứng 8,2). Lượt bán có trung bình khoảng 516 nhưng trung vị 25, và giá trị hay gặp nhất là 0. Số đánh giá có trung vị 4. Vì vậy nhóm dùng trung vị thay cho trung bình khi so sánh các nhóm, và dùng thang log10 cho giá, lượt bán và số đánh giá (Hình 01). Điểm sao thì ngược lại, dồn sát mức tối đa: trung vị 4,9 sao và 44,1% sản phẩm có điểm đạt đúng 5,0. Tỉ lệ đánh giá tích cực của shop (trung vị 96%) và tỉ lệ giao đúng hạn (trung vị 98%) cũng dồn sát trần nên khó phân biệt các shop. [nb02 mục 2.1]

![Hình 01](../hinh/hinh_01_phan_bo_gia_luot_ban_danh_gia.png)

**Hình 01.** Phân phối giá, lượt bán và số đánh giá, thang thường và thang log

## 4.2. Doanh số tập trung vào rất ít sản phẩm và shop

10% sản phẩm bán chạy nhất chiếm 87,2% tổng lượt bán, 20% sản phẩm chiếm 94,7%, hệ số Gini khoảng 0,91, mạnh hơn cả quy tắc 80/20 (Hình 02). Ở cấp shop, 5 trong 308 shop có số liệu chiếm 61,1% lượt bán. Shop có nhiều sản phẩm nhất trong mẫu (Prime Supply_Play Life, 278 sản phẩm, 18,6% mẫu) lại có 79% sản phẩm bán 0 và chỉ đứng thứ 16 về tổng lượt bán: đăng nhiều sản phẩm không có nghĩa là bán nhiều. Phát hiện này giữ ở cả hai đợt (top 10% chiếm 81–87% lượt bán). [nb02 mục 2.3, mục 5]

![Hình 02](../hinh/hinh_02_tap_trung_doanh_so.png)

**Hình 02.** Mức độ tập trung lượt bán theo sản phẩm và theo shop

## 4.3. Thương hiệu lớn đắt hơn khoảng 3,2 lần nhưng không bán nhiều hơn

Giá trung vị của thương hiệu lớn là 476 nghìn, so với 147 nghìn của hàng không thương hiệu. Thương hiệu lớn giảm giá ít hơn (trung vị 23% so với 31–37%) và khi có bảo hành thì bảo hành dài hơn (trung vị 12 so với 3 tháng). Tuy vậy lượt bán trung vị không cao hơn: 25 so với 31,5 của hàng không thương hiệu; thương hiệu nhỏ thấp nhất với 17 (Hình 04). Hàng không thương hiệu chiếm 45% tổng lượt bán, thương hiệu lớn chỉ 23%. Mức chênh giá giữ chiều ở cả hai đợt nhưng khác về độ lớn (5,5 lần ở đợt 1, 2,3 lần ở đợt 2). [nb02 mục 3.2, mục 5]

Nhãn LazMall không đồng nghĩa với hàng cao cấp. Thương hiệu nhỏ có 84% là shop LazMall và 87% gửi từ nước ngoài, nhưng giá trung vị chỉ khoảng 170 nghìn, gần với hàng không thương hiệu. Riêng với thương hiệu lớn, tin của shop LazMall bán trung vị 32 so với 7 ở shop thường dù giá gần bằng nhau (490 so với 469 nghìn), và chiều này giữ ở cả hai đợt. [nb02 mục 3.2]

![Hình 04](../hinh/hinh_04_so_sanh_nhom_thuong_hieu.png)

**Hình 04.** Phân phối giá, lượt bán và % giảm (sản phẩm có giảm) theo nhóm thương hiệu

## 4.4. Điểm sao bị thổi phồng khi sản phẩm có ít đánh giá

Với sản phẩm có 1–9 đánh giá, 76% đạt tròn 5,0 sao. Tỉ lệ này giảm đều khi số đánh giá tăng: 36% (10–49 đánh giá), 17% (50–199) và chỉ còn 10% ở nhóm từ 200 đánh giá (Hình 05). Độ lệch chuẩn của điểm cũng giảm từ 0,65 xuống 0,11: càng nhiều đánh giá, điểm càng hội tụ về khoảng 4,8. Điểm sao thậm chí tương quan âm với lượt bán (Spearman −0,25), trong khi số lượt đánh giá (0,84) và số đánh giá có hình/video (0,58) gắn chặt hơn nhiều. Phát hiện này giữ ở cả hai đợt. Với người mua, số lượt đánh giá là tín hiệu đáng tin hơn điểm sao. [nb02 mục 3.3, mục 5]

![Hình 05](../hinh/hinh_05_diem_sao_theo_so_danh_gia.png)

**Hình 05.** Tỉ lệ đạt tròn 5,0 sao (trái) và điểm đánh giá từng sản phẩm (phải) theo số lượt đánh giá

## 4.5. Giá và mức giảm giá không quyết định lượt bán

Trên toàn bộ mẫu, giá chỉ có quan hệ âm yếu với lượt bán (Spearman −0,17), và chỉ nhóm rẻ nhất (đến 124 nghìn) bán tốt hơn rõ, với lượt bán trung vị 64,5 so với 9–18 ở ba nhóm giá còn lại (Hình 03). Khi tính riêng từng đợt, tương quan này gần bằng 0 (+0,05 ở đợt 1, −0,00 ở đợt 2): chiều âm chung đến từ việc đợt 1 vừa rẻ hơn vừa ít sản phẩm bán 0 hơn. Tương tự, % giảm và lượt bán tương quan dương yếu (0,28) nhưng chỉ còn 0,09 và 0,15 trong từng đợt, và mức giảm gắn với giá (Spearman giữa % giảm và giá là −0,45: hàng giảm sâu là hàng rẻ). % giảm còn dồn bất thường ở đúng 50% (109 sản phẩm) và 23% (398 sản phẩm, gần như toàn bộ từ hai shop đặt cùng một mức giảm). Kết luận thận trọng là nhãn giảm giá lớn chủ yếu là cách trình bày giá của hàng rẻ, chưa có bằng chứng rằng chính mức giảm làm tăng lượt bán. [nb02 mục 2.1, 3.1, 3.4, mục 5]

![Hình 03](../hinh/hinh_03_gia_va_luot_ban.png)

**Hình 03.** Giá và lượt bán theo nhóm thương hiệu (trái), lượt bán trung vị theo tứ phân vị giá (phải)

## 4.6. Tóm tắt và hạn chế

Các phát hiện vững qua hai đợt là: chênh giá theo thương hiệu, điểm sao bị thổi phồng khi ít đánh giá, lượt bán gắn chặt với số đánh giá và doanh số tập trung. Quan hệ giữa giá, % giảm và lượt bán thì không vững, nên báo cáo chỉ nêu là "rất yếu". Ngoài 5 phát hiện trên, notebook 02 còn ghi nhận: khai đủ thông số đi kèm bán tốt hơn ở hàng không thương hiệu (chỉ thấy ở đợt 1), tai nghe có chống ồn chủ động hoặc AI dịch đắt hơn nhưng không bán hơn, hàng mượn tên hãng lớn bán kém, và nơi gửi hàng có liên quan đến lượt bán. Các phát hiện này được kiểm định chính thức bằng tương quan và ANOVA ở mục 5.1.

Đây là các quan hệ tương quan, chưa chứng minh nhân quả. Lượt bán trên Lazada là số tích lũy và bị làm tròn (ví dụ "7.9K"); sản phẩm không hiện "Đã bán" và chưa có đánh giá được tính là bán 0, nhóm này tập trung ở đợt 2 (40% so với 5% ở đợt 1). Giá và lượt bán của đợt 2 không cùng thời điểm với số đánh giá, vì trang chi tiết được lấy dần đến 28/11. [nb02 Hạn chế]
