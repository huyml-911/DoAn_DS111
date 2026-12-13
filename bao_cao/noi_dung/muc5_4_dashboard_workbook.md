<!-- Bản nháp mục 5.4 – người phụ trách: Trí Đào. Soạn ngày 13/12/2026 (Claude soạn nháp, Trí Đào đọc lại và sửa thành lời của mình).
     Khoảng nửa trang + 1 hình. Mọi số lấy từ: dashboard/ket_qua_doi_chieu.csv, dashboard/doi_chieu_so_lieu.csv,
     dashboard/DS111_Lazada_TaiNghe.pbix.*, bao_cao/Workbook_DS111_Lazada.xlsx. Khi đổ vào Word: đoạn văn dùng style BT. -->

## 5.4 Dashboard Power BI và workbook

Để người mua (và người chấm) tự khám phá kết quả mà không cần chạy code, nhóm xây một dashboard Power BI gồm ba trang, mỗi trang trả lời một nhóm câu hỏi. Trang "Thị trường" cho bức tranh chung (số sản phẩm, số shop, giá và lượt bán trung vị, tỉ lệ LazMall, phân bố giá, mức tập trung doanh số theo shop). Trang "Yếu tố đi cùng giá" đặt cạnh nhau các phát hiện ở mục 4 và kết quả ANOVA ở mục 5.1. Trang "Giá có hợp lý không" so giá thật với giá mô hình M2c dự đoán ngoài mẫu, cho phép lọc ra 177 tin "đắt hơn hẳn" và 155 tin "rẻ hơn hẳn" kèm đường dẫn tới trang sản phẩm (Hình 5.x).

Dữ liệu được Python xuất sẵn theo mô hình hình sao (star schema): một bảng sự kiện 1499 sản phẩm, tám bảng phân loại nối một chiều, và bốn bảng kết quả tính sẵn (nhật ký làm sạch, ANOVA, hệ số OLS, so sánh ba mô hình) không nối quan hệ, được ghi rõ là không đổi theo bộ lọc. Bố cục đi từ thẻ chỉ số tới biểu đồ so sánh rồi bảng chi tiết; tiêu đề mỗi biểu đồ là câu hỏi hoặc kết luận; màu nhóm thương hiệu trùng với hình trong báo cáo.

Để chắc chắn dashboard hiển thị đúng, nhóm đối chiếu 9 chỉ số ở 8 ngữ cảnh lọc (toàn bộ, từng đợt, LazMall, tai nghe không dây, từng nhóm thương hiệu): giá trị do các công thức DAX trong Power BI tính được khớp với Python ở cả 72/72 phép so, chênh lệch lớn nhất 0,00005 do làm tròn. Ngoài ra, workbook Excel 13 sheet tập hợp từ điển dữ liệu, điểm chất lượng trước và sau làm sạch, nhật ký làm sạch, kết quả tương quan, ANOVA, nhật ký thí nghiệm và hệ số mô hình, cùng 100 dòng đối chiếu giá trị thô với giá trị sau làm sạch; mọi ô do Python ghi từ bảng notebook đã tính, không có công thức Excel.

*Hình 5.x. Trang "Giá có hợp lý không" của dashboard (ảnh: `bao_cao/hinh/dashboard_trang3.png`).*

<!-- Gợi ý nếu thiếu chỗ: bỏ câu cuối đoạn 3 về workbook và chuyển sang Phụ lục. Nếu thừa chỗ: thêm ảnh trang 1. -->
