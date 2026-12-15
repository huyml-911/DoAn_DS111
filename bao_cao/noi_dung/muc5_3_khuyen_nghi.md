<!-- Bản nháp mục 5.3 (việc B) – người phụ trách: Trí Phan.
     Nguồn: bản Trí Phan gửi qua Zalo 15/12 (giữ nguyên ở docs/tri_phan_zip_15_12/), viết trên dữ liệu cũ 1499 dòng.
     15/12 Claude (phiên Trí Đào) thay số theo dữ liệu 1498 dòng (đã bỏ tin Kinera, A4), sửa câu không có căn cứ trong notebook,
     thêm câu giới hạn theo docs/huong_dan_tri_phan.md. Nguồn số: notebook 02 (mục 3.2, 3.3, 3.5, 2.1), 03, 05 (mục 4.1, 6, 8),
     data/clean/ket_qua_du_doan.csv. Trí Phan cần đọc lại và sửa thành lời của mình.
     Lưu ý độ dài: hướng dẫn đặt khoảng nửa trang; bản này dài hơn, khi đổ vào Word có thể rút 5.3.1 còn 1 đoạn. -->

## 5.3 Ứng dụng chấm giá và khuyến nghị cho người mua

### 5.3.1 Chấm giá ngoài mẫu cho 1.498 sản phẩm

Mô hình OLS M2c được huấn luyện lại trên toàn bộ 1.498 sản phẩm (lưu trọng số ra JSON/CSV, nạp lại cho cùng dự đoán). Để không sản phẩm nào bị chấm bởi một mô hình đã thấy chính nó, giá dự đoán được tính **ngoài mẫu** bằng 5-fold (`ket_qua_du_doan.csv`, sai số trung vị 41,8%). Mỗi tin được gắn nhãn tham khảo theo tỉ số **giá niêm yết / giá dự đoán**:

- **1.162 sản phẩm (77,6%) – trong khoảng bình thường** (tỉ số từ 0,5 đến 2 lần).
- **181 sản phẩm (12,1%) – đắt hơn hẳn (≥ 2 lần giá dự đoán):** nên kiểm tra lý do chênh giá trước khi mua. Đứng đầu là các mẫu **cao cấp chính hãng** (Bose Ultra Open, AirPods Max 2, Sony WF-1000XM6), vì dữ liệu không có biến cho biết dòng sản phẩm cao cấp hay phổ thông, nên mô hình định giá chúng như tai nghe thương hiệu lớn bình thường. Nhãn này **không** có nghĩa là tin bán đắt vô lý.
- **155 sản phẩm (10,3%) – rẻ hơn hẳn (≤ 0,5 lần giá dự đoán):** vùng nên cảnh giác hàng nhái hoặc tin câu khách. Ví dụ: tin "Wh-1000XM5" (mang tên một mẫu Sony cao cấp, xếp vào nhóm không thương hiệu) giá **250 nghìn đồng**, trong khi mô hình dự đoán khoảng **1,19 triệu** (tỉ số 0,21). Các tin có tỉ số thấp nhất chủ yếu là tai nghe giá rất thấp (15 – 49 nghìn) bị mô hình đoán cao lên, một phần do mô hình kéo giá về giữa.

### 5.3.2 Khuyến nghị cho người mua tai nghe trên Lazada

1. **Không tin điểm 5,0 sao khi ít đánh giá:** 76% sản phẩm có 1–9 đánh giá đạt tròn 5,0 sao, so với chỉ 10% ở nhóm từ 200 đánh giá (nơi điểm hội tụ về khoảng 4,8). Nên xem **số lượt đánh giá** (Spearman 0,84 với lượt bán) và **đánh giá có hình/video** (0,58) thay vì chỉ nhìn điểm sao.
2. **Cảnh giác tin mượn tên hãng lớn và nhãn "-50%":**
   - 54 tin không thương hiệu nhưng mượn tên hãng lớn có giá trung vị khoảng 365 nghìn (OLS: đắt hơn hàng không thương hiệu khác 116,3%) nhưng bán kém (lượt bán trung vị 9,5) $\rightarrow$ kiểm tra cột **thương hiệu chính thức** của tin, và đặc biệt cẩn thận với nhóm 155 tin rẻ hơn hẳn.
   - % giảm giá tương quan âm với giá ($\rho = -0,45$), phân phối có hai đỉnh bất thường ở 23% và 50% $\rightarrow$ nhãn "-50%" chủ yếu là cách trình bày giá của hàng rẻ, không đồng nghĩa với món hời.
3. **Hiểu đúng LazMall:**
   - **LazMall không đồng nghĩa với cao cấp:** ở nhóm thương hiệu nhỏ, 84% là LazMall (87% gửi từ nước ngoài) nhưng giá trung vị chỉ khoảng 170 nghìn; trong nhóm này LazMall còn rẻ hơn shop thường (Hình 09).
   - Khi mua **thương hiệu lớn**, nên ưu tiên LazMall: giá gần như bằng shop thường (490 so với 469 nghìn) nhưng lượt bán trung vị cao hơn hẳn (32 so với 7), giữ ở cả hai đợt.
4. **Ưu tiên tin khai đủ thông số và bảo hành từ 12 tháng:** hàng gửi trong nước khai đủ thông số có lượt bán cao hơn (ANOVA H6, C.1 – đây là liên hệ, chưa phải nhân quả). Chỉ bảo hành **từ 12 tháng** mới đi kèm mức giá cao hơn rõ (+57,3%); bảo hành 1–11 tháng không khác không bảo hành.
5. **Dùng giá dự đoán để sàng lọc nhanh:** gặp tin trong nhóm **181 tin đắt ≥ 2 lần**, xác minh đó có phải dòng cao cấp chính hãng không; gặp tin trong nhóm **155 tin rẻ ≤ 0,5 lần**, xem kỹ ảnh thật từ người mua và uy tín shop (% đánh giá tích cực) trước khi đặt.

**Giới hạn:** mô hình chỉ giải thích khoảng 56% biến động log giá trên tập test ($R^2 = 0,562$; với shop mới 0,478) và không thấy chất lượng thật hay hàng nhái. Nhãn "đắt/rẻ hơn hẳn" là gợi ý nên xem kỹ, không phải kết luận tin đó bán sai giá.
