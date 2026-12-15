<!-- BẢN GỌN. Rút từ bao_cao/noi_dung/muc6_ket_luan.md (Trí Phan); TLTK và phụ lục phân công giữ nguyên. Claude rút gọn 16/12; Trí Phan đọc lại. -->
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
|---:|---|---|---|
| 1 | Đào Xuân Minh Trí | 24521826 | Viết lại notebook làm sạch và EDA (01, 02); bổ sung notebook 04, bản đầu notebook 05, 06; dashboard Power BI và đối chiếu số; mục 5.4; kịch bản demo; công cụ kiểm tra tiến độ, README. Làm thay Trí Phan: gộp bộ hỏi–đáp, phân tích bổ sung I1, I2 (notebook 07). |
| 2 | Phan Minh Trí | 24521843 | Kiểm định tương quan và ANOVA (notebook 03); cải tiến mô hình (notebook 05, 06); báo cáo mục 3, 5.1–5.3 (kết quả và khuyến nghị cho người mua), mục 6. |
| 3 | Lê Minh Huy | 24520667 | Viết scraper và thu thập dữ liệu 2 đợt; chạy lại notebook 01–03, notebook 04 (chuẩn bị đặc trưng); báo cáo mục 1, 2, 4 và hình quy trình; rà workbook; gộp slide. |
