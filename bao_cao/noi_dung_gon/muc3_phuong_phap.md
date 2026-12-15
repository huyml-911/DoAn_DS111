<!-- BẢN GỌN. Rút từ bao_cao/noi_dung/muc3_phuong_phap.md (Trí Phan). Claude rút gọn 16/12; Trí Phan đọc lại. -->
# PHƯƠNG PHÁP PHÂN TÍCH

Đề tài đi theo chuỗi các bước ở Hình 00: thu thập; làm sạch và đánh giá 6 tiêu chí chất lượng (Duy nhất, Hợp lệ, Nhất quán đạt 100% sau làm sạch; Đầy đủ tăng từ 82,6% lên 85,6%; Chính xác từ 93,8% lên 95,8%; Kịp thời 60,7%, vẫn cần lưu ý vì hai đợt chụp ở hai ngày khác nhau); phân tích thăm dò song song với kiểm định thống kê, cả hai đều kiểm tra độ vững theo đợt; chốt biến; tạo bảng đặc trưng (1498 dòng, 28 biến đầu vào theo góc nhìn người mua); chọn công thức OLS bằng cross-validation theo shop; so với các mô hình đối chứng; đánh giá trên tập test một lần; ứng dụng chấm giá cho người mua.

![Hình 00](../hinh/hinh_00_quy_trinh.png){width=14cm}

**Hình 00.** Quy trình thực hiện đề tài

Phần mô hình được viết theo hướng đối tượng trong `src/mo_hinh_gia.py`: `BienSo` khai báo từng biến; `MauCongThuc` lưu một công thức (danh sách biến, phiên bản) ra JSON; `KhoCongThuc` quản lý các phiên bản từ M0 đến M2c và ghi nhật ký thí nghiệm; lớp trừu tượng `MoHinhGia` có hai lớp con `HoiQuyTuyenTinh` (OLS, mô hình chính) và `HopDen` (Random Forest kiểm chứng). Mô hình cuối được lưu và nạp lại, cho dự đoán khớp mô hình gốc.

Để tránh rò rỉ dữ liệu, nhóm bỏ giá gốc (ρ = 0,944 với giá, vì giá = giá gốc × (1 − % giảm)); chia train/test trước mọi bước học theo hai cách: `tap` (1198/300, phân tầng theo thương hiệu × đợt) và `tap_shop` (1191/307, không shop nào ở cả hai tập, vì một shop chiếm 18,6% mẫu); điền thiếu, chuẩn hóa và mã hóa one-hot đặt trong `Pipeline` nên chỉ học từ phần train của từng fold. Công thức và tham số được chọn bằng CV theo shop; tập test chỉ dùng một lần.
