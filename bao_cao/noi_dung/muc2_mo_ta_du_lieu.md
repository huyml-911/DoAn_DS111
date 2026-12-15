# 2. MÔ TẢ BỘ DỮ LIỆU

> Số cập nhật 15/12/2026 sau khi loại tin Kinera (bảng 1 lấy lại từ `bao_cao/so_lieu/bang_mo_ta_du_lieu.md`).
>
> Bản nháp (Claude soạn 14/12/2026 từ `scraper/README.md`, `bao_cao/so_lieu/bang_mo_ta_du_lieu.md`, `bao_cao/bang/nb01_nhat_ky_lam_sach.csv`). Huy Lê đọc lại, sửa thành lời của mình và kiểm lại từng số trước khi tick E2.
>
> Đã đối chiếu 14/12 với `scraper/README.md` (mục 2, 4, 8, 9), `dashboard/du_lieu/Ref_PheuLamSach.csv`, notebook 01 (nguyên tắc làm sạch) và `Model/trong_so_ols_M2c_v1.csv`. Một điểm nhóm cần tự quyết khi viết cam kết (A5): theo `scraper/README.md`, script JavaScript được nạp và chạy qua Claude in Chrome, và lần cào lại 28/11 cũng do Claude in Chrome chạy. Mục 2 chưa ghi điều này; nếu nhóm chọn bản cam kết ghi cụ thể thì nên thêm một câu ở đây.

## 2.1. Nguồn và cách thu thập

Bộ dữ liệu do nhóm tự thu thập trên sàn thương mại điện tử Lazada Việt Nam (lazada.vn) [1], gồm các tin đăng bán tai nghe. Nhóm thu thập hai đợt. Đợt 1 (13/11/2026) lấy 444 sản phẩm với từ khóa "tai nghe bluetooth". Đợt 2 (19/11/2026) mở rộng thêm 1106 sản phẩm với 5 từ khóa: "tai nghe bluetooth", "tai nghe nhét tai bluetooth", "tai nghe không dây", "tai nghe chụp tai bluetooth" và "tai nghe true wireless".

Mỗi sản phẩm được lấy qua hai bước. Bước 1 lấy danh sách từ trang kết quả tìm kiếm (tên, giá, giá gốc, % giảm, lượt bán, điểm sao, nơi gửi, LazMall). Bước 2 mở trang chi tiết của từng sản phẩm để đọc thông tin shop (tỉ lệ đánh giá tích cực, tỉ lệ giao đúng hạn, số năm hoạt động), số lượt đánh giá, phí giao hàng, bảo hành và thông số kỹ thuật (phiên bản Bluetooth, thời lượng pin, chống nước). Script được viết bằng Python (Playwright) và JavaScript, chạy trong trình duyệt Chrome thật.

Việc thu thập chạy chậm có chủ ý: nghỉ ngẫu nhiên 8–20 giây giữa hai sản phẩm, 5–12 giây giữa hai trang tìm kiếm và 2–4 phút sau mỗi 40 sản phẩm. Nhóm không tự giải hay né captcha; gặp captcha thì dừng. Lần chạy mẫu đầu tiên (đọc trang bằng trình duyệt tự động) bị captcha sau 49 sản phẩm, và lần lấy chi tiết tiếp theo bằng trình duyệt tự động bị captcha ngay sản phẩm đầu tiên. Vì vậy nhóm chuyển sang một script JavaScript chạy trong Chrome thật, đọc phần chữ hiển thị trên trang sản phẩm; với cách này, bước lấy chi tiết của đợt 1 (441 sản phẩm) không gặp captcha. Ngày 19/11, bước lấy danh sách bằng Python lại gặp reCAPTCHA, nên danh sách đợt 2 được lấy bằng cách đọc chữ trên thẻ sản phẩm trong Chrome thật. Dữ liệu thô từng đợt (file JSON), nhật ký chạy và ảnh chụp captcha được giữ lại làm minh chứng trong thư mục `scraper/logs/` và `data/raw/details_dom/`.

Do lấy từ chữ trên thẻ sản phẩm, danh sách đợt 2 ban đầu thiếu một số cột mà đợt 1 có (mã sản phẩm, thương hiệu, LazMall). Ngày 28–29/11, nhóm lấy lại danh sách đợt 2 bằng đúng nguồn JSON của đợt 1 (khớp 788/1106 sản phẩm; các sản phẩm còn lại đã đổi vị trí trên trang tìm kiếm sau 10 ngày) và cào lại 149 trang chi tiết bị quá thời gian chờ (lấy thêm được 116, còn 33 dòng không lấy được). Sau đó nhóm đồng nhất hai đợt (múi giờ, định dạng số, cách viết thương hiệu) và ghi rõ mọi giá trị được suy ra ở cột `ghi_chu_sua`.

## 2.2. Quy mô và làm sạch

Bộ dữ liệu thô có **1550 dòng × 80 cột**, trong đó 1513 dòng lấy được trang chi tiết. Sau khi làm sạch, bộ dùng để phân tích còn **1498 dòng × 66 cột** (441 dòng đợt 1, 1057 dòng đợt 2) của **333 shop**. Có 52 dòng bị loại:

| Bước | Số dòng loại | Lý do |
|---|---|---|
| Không có trang chi tiết | 37 | trang không tải được hoặc chỉ xem được trên ứng dụng di động, thiếu gần hết thuộc tính |
| Không phải tai nghe hoàn chỉnh | 1 | linh kiện thay thế (module Bluetooth) |
| Tin đăng trùng | 13 | trùng tên và shop với một tin khác, giữ tin đầu tiên |
| Giá cực đoan không đại diện | 1 | tin Kinera Verdandi 77,2 triệu, đắt gấp khoảng 5 lần sản phẩm thứ hai, 0 lượt bán, 0 đánh giá (nhóm quyết định loại ngày 15/12/2026) |

Nhóm cũng bỏ 15 cột hằng số, rỗng hoặc có dữ liệu dưới 15% (ví dụ tỉ lệ phản hồi chat, phân bố số sao 1–5), và thêm các cột suy ra như nhóm thương hiệu, nhóm loại tai nghe, nhóm nơi gửi, log giá, các cờ khuyết và cờ từ khóa trong tên. Tập sạch có 55 cột số và 11 cột chữ. 19 cột còn ô trống. Nhóm không điền bừa: thông số do shop tự khai (pin, chống nước…) được để trống kèm cờ `has_*`, chỉ điền khi có quy tắc chắc chắn (ví dụ không có giá gốc thì % giảm = 0) hoặc suy ra được và đã kiểm chứng (LazMall của đợt 2). Ô trống còn lại được điền bằng trung vị bên trong bước mô hình, chỉ học từ tập huấn luyện.

## 2.3. Các cột chính

Bảng 1 mô tả 16 cột cốt lõi dùng trong phân tích. Phạm vi và % khuyết được tính bằng code trên tập sạch 1498 dòng. Đủ 80 cột của bộ thô được mô tả trong từ điển dữ liệu `data/raw/data_dictionary_lazada.csv` (dự kiến đưa vào phụ lục).

**Bảng 1. Các cột cốt lõi của tập dữ liệu sạch**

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

Hai điểm cần lưu ý khi đọc dữ liệu. Thứ nhất, giá lệch phải rất mạnh (từ 15 nghìn đến 14,99 triệu đồng, trung vị khoảng 223 nghìn), nên các phân tích về giá đều dùng log10 của giá; 20 tin có giá ngoài ngưỡng IQR được gắn cờ `price_outlier` nhưng vẫn giữ lại. Thứ hai, các thông số kỹ thuật như pin và Bluetooth do shop tự khai nên khuyết nhiều (thời lượng pin khuyết 70,8%, phiên bản Bluetooth khuyết 24,4%); việc shop có khai hay không cũng là thông tin, nên mô hình dùng thêm cờ `has_battery`, `has_bluetooth` bên cạnh giá trị.
