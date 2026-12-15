# Bảng mô tả bộ dữ liệu (tạo bởi `tools/bang_mo_ta_du_lieu.py`)

## Tóm tắt

- `raw_dong`: 1550
- `raw_cot`: 80
- `sach_dong`: 1498
- `sach_cot`: 66
- `sach_cot_so`: 55
- `sach_cot_chu`: 11
- `sach_cot_co_khuyet`: 19
- `dot_1`: 441
- `dot_2`: 1057
- `so_shop`: 333

## 16 cột cốt lõi (tập sạch)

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
