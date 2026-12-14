# 2. MÔ TẢ BỘ DỮ LIỆU

> Bản nháp (Claude soạn 14/12/2026 từ `scraper/README.md`, `bao_cao/so_lieu/bang_mo_ta_du_lieu.md`, `bao_cao/bang/nb01_nhat_ky_lam_sach.csv`). Huy Lê đọc lại, sửa thành lời của mình và kiểm lại từng số trước khi tick E2.

## 2.1. Nguồn và cách thu thập

Bộ dữ liệu do nhóm tự thu thập trên sàn thương mại điện tử Lazada Việt Nam (lazada.vn) [1], gồm các tin đăng bán tai nghe. Nhóm thu thập hai đợt. Đợt 1 (13/11/2026) lấy 444 sản phẩm với từ khóa "tai nghe bluetooth". Đợt 2 (19/11/2026) mở rộng thêm 1106 sản phẩm với 5 từ khóa: "tai nghe bluetooth", "tai nghe nhét tai bluetooth", "tai nghe không dây", "tai nghe chụp tai bluetooth" và "tai nghe true wireless".

Mỗi sản phẩm được lấy qua hai bước. Bước 1 lấy danh sách từ trang kết quả tìm kiếm (tên, giá, giá gốc, % giảm, lượt bán, điểm sao, nơi gửi, LazMall). Bước 2 mở trang chi tiết của từng sản phẩm để đọc thông tin shop (tỉ lệ đánh giá tích cực, tỉ lệ giao đúng hạn, số năm hoạt động), số lượt đánh giá, phí giao hàng, bảo hành và thông số kỹ thuật (phiên bản Bluetooth, thời lượng pin, chống nước). Script được viết bằng Python (Playwright) và JavaScript, chạy trong trình duyệt Chrome thật.

Nhóm thu thập chậm có chủ ý để không gây tải cho trang: nghỉ ngẫu nhiên 8–20 giây giữa hai sản phẩm, 5–12 giây giữa hai trang tìm kiếm và 2–4 phút sau mỗi 40 sản phẩm. Khi Lazada hiện captcha, nhóm dừng lại chứ không tìm cách vượt. Lần chạy thử đầu tiên bị captcha sau 49 sản phẩm, nên nhóm đổi sang đọc phần chữ hiển thị trên trang sản phẩm trong trình duyệt thường. Từ đó các đợt chạy chính không gặp captcha. Dữ liệu thô từng đợt (file JSON) và nhật ký chạy được giữ lại làm minh chứng trong thư mục `scraper/` và `data/raw/`.

Đợt 2 ban đầu bị thiếu một số cột (mã sản phẩm, thương hiệu, LazMall) vì lấy danh sách từ chữ trên thẻ sản phẩm thay vì từ dữ liệu JSON như đợt 1. Ngày 28–29/11, nhóm lấy lại danh sách đợt 2 bằng đúng nguồn của đợt 1 (khớp 788/1106 sản phẩm) và cào lại 149 trang chi tiết bị quá thời gian chờ. Sau đó nhóm đồng nhất hai đợt (múi giờ, định dạng số, cách viết thương hiệu) và ghi rõ mọi giá trị được suy ra ở cột `ghi_chu_sua`.

## 2.2. Quy mô và làm sạch

Bộ dữ liệu thô có **1550 dòng × 80 cột**, trong đó 1513 dòng lấy được trang chi tiết. Sau khi làm sạch, bộ dùng để phân tích còn **1499 dòng × 66 cột** (441 dòng đợt 1, 1058 dòng đợt 2) của **334 shop**. Có 51 dòng bị loại:

| Bước | Số dòng loại | Lý do |
|---|---|---|
| Không có trang chi tiết | 37 | trang không tải được hoặc chỉ xem được trên ứng dụng di động, thiếu gần hết thuộc tính |
| Không phải tai nghe hoàn chỉnh | 1 | linh kiện thay thế (module Bluetooth) |
| Tin đăng trùng | 13 | trùng tên và shop với một tin khác, giữ tin đầu tiên |

Nhóm cũng bỏ 15 cột hằng số, rỗng hoặc có dữ liệu dưới 15% (ví dụ tỉ lệ phản hồi chat, phân bố số sao 1–5), và thêm các cột suy ra như nhóm thương hiệu, nhóm loại tai nghe, nhóm nơi gửi, log giá, các cờ khuyết và cờ từ khóa trong tên. Tập sạch có 55 cột số và 11 cột chữ. 19 cột còn ô trống: nhóm giữ trống vì thông tin đó thật sự không có trên trang (ví dụ sản phẩm chưa có đánh giá thì không có điểm sao), sau này điền trong bước mô hình bằng giá trị học từ tập huấn luyện.

## 2.3. Các cột chính

Bảng 1 mô tả 16 cột cốt lõi dùng trong phân tích. Phạm vi và % khuyết được tính bằng code trên tập sạch 1499 dòng. Đủ 80 cột của bộ thô có trong từ điển dữ liệu ở phụ lục.

**Bảng 1. Các cột cốt lõi của tập dữ liệu sạch**

| STT | Tên cột | Kiểu dữ liệu | Phạm vi | % khuyết | Giải thích |
|---|---|---|---|---|---|
| 1 | price | Số nguyên | 15.000 – 77.245.000; trung vị 223.439 đồng | 0 | Giá bán đang hiển thị (biến mục tiêu của mô hình, dùng log10) |
| 2 | discount_pct | Số thực | 0 – 91; trung vị 27 % | 0 | % giảm so với giá gốc hiển thị |
| 3 | sold_num | Số nguyên | 0 – 60.100; trung vị 25 lượt | 7,7 | Lượt bán hiển thị trên trang (0 là bán 0 thật) |
| 4 | rating_score | Số thực | 1 – 5; trung vị 4,9 sao | 34,2 | Điểm sao trung bình (trống khi chưa có đánh giá) |
| 5 | review_count | Số nguyên | 0 – 8.018; trung vị 4 lượt | 0 | Số lượt đánh giá |
| 6 | brand_group | Phân loại | 3 nhóm: Không thương hiệu (512); Thương hiệu nhỏ (503); Thương hiệu lớn (484) | 0 | Nhóm thương hiệu theo thông tin shop khai |
| 7 | product_group | Phân loại | 4 nhóm: Không dây (TWS) (1053); Chụp tai (234); Nhét tai (153); Hở tai / một bên (59) | 0 | Loại tai nghe |
| 8 | location_group | Phân loại | 4 nhóm: Nước ngoài (909); TP.HCM (342); Hà Nội (186); Tỉnh khác (62) | 0 | Nơi gửi hàng |
| 9 | is_lazmall | 0/1 | 0 (571), 1 (928) | 0 | Shop thuộc LazMall |
| 10 | positive_seller_rating | Số thực | 67 – 100; trung vị 96 % | 1,4 | % đánh giá tích cực của shop |
| 11 | ship_on_time_rate | Số thực | 61 – 100; trung vị 98 % | 13,1 | % đơn giao đúng hạn của shop |
| 12 | shop_age_years | Số thực | 3 – 15; trung vị 5 năm | 53,4 | Số năm shop hoạt động |
| 13 | shipping_fee | Số nguyên | 0 – 1.928.000; trung vị 32.700 đồng | 7,2 | Phí giao hàng tiêu chuẩn |
| 14 | bluetooth_version_num | Số thực | 3 – 6; trung vị 5,3 | 24,4 | Phiên bản Bluetooth khai trên trang |
| 15 | battery_hours_clean | Số thực | 2 – 100; trung vị 14 giờ | 70,8 | Thời lượng pin khai (đã bỏ giá trị phi lý) |
| 16 | warranty_months | Số thực | 0 – 24; trung vị 0 tháng | 1 | Số tháng bảo hành (0 = không bảo hành) |

Hai điểm cần lưu ý khi đọc dữ liệu. Thứ nhất, giá lệch phải rất mạnh (từ 15 nghìn đến 77,2 triệu đồng, trung vị khoảng 223 nghìn), nên các phân tích về giá đều dùng log10 của giá; 21 tin có giá ngoài ngưỡng IQR được gắn cờ `price_outlier` nhưng vẫn giữ lại. Thứ hai, các thông số kỹ thuật như pin và Bluetooth do shop tự khai nên khuyết nhiều (thời lượng pin khuyết 70,8%), vì vậy nhóm chỉ dùng chúng như thông tin bổ sung, không dùng làm biến chính.
