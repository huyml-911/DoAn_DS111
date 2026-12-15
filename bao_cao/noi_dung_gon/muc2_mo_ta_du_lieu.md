<!-- BẢN GỌN. Rút từ bao_cao/noi_dung/muc2_mo_ta_du_lieu.md (Huy Lê); bảng đủ 16 cột chuyển xuống phụ lục. Claude rút gọn 16/12; Huy đọc lại. -->
# MÔ TẢ BỘ DỮ LIỆU

Bộ dữ liệu do nhóm tự thu thập trên Lazada Việt Nam [1]. Đợt 1 (13/11/2026) lấy 444 sản phẩm với từ khóa "tai nghe bluetooth"; đợt 2 (19/11/2026) lấy thêm 1106 sản phẩm với 5 từ khóa về tai nghe không dây, nhét tai, chụp tai và true wireless. Mỗi sản phẩm được lấy qua hai bước: trang kết quả tìm kiếm (tên, giá, giá gốc, % giảm, lượt bán, điểm sao, nơi gửi, LazMall) và trang chi tiết (thông tin shop, số đánh giá, phí giao hàng, bảo hành, thông số kỹ thuật). Script nghỉ ngẫu nhiên 8–20 giây giữa hai sản phẩm và dừng khi gặp captcha, không tự giải hay né. Vì trình duyệt tự động bị captcha, nhóm chuyển sang script JavaScript đọc phần chữ hiển thị trong Chrome thật. Nhóm cũng cào lại 149 trang chi tiết bị quá thời gian chờ (lấy thêm được 116). Do lấy từ chữ trên thẻ sản phẩm, danh sách đợt 2 ban đầu thiếu mã sản phẩm, thương hiệu và LazMall, nên ngày 28–29/11 nhóm lấy lại theo đúng nguồn JSON của đợt 1 (khớp 788/1106 sản phẩm), rồi đồng nhất hai đợt (múi giờ, định dạng số, cách viết thương hiệu). Dữ liệu thô từng đợt, nhật ký chạy và ảnh chụp captcha được giữ làm minh chứng.

Bộ thô có **1550 dòng × 80 cột**. Sau khi làm sạch còn **1498 dòng × 66 cột** (441 dòng đợt 1, 1057 dòng đợt 2) của 333 shop: loại 37 dòng không có trang chi tiết, 1 linh kiện không phải tai nghe, 13 tin trùng và 1 tin giá cực đoan (Kinera Verdandi 77,2 triệu, 0 lượt bán, nhóm quyết định loại). Tập sạch có 55 cột số và 11 cột chữ; 19 cột còn ô trống. Thông số do shop tự khai được để trống kèm cờ `has_*`; ô trống chỉ được điền bằng trung vị bên trong bước mô hình, học từ tập huấn luyện. Bảng 1 mô tả 16 cột cốt lõi dùng trong phân tích; đủ 80 cột của bộ thô nằm trong từ điển dữ liệu nộp kèm.

**Bảng 1. Mười sáu cột cốt lõi của tập dữ liệu sạch (1498 dòng; phạm vi và % khuyết tính bằng code)**

| STT | Tên cột | Kiểu dữ liệu | Phạm vi | % khuyết | Giải thích |
|---|---|---|---|---|---|
| 1 | price | Số nguyên | 15.000 – 14.990.000; trung vị 223.439 đồng | 0 | Giá bán đang hiển thị (biến mục tiêu của mô hình, dùng log10) |
| 2 | discount_pct | Số thực | 0 – 91; trung vị 27 % | 0 | % giảm so với giá gốc hiển thị |
| 3 | sold_num | Số nguyên | 0 – 60.100; trung vị 25 lượt | 7,7 | Lượt bán hiển thị trên trang (0 là bán 0 thật) |
| 4 | rating_score | Số thực | 1 – 5; trung vị 4,9 sao | 34,2 | Điểm sao trung bình (trống khi chưa có đánh giá) |
| 5 | review_count | Số nguyên | 0 – 8.018; trung vị 4 lượt | 0 | Số lượt đánh giá |
| 6 | brand_group | Phân loại | 3 nhóm: Không thương hiệu (512); Thương hiệu nhỏ (503); Thương hiệu lớn (483) | 0 | Nhóm thương hiệu theo thông tin shop khai |
| 7 | product_group | Phân loại | 4 nhóm: Không dây (TWS) (1052); Chụp tai (234); Nhét tai (153); Hở tai / một bên (59) | 0 | Loại tai nghe |
| 8 | location_group | Phân loại | 4 nhóm: Nước ngoài (908); TP.HCM (342); Hà Nội (186); Tỉnh khác (62) | 0 | Nơi gửi hàng |
| 9 | is_lazmall | 0/1 | 0 (570), 1 (928) | 0 | Shop thuộc LazMall |
| 10 | positive_seller_rating | Số thực | 67 – 100; trung vị 96 % | 1,4 | % đánh giá tích cực của shop |
| 11 | ship_on_time_rate | Số thực | 61 – 100; trung vị 98 % | 13,1 | % đơn giao đúng hạn của shop |
| 12 | shop_age_years | Số thực | 3 – 15; trung vị 5 năm | 53,3 | Số năm shop hoạt động |
| 13 | shipping_fee | Số nguyên | 0 – 1.928.000; trung vị 32.700 đồng | 7,2 | Phí giao hàng tiêu chuẩn |
| 14 | bluetooth_version_num | Số thực | 3 – 6; trung vị 5,3 | 24,4 | Phiên bản Bluetooth khai trên trang |
| 15 | battery_hours_clean | Số thực | 2 – 100; trung vị 14 giờ | 70,8 | Thời lượng pin khai (đã bỏ giá trị phi lý) |
| 16 | warranty_months | Số thực | 0 – 24; trung vị 0 tháng | 1 | Số tháng bảo hành (0 = không bảo hành) |

Giá lệch phải rất mạnh (từ 15 nghìn đến 14,99 triệu đồng) nên mọi phân tích về giá dùng log10 của giá; 20 tin có giá ngoài ngưỡng IQR được gắn cờ `price_outlier` nhưng vẫn giữ lại. Các thông số kỹ thuật do shop tự khai nên khuyết nhiều (pin khuyết 70,8%, Bluetooth 24,4%); việc shop có khai hay không cũng là thông tin, nên mô hình dùng thêm cờ `has_battery`, `has_bluetooth` bên cạnh giá trị.
