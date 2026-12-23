# Hỏi – đáp vấn đáp: phần dashboard và workbook (Trí Đào)

Soạn ngày 13/12/2026. Mỗi câu trả lời 30–60 giây, có số và chỉ được chỗ kiểm chứng. Trí Phan gộp file này vào bộ hỏi–đáp chung (việc H).

---

**1. Dashboard của nhóm thiết kế theo kỹ thuật nào?**
Theo bốn ý:
- **Mục tiêu:** mỗi trang có mục tiêu, chỉ số đo và kết quả chính riêng: trang 1 hiểu thị trường, trang 2 xem yếu tố đi cùng giá và lượt bán, trang 3 giúp người mua nhận ra tin giá bất thường.
- **Bố cục:** chữ Z, đi từ thẻ chỉ số → biểu đồ so sánh → bảng chi tiết; tiêu đề mỗi biểu đồ là câu hỏi hoặc kết luận.
- **Màu:** cố định theo nhóm thương hiệu, trùng màu với hình Python trong báo cáo; không dùng 3D.
- **Dữ liệu:** dạng hình sao, Python chuẩn bị sẵn.

Chi tiết: `dashboard/THIET_KE_DASHBOARD.md` mục 7.

**2. Mô hình hình sao (star schema) là gì, trong dashboard của nhóm gồm những bảng nào?**
- Một **bảng sự kiện** `Fact_SanPham`: mỗi dòng là một sản phẩm, 1498 dòng.
- Tám **bảng phân loại** (`Dim_*`): thương hiệu, loại tai nghe, nơi gửi, đợt, khoảng giá, nhóm số đánh giá, mức giảm, đánh giá giá. Mỗi bảng nối với bảng sự kiện theo quan hệ một–nhiều, lọc một chiều.
- Bộ lọc luôn lấy cột của bảng phân loại, để thứ tự hiển thị đúng (ví dụ Q1 → Q4) và không lọc ngược.
- Bốn bảng `Ref_*` là kết quả tính sẵn trong notebook (nhật ký làm sạch, ANOVA, hệ số OLS, so sánh 3 mô hình), không nối quan hệ.
- Script `src/xuat_power_bi.py` xuất các bảng và tự kiểm tra khóa trước khi ghi.

**3. Làm sao nhóm biết số trên dashboard là đúng?**
- Nhóm đối chiếu **9 chỉ số × 8 ngữ cảnh lọc = 72 số**. Ngữ cảnh gồm: toàn bộ, đợt 1, đợt 2, LazMall, tai nghe không dây, từng nhóm thương hiệu.
- Script `tools/doi_chieu_power_bi.py` hỏi thẳng engine của Power BI đang mở, để chính các công thức DAX của dashboard tính số, rồi so với Python.
- Kết quả: **khớp 72/72**, chênh lệch lớn nhất 0,00005 (do Python làm tròn 4 chữ số). Có thể chạy lại ngay trước mặt thầy.

**4. Trong lúc làm dashboard có gặp lỗi gì không?**
Có, hai lỗi:
- **Lệch cột:** lúc nạp CSV, Power BI tự đặt chế độ không hiểu dấu ngoặc kép, nên tên sản phẩm có dấu phẩy bị cắt thành nhiều cột: **717/1499 dòng bị lệch cột** (khi đó tập sạch còn 1499 dòng). Nhóm phát hiện khi rà lại cách nạp dữ liệu, sửa sang đọc CSV chuẩn và ép kiểu số theo định dạng en-US. Bài học: phải đối chiếu số chứ không chỉ nhìn biểu đồ thấy hợp lý.
- **Dấu thập phân:** máy cài tiếng Việt đọc `0.938` thành `938`, nên phải đặt locale nạp dữ liệu là English (United States).

**5. "Giá dự đoán ngoài mẫu" là gì? Sao không dùng mô hình học trên toàn bộ dữ liệu để chấm luôn?**
- 1498 dòng được chia thành 5 phần; mỗi phần được dự đoán bởi mô hình học trên 4 phần còn lại (notebook 05 mục 8).
- Như vậy không sản phẩm nào được chấm bởi một mô hình đã thấy chính nó.
- Nếu chấm bằng mô hình đã học sản phẩm đó, giá dự đoán sẽ bị kéo về phía giá thật, làm số tin "bất thường" ít hơn thực tế.

**6. Ngưỡng "đắt hơn hẳn" (≥ 2 lần) và "rẻ hơn hẳn" (≤ 0,5 lần) lấy từ đâu? Có nghĩa là shop bán sai giá không?**
- Ngưỡng 2 lần được chọn vì sai số trung vị của mô hình đã khoảng 40%. Chênh 20–50% vẫn nằm trong sai số thường gặp, nên chỉ chênh từ gấp đôi trở lên mới đáng chú ý (notebook 05 mục 8).
- Kết quả: **181** tin đắt hơn hẳn, **155** tin rẻ hơn hẳn, trên 1498 tin.
- Đây **không** phải kết luận bán sai giá, chỉ là gợi ý cho người mua xem kỹ. Mô hình chỉ giải thích khoảng 56% biến động log giá (R² test 0,562), và có những thứ nó không thấy, như chất lượng thật hay hàng nhái.

**7. Sao dashboard dùng giá trung vị mà không dùng giá trung bình?**
- Giá lệch phải rất mạnh: thấp nhất 15.000 đ, cao nhất 14.990.000 đ (AirPods Max 2), trung bình khoảng 432 nghìn nhưng trung vị 223.439 đ.
- Chỉ một vài tin cực đắt cũng kéo trung bình lên rất xa, còn trung vị thì gần như không đổi. Ví dụ: nhóm đã loại tin Kinera 77,2 triệu (quyết định 15/12); bỏ riêng tin đó, độ lệch (skew) của giá giảm từ khoảng 31 xuống 8,2, trung bình từ khoảng 483 xuống 432 nghìn, còn giá trung vị vẫn 223.439 đ.
- Trên dashboard, `MEDIAN` của DAX cho đúng số như pandas (đã đối chiếu).

**8. Biểu đồ mức giảm ở trang 2: nhóm 1–30% có lượt bán trung vị bằng 0, nghĩa là sao?**
- Nhóm này có 640 sản phẩm, trong đó **278 (43%) là của một shop** (Prime Supply_Play Life) giảm đồng loạt 23%. Trong 242 tin của shop này có hiện lượt bán thì **190 tin bán 0**, kéo trung vị của cả nhóm về 0. Bỏ shop đó, lượt bán trung vị của nhóm 1–30% là 13,5.
- Hình nhìn như "giảm càng sâu bán càng chạy", nhưng đó là do một shop chi phối: η² của mức giảm với lượt bán là 0,137, bỏ shop đó chỉ còn 0,051 (notebook 03).
- Vì vậy nhóm viết đúng điều này vào tiêu đề biểu đồ, và kết luận "chưa có bằng chứng giảm giá sâu giúp bán chạy hơn".

**9. Sao bảng ANOVA và bảng hệ số trên dashboard không đổi khi chọn bộ lọc?**
- Đó là kết quả kiểm định và mô hình tính trên toàn bộ dữ liệu trong notebook 03, 05, 06. Tính lại ANOVA hay hồi quy cho từng tổ hợp bộ lọc sẽ ra các kết quả trên mẫu rất nhỏ, dễ hiểu sai.
- Tiêu đề các bảng này ghi rõ "tính trên toàn bộ, không đổi theo bộ lọc".
- Lưu ý: hệ số trên dashboard là mô hình **huấn luyện lại trên toàn bộ 1498 dòng**, nên hơi khác bảng hệ số **trên tập train** trong báo cáo (ví dụ thương hiệu lớn +126,9% so với +131,4%).

**10. Workbook Excel dùng để làm gì? Sao không dùng công thức Excel?**
- Workbook 18 sheet giúp người chấm xem toàn bộ đường đi của dữ liệu mà không cần chạy code: từ điển 80 cột thô → điểm chất lượng trước/sau → nhật ký 44 bước làm sạch → từ điển tập sạch → tương quan, ANOVA, hiệu chỉnh Bonferroni, khoảng tin cậy tương quan → đặc trưng, nhật ký thí nghiệm, hệ số, so sánh mô hình, sai số theo nhóm, dự đoán 10 tin mới → đối chiếu 72 số với Power BI.
- Sheet 12 đặt **100 sản phẩm** chọn ngẫu nhiên (seed 42): giá trị thô bên cạnh giá trị sạch, ví dụ "63 Đã bán" → 63.
- Mọi ô do Python ghi từ bảng notebook đã tính (`_luu_tru/tools/tao_workbook.py`), không có công thức. Mở ở máy nào cũng ra cùng số, và không có hai nơi tính cùng một con số.

**11. (Dự phòng) Nhóm có dùng AI không, dùng vào việc gì?**
Trả lời đúng theo câu cam kết đã chốt ở buổi họp 14/12 (`docs/hop_nhom_14_12.md` mục 3). Ví dụ: có dùng Claude hỗ trợ viết script xuất dữ liệu, gợi ý DAX và bố cục dashboard, soạn bản nháp. Sau đó nhóm tự dựng, chạy, đối chiếu 72 số và chịu trách nhiệm về kết quả.
