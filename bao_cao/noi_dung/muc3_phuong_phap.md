<!-- Bản nháp mục 3 (việc E3) – người phụ trách: Trí Phan.
     Nguồn: mục "1. Phương pháp phân tích" trong file Trí Phan đẩy lên main lúc 20:15 ngày 15/12
     (docs/tri_phan_zip_15_12/Trich_xuat_ANOVA_MoHinh_KhuyenNghi.md, commit ca154d3), viết trên dữ liệu cũ 1499 dòng.
     15/12 Claude (phiên Trí Đào) thay số theo dữ liệu 1498 dòng và kiểm lại từng ý với code:
     nguồn số: bao_cao/bang/nb01_diem_chat_luong.csv, nb01_nhat_ky_lam_sach.csv, notebook 04 (mục chia train/test, KS),
     notebook 05 (mục 3, 7), src/mo_hinh_gia.py, src/dac_trung.py, models/bang_thi_nghiem.csv. Trí Phan cần đọc lại và sửa thành lời của mình.
     Template: khoảng 1,5 trang, đoạn văn style BT, gạch đầu dòng G1/G2. -->

## 3. Phương pháp phân tích

### 3.1 Quy trình thực hiện

Đề tài đi theo một chuỗi khép kín (Hình 00):
**Thu thập** (2 đợt trên Lazada Việt Nam, 1.550 dòng thô × 80 cột) $\rightarrow$ **Làm sạch và đánh giá 6 tiêu chí chất lượng** (Duy nhất, Hợp lệ, Nhất quán đạt 100% sau làm sạch; Đầy đủ 82,6% $\rightarrow$ 85,6%; Chính xác 93,8% $\rightarrow$ 95,8%; Kịp thời 60,7%, vẫn ở mức "cần xử lý" vì hai đợt chụp ở hai ngày khác nhau và lượt bán bị Lazada làm tròn) $\rightarrow$ tập sạch **1.498 × 66 cột** (đợt 1: 441, đợt 2: 1.057; bỏ 37 dòng không có trang chi tiết, 1 linh kiện, 13 tin lặp và 1 tin giá cực đoan theo quyết định của nhóm; giữ NaN kèm cờ `has_*`) $\rightarrow$ **EDA $\parallel$ kiểm định thống kê** (chạy song song, đối chiếu độ vững theo 2 đợt, khi bỏ shop lớn nhất và khi bỏ ngoại lai) $\rightarrow$ **chốt biến** (từ bàn giao của EDA và kiểm định) $\rightarrow$ **bảng đặc trưng ABT** (1.498 × 42 cột, 28 biến đầu vào theo góc nhìn người mua) $\rightarrow$ **OLS, chọn công thức bằng CV theo shop** (5-fold lặp 10 lần trên train; rút gọn bằng F-test HC3 và chặn phí ship ở 100 nghìn, được M2c 21 biến) $\rightarrow$ **mô hình đối chứng** (Random Forest làm hộp đen kiểm chứng; cây quyết định và Gradient Boosting để so sánh, cùng 21 biến) $\rightarrow$ **đánh giá trên tập test một lần** (`tap` và `tap_shop`) $\rightarrow$ **ứng dụng chấm giá và khuyến nghị cho người mua**.

_Hình 00. Quy trình thực hiện đề tài (`bao_cao/hinh/hinh_00_quy_trinh.png`)._

### 3.2 Khung mô hình hướng đối tượng

Phần mô hình được viết thành các lớp trong `src/mo_hinh_gia.py`, để thay tập biến dễ dàng và chạy lại cho ra cùng kết quả:
1. **`BienSo`:** khai báo từng biến đầu vào (định lượng / phân loại / cờ 0-1, nhóm tham chiếu, cách xử lý thiếu).
2. **`MauCongThuc`:** một công thức = danh sách biến + phiên bản, **lưu và nạp dạng JSON**.
3. **`KhoCongThuc`:** quản lý các phiên bản công thức (`M0` $\rightarrow$ `M2c`) và ghi nhật ký thí nghiệm (`models/bang_thi_nghiem.csv`, 17 dòng ở lần chạy hiện tại).
4. **`MoHinhGia`** (lớp cơ sở trừu tượng), kế thừa thành **`HoiQuyTuyenTinh`** (OLS, mô hình chính) và **`HopDen`** (Random Forest kiểm chứng); lớp **`KiemChungHopDen`** so điểm và thứ hạng biến của hai mô hình.

Mô hình cuối được huấn luyện lại trên toàn bộ 1.498 dòng, lưu ra `Model/` và nạp lại để kiểm tra: dự đoán của mô hình nạp lại khác mô hình gốc 0 đồng.

### 3.3 Quy tắc chống rò rỉ dữ liệu

- **Loại biến rò rỉ:** bỏ `original_price` (giá gốc), vì giá = giá gốc × (1 − % giảm) nên giá gốc gần như chứa luôn đáp án ($\rho = 0,944$ với giá).
- **Chia dữ liệu trước mọi bước học, ưu tiên chia theo shop:** tách 80/20 theo hai cách song song: `tap` (1.198 train / 300 test, phân tầng theo thương hiệu × đợt; kiểm định KS phân phối log giá hai tập: $p = 0,82$) và **`tap_shop`** (1.191 / 307, **không shop nào nằm ở cả hai tập**, vì shop lớn nhất chiếm 18,6% mẫu; KS $p = 0,65$). Việc chọn công thức và tham số đều dựa vào **CV theo shop**, để không bị đánh lừa bởi điểm cao do mô hình "nhớ" shop đã gặp.
- **Tiền xử lý nằm trong Pipeline:** điền thiếu (trung vị cho biến số, giá trị phổ biến nhất cho biến phân loại, `SimpleImputer`), chuẩn hóa (`StandardScaler`, chỉ dùng cho mô hình tuyến tính) và mã hóa one-hot (`OneHotEncoder`) được đặt trong `Pipeline`, nên **chỉ học từ phần train** của từng fold CV. Tập test chỉ được dùng **một lần** sau khi đã chốt mô hình.
