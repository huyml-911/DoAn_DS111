<!-- Bản nháp mục 6 (việc E6) + tài liệu tham khảo + phụ lục phân công – người phụ trách: Trí Phan.
     Nguồn: mục "5. Kết luận", "Tài liệu tham khảo", "Phụ lục phân công" trong file Trí Phan đẩy lên main lúc 20:15 ngày 15/12
     (commit ca154d3), viết trên dữ liệu cũ 1499 dòng.
     15/12 Claude (phiên Trí Đào) thay số theo dữ liệu 1498 dòng (notebook 02, 03, 05, 06), sửa câu "OLS cân bằng tốt nhất"
     cho đúng kết quả mới, thay phụ lục bằng phân công thật (CHECKLIST.md, README mục 7) và thêm tham khảo [5]–[6]
     theo docs/KE_HOACH_BAO_CAO_SLIDE.md. Không ghi tham khảo repo nhóm khác (A6). Trí Phan cần đọc lại.
     [1] trùng với [1] ở mục 1, 2 của Huy (lazada.vn). Khi đổ Word: TLTK dùng style TLTK. -->

## 6. Kết luận

Đề tài đã đi trọn chuỗi phân tích dữ liệu tai nghe Bluetooth trên Lazada Việt Nam (1.498 sản phẩm do nhóm tự thu thập qua 2 đợt): đánh giá 6 tiêu chí chất lượng, làm sạch, EDA, kiểm định thống kê, xây dựng khung mô hình hướng đối tượng và so sánh các kiểu mô hình dự đoán giá. Kết quả cho thấy **thương hiệu** là yếu tố đi cùng giá mạnh nhất (ANOVA $\eta^2 = 0,344$; theo OLS, thương hiệu lớn đắt hơn hàng không thương hiệu khoảng 131,4% khi các yếu tố khác như nhau), tiếp theo là uy tín shop, nơi gửi và phí ship (dấu hiệu của loại shop), bảo hành từ 12 tháng. Doanh số cực kỳ tập trung (10% sản phẩm chiếm 87,2% lượt bán), và điểm 5,0 sao bị thổi phồng ở tin ít đánh giá (76% sản phẩm có 1–9 đánh giá đạt tròn 5,0 sao). Mô hình hồi quy tuyến tính **OLS M2c (21 biến)** giải thích khoảng 56% biến động log giá trên tập test chính ($R^2 = 0,562$, sai số trung vị 45,7%), nhưng chỉ khoảng 48% với shop mới ($R^2 = 0,478$, sai số trung vị 61,3%). Gradient Boosting chỉ hơn OLS 0,025 $R^2$ ở CV theo shop (chưa tới ngưỡng 0,03 đặt trước), nên nhóm giữ OLS vì dễ giải thích; ba kiểu mô hình cùng đồng ý thương hiệu, uy tín shop và phí ship là các yếu tố chính. Ứng dụng cho người mua: 181 tin "đắt hơn hẳn" và 155 tin "rẻ hơn hẳn" giá dự đoán là những tin nên xem kỹ.

- **Hạn chế:** dữ liệu quan sát tại hai thời điểm, nên kết quả là liên hệ thống kê, chưa phải nhân quả; lượt bán bị Lazada làm tròn ở sản phẩm bán nhiều; dữ liệu không có biến cho biết dòng sản phẩm cao cấp hay phổ thông, nên mô hình định giá thấp các mẫu cao cấp; tập `tap_shop` còn rò rỉ chéo nhẹ vì công thức M2c được chọn trên tập train của `tap`.
- **Hướng phát triển:** bổ sung thông tin dòng sản phẩm, thu thập thêm nhiều shop để đánh giá tốt hơn với shop mới, và đưa mô hình chấm giá vào dashboard để người mua tự tra.

## Tài liệu tham khảo

[1] Lazada Việt Nam, danh mục và trang chi tiết sản phẩm tai nghe Bluetooth do nhóm tự thu thập, https://www.lazada.vn, truy cập 13/11/2026 và 19/11/2026.

[2] F. Pedregosa, G. Varoquaux, A. Gramfort, V. Michel, B. Thirion et al., "Scikit-learn: Machine Learning in Python", *Journal of Machine Learning Research*, vol. 12, pp. 2825–2830, 2011.

[3] S. Seabold, J. Perktold, "Statsmodels: Econometric and Statistical Modeling with Python", *Proceedings of the 9th Python in Science Conference (SciPy)*, 2010.

[4] P. Virtanen, R. Gommers, T. E. Oliphant, M. Haberland, T. Reddy et al., "SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python", *Nature Methods*, vol. 17, pp. 261–272, 2020.

[5] W. McKinney, "Data Structures for Statistical Computing in Python", *Proceedings of the 9th Python in Science Conference (SciPy)*, pp. 56–61, 2010.

[6] Slide bài giảng môn DS111 – Phân tích dữ liệu, Bài 01–05.

## Phụ lục: phân công nhiệm vụ

Nhóm 30, lớp DS111.R11, ngành Khoa học máy tính (KHMT).

| STT | Thành viên | MSSV | Nhiệm vụ |
|---:|---|---|---|
| 1 | Đào Xuân Minh Trí | 24521826 | Viết lại notebook làm sạch và EDA (01, 02); bổ sung notebook 04, bản đầu notebook 05, 06; dashboard Power BI và đối chiếu số; mục 5.4; kịch bản demo; công cụ kiểm tra tiến độ, README. Làm thay Trí Phan: gộp bộ hỏi–đáp, phân tích bổ sung I1, I2 (notebook 07). |
| 2 | Phan Minh Trí | 24521843 | Kiểm định tương quan và ANOVA (notebook 03); cải tiến mô hình (notebook 05, 06); báo cáo mục 3, 5.1–5.3 (kết quả và khuyến nghị cho người mua), mục 6. |
| 3 | Lê Minh Huy | 24520667 | Viết scraper và thu thập dữ liệu 2 đợt; chạy lại notebook 01–03, notebook 04 (chuẩn bị đặc trưng); báo cáo mục 1, 2, 4 và hình quy trình; rà workbook; gộp slide. |
