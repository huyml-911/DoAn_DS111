# GIỚI THIỆU

Người mua tai nghe Bluetooth trên Lazada thường gặp cùng một loại sản phẩm với mức giá chênh nhau nhiều lần, trong khi điểm sao gần như sản phẩm nào cũng cao. Đồ án này đứng ở góc nhìn người mua để trả lời hai câu hỏi: yếu tố nào đi cùng giá và lượt bán, và một tin đăng có đang bán ở mức giá hợp lý so với những gì trang sản phẩm cho thấy hay không. Nhóm tự thu thập 1550 tin đăng tai nghe trên Lazada Việt Nam trong hai đợt (13/11 và 19/11/2026), làm sạch còn 1498 tin, sau đó phân tích thăm dò, kiểm định bằng tương quan Pearson, Spearman, Kendall và ANOVA, rồi xây mô hình hồi quy tuyến tính (OLS) dự đoán log giá, có các mô hình hộp đen để kiểm chứng. Kết quả cho thấy nhóm thương hiệu giải thích phần lớn nhất khác biệt về giá (η² = 0,344), điểm sao bị thổi phồng ở sản phẩm ít đánh giá, và giá hầu như không quyết định lượt bán. Mô hình OLS cuối cùng đạt R² 0,562 trên tập kiểm tra và 0,478 với các shop chưa gặp khi huấn luyện; từ đó nhóm đánh dấu được những tin có giá cao hoặc thấp hơn hẳn mức dự đoán để người mua xem lại.

Bộ dữ liệu trong báo cáo do nhóm tự thu thập từ các tin đăng tai nghe công khai trên lazada.vn [1] trong hai đợt 13/11 và 19/11/2026 (bổ sung và sửa lỗi đến 29/11/2026) bằng script do nhóm xây dựng; code thu thập, nhật ký chạy và dữ liệu thô được nộp kèm làm minh chứng. Đề tài do nhóm tự chọn, không dựa trên đề tài hay bộ dữ liệu có sẵn. Nhóm có sử dụng trợ lý AI Claude (Anthropic) để hỗ trợ viết và rà soát code, kể cả script thu thập dữ liệu (được chạy qua tiện ích Claude in Chrome trên trình duyệt của nhóm), chuẩn bị dữ liệu cho dashboard và workbook, soạn bản nháp một số đoạn văn và đối chiếu số liệu trong báo cáo với kết quả chạy. Mọi kết quả đều do nhóm chạy lại, kiểm tra và chịu trách nhiệm; các thành viên giải thích được từng bước đã làm.

# MÔ TẢ BỘ DỮ LIỆU

## Nguồn và cách thu thập

Bộ dữ liệu do nhóm tự thu thập trên sàn thương mại điện tử Lazada Việt Nam (lazada.vn) [1], gồm các tin đăng bán tai nghe. Nhóm thu thập hai đợt. Đợt 1 (13/11/2026) lấy 444 sản phẩm với từ khóa "tai nghe bluetooth". Đợt 2 (19/11/2026) mở rộng thêm 1106 sản phẩm với 5 từ khóa: "tai nghe bluetooth", "tai nghe nhét tai bluetooth", "tai nghe không dây", "tai nghe chụp tai bluetooth" và "tai nghe true wireless".

Mỗi sản phẩm được lấy qua hai bước. Bước 1 lấy danh sách từ trang kết quả tìm kiếm (tên, giá, giá gốc, % giảm, lượt bán, điểm sao, nơi gửi, LazMall). Bước 2 mở trang chi tiết của từng sản phẩm để đọc thông tin shop (tỉ lệ đánh giá tích cực, tỉ lệ giao đúng hạn, số năm hoạt động), số lượt đánh giá, phí giao hàng, bảo hành và thông số kỹ thuật (phiên bản Bluetooth, thời lượng pin, chống nước). Script được viết bằng Python (Playwright) và JavaScript, chạy trong trình duyệt Chrome thật.

Việc thu thập chạy chậm có chủ ý: nghỉ ngẫu nhiên 8–20 giây giữa hai sản phẩm, 5–12 giây giữa hai trang tìm kiếm và 2–4 phút sau mỗi 40 sản phẩm. Nhóm không tự giải hay né captcha; gặp captcha thì dừng. Lần chạy mẫu đầu tiên (đọc trang bằng trình duyệt tự động) bị captcha sau 49 sản phẩm, và lần lấy chi tiết tiếp theo bằng trình duyệt tự động bị captcha ngay sản phẩm đầu tiên. Vì vậy nhóm chuyển sang một script JavaScript chạy trong Chrome thật, đọc phần chữ hiển thị trên trang sản phẩm; với cách này, bước lấy chi tiết của đợt 1 (441 sản phẩm) không gặp captcha. Ngày 19/11, bước lấy danh sách bằng Python lại gặp reCAPTCHA, nên danh sách đợt 2 được lấy bằng cách đọc chữ trên thẻ sản phẩm trong Chrome thật. Dữ liệu thô từng đợt (file JSON), nhật ký chạy và ảnh chụp captcha được giữ lại làm minh chứng trong thư mục `scraper/logs/` và `data/raw/details_dom/`.

Do lấy từ chữ trên thẻ sản phẩm, danh sách đợt 2 ban đầu thiếu một số cột mà đợt 1 có (mã sản phẩm, thương hiệu, LazMall). Ngày 28–29/11, nhóm lấy lại danh sách đợt 2 bằng đúng nguồn JSON của đợt 1 (khớp 788/1106 sản phẩm; các sản phẩm còn lại đã đổi vị trí trên trang tìm kiếm sau 10 ngày) và cào lại 149 trang chi tiết bị quá thời gian chờ (lấy thêm được 116, còn 33 dòng không lấy được). Sau đó nhóm đồng nhất hai đợt (múi giờ, định dạng số, cách viết thương hiệu) và ghi rõ mọi giá trị được suy ra ở cột `ghi_chu_sua`.

## Quy mô và làm sạch

Bộ dữ liệu thô có **1550 dòng × 80 cột**, trong đó 1513 dòng lấy được trang chi tiết. Sau khi làm sạch, bộ dùng để phân tích còn **1498 dòng × 66 cột** (441 dòng đợt 1, 1057 dòng đợt 2) của **333 shop**. Có 52 dòng bị loại:

| Bước | Số dòng loại | Lý do |
|---|---|---|
| Không có trang chi tiết | 37 | trang không tải được hoặc chỉ xem được trên ứng dụng di động, thiếu gần hết thuộc tính |
| Không phải tai nghe hoàn chỉnh | 1 | linh kiện thay thế (module Bluetooth) |
| Tin đăng trùng | 13 | trùng tên và shop với một tin khác, giữ tin đầu tiên |
| Giá cực đoan không đại diện | 1 | tin Kinera Verdandi 77,2 triệu, đắt gấp khoảng 5 lần sản phẩm thứ hai, 0 lượt bán, 0 đánh giá (nhóm quyết định loại ngày 15/12/2026) |

Nhóm cũng bỏ 15 cột hằng số, rỗng hoặc có dữ liệu dưới 15% (ví dụ tỉ lệ phản hồi chat, phân bố số sao 1–5), và thêm các cột suy ra như nhóm thương hiệu, nhóm loại tai nghe, nhóm nơi gửi, log giá, các cờ khuyết và cờ từ khóa trong tên. Tập sạch có 55 cột số và 11 cột chữ. 19 cột còn ô trống. Nhóm không điền bừa: thông số do shop tự khai (pin, chống nước…) được để trống kèm cờ `has_*`, chỉ điền khi có quy tắc chắc chắn (ví dụ không có giá gốc thì % giảm = 0) hoặc suy ra được và đã kiểm chứng (LazMall của đợt 2). Ô trống còn lại được điền bằng trung vị bên trong bước mô hình, chỉ học từ tập huấn luyện.

## Các cột chính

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

# PHƯƠNG PHÁP PHÂN TÍCH

## Quy trình thực hiện

Đề tài đi theo một chuỗi khép kín (Hình 1):
**Thu thập** (2 đợt trên Lazada Việt Nam, 1.550 dòng thô × 80 cột) $\rightarrow$ **Làm sạch và đánh giá 6 tiêu chí chất lượng** (Duy nhất, Hợp lệ, Nhất quán đạt 100% sau làm sạch; Đầy đủ 82,6% $\rightarrow$ 85,6%; Chính xác 93,8% $\rightarrow$ 95,8%; Kịp thời 60,7%, vẫn ở mức "cần xử lý" vì hai đợt chụp ở hai ngày khác nhau và lượt bán bị Lazada làm tròn) $\rightarrow$ tập sạch **1.498 × 66 cột** (đợt 1: 441, đợt 2: 1.057; bỏ 37 dòng không có trang chi tiết, 1 linh kiện, 13 tin lặp và 1 tin giá cực đoan theo quyết định của nhóm; giữ NaN kèm cờ `has_*`) $\rightarrow$ **EDA $\parallel$ kiểm định thống kê** (chạy song song, đối chiếu độ vững theo 2 đợt, khi bỏ shop lớn nhất và khi bỏ ngoại lai) $\rightarrow$ **chốt biến** (từ bàn giao của EDA và kiểm định) $\rightarrow$ **bảng đặc trưng ABT** (1.498 × 42 cột, 28 biến đầu vào theo góc nhìn người mua) $\rightarrow$ **OLS, chọn công thức bằng CV theo shop** (5-fold lặp 10 lần trên train; rút gọn bằng F-test HC3 và chặn phí ship ở 100 nghìn, được M2c 21 biến) $\rightarrow$ **mô hình đối chứng** (Random Forest làm hộp đen kiểm chứng; cây quyết định và Gradient Boosting để so sánh, cùng 21 biến) $\rightarrow$ **đánh giá trên tập test một lần** (`tap` và `tap_shop`) $\rightarrow$ **ứng dụng chấm giá và khuyến nghị cho người mua**.

![Hình 1. Quy trình thực hiện đề tài.](../../bao_cao/hinh/hinh_00_quy_trinh.png){width=15cm}

## Khung mô hình hướng đối tượng

Phần mô hình được viết thành các lớp trong `src/mo_hinh_gia.py`, để thay tập biến dễ dàng và chạy lại cho ra cùng kết quả:
1. **`BienSo`:** khai báo từng biến đầu vào (định lượng / phân loại / cờ 0-1, nhóm tham chiếu, cách xử lý thiếu).
2. **`MauCongThuc`:** một công thức = danh sách biến + phiên bản, **lưu và nạp dạng JSON**.
3. **`KhoCongThuc`:** quản lý các phiên bản công thức (`M0` $\rightarrow$ `M2c`) và ghi nhật ký thí nghiệm (`models/bang_thi_nghiem.csv`, 17 dòng ở lần chạy hiện tại).
4. **`MoHinhGia`** (lớp cơ sở trừu tượng), kế thừa thành **`HoiQuyTuyenTinh`** (OLS, mô hình chính) và **`HopDen`** (Random Forest kiểm chứng); lớp **`KiemChungHopDen`** so điểm và thứ hạng biến của hai mô hình.

Mô hình cuối được huấn luyện lại trên toàn bộ 1.498 dòng, lưu ra `Model/` và nạp lại để kiểm tra: dự đoán của mô hình nạp lại khác mô hình gốc 0 đồng.

## Quy tắc chống rò rỉ dữ liệu

- **Loại biến rò rỉ:** bỏ `original_price` (giá gốc), vì giá = giá gốc × (1 − % giảm) nên giá gốc gần như chứa luôn đáp án ($\rho = 0,944$ với giá).
- **Chia dữ liệu trước mọi bước học, ưu tiên chia theo shop:** tách 80/20 theo hai cách song song: `tap` (1.198 train / 300 test, phân tầng theo thương hiệu × đợt; kiểm định KS phân phối log giá hai tập: $p = 0,82$) và **`tap_shop`** (1.191 / 307, **không shop nào nằm ở cả hai tập**, vì shop lớn nhất chiếm 18,6% mẫu; KS $p = 0,65$). Việc chọn công thức và tham số đều dựa vào **CV theo shop**, để không bị đánh lừa bởi điểm cao do mô hình "nhớ" shop đã gặp.
- **Tiền xử lý nằm trong Pipeline:** điền thiếu (trung vị cho biến số, giá trị phổ biến nhất cho biến phân loại, `SimpleImputer`), chuẩn hóa (`StandardScaler`, chỉ dùng cho mô hình tuyến tính) và mã hóa one-hot (`OneHotEncoder`) được đặt trong `Pipeline`, nên **chỉ học từ phần train** của từng fold CV. Tập test chỉ được dùng **một lần** sau khi đã chốt mô hình.

# PHÂN TÍCH THĂM DÒ

Phân tích thăm dò được làm trên tập sạch 1498 sản phẩm, theo thứ tự đơn biến, hai biến, nhiều biến, rồi kiểm tra độ vững. Nhóm đặt 8 câu hỏi trước khi phân tích (giá có quyết định lượt bán không, thương hiệu và LazMall khác nhau thế nào, điểm sao có đáng tin không, giảm giá có giúp bán chạy không, khai đủ thông tin có liên quan đến lượt bán không, doanh số tập trung hay phân tán, tính năng quảng cáo trong tên gắn với mức giá nào, hàng mượn tên hãng lớn bán ra sao). Phần thăm dò không điền giá trị khuyết: mỗi phép tính chỉ dùng các dòng có dữ liệu ở cột đó. Các câu hỏi về lượt bán dùng 1382 sản phẩm có số liệu lượt bán. Vì dữ liệu gồm hai đợt khác nhau về từ khóa và thời điểm, mỗi phát hiện đều được kiểm tra lại riêng trong từng đợt và khi bỏ các tin giá ngoại lai. Mục này trình bày 5 phát hiện chính; bảng đủ 9 phát hiện nằm ở notebook 02, mục 6.

## Giá, lượt bán và số đánh giá lệch phải rất mạnh

Giá có trung bình khoảng 432 nghìn đồng nhưng trung vị chỉ khoảng 223 nghìn (hệ số bất đối xứng 8,2). Lượt bán có trung bình khoảng 516 nhưng trung vị 25, và giá trị hay gặp nhất là 0. Số đánh giá có trung vị 4. Vì vậy nhóm dùng trung vị thay cho trung bình khi so sánh các nhóm, và dùng thang log10 cho giá, lượt bán và số đánh giá (Hình 2). Điểm sao thì ngược lại, dồn sát mức tối đa: trung vị 4,9 sao và 44,1% sản phẩm có điểm đạt đúng 5,0. Tỉ lệ đánh giá tích cực của shop (trung vị 96%) và tỉ lệ giao đúng hạn (trung vị 98%) cũng dồn sát trần nên khó phân biệt các shop. [nb02 mục 2.1]

![Hình 2. Phân phối giá, lượt bán và số đánh giá, thang thường và thang log.](../../bao_cao/hinh/hinh_01_phan_bo_gia_luot_ban_danh_gia.png){width=15cm}

## Doanh số tập trung vào rất ít sản phẩm và shop

10% sản phẩm bán chạy nhất chiếm 87,2% tổng lượt bán, 20% sản phẩm chiếm 94,7%, hệ số Gini khoảng 0,91, mạnh hơn cả quy tắc 80/20 (Hình 3). Ở cấp shop, 5 trong 308 shop có số liệu chiếm 61,1% lượt bán. Shop có nhiều sản phẩm nhất trong mẫu (Prime Supply_Play Life, 278 sản phẩm, 18,6% mẫu) lại có 79% sản phẩm bán 0 và chỉ đứng thứ 16 về tổng lượt bán: đăng nhiều sản phẩm không có nghĩa là bán nhiều. Phát hiện này giữ ở cả hai đợt (top 10% chiếm 81–87% lượt bán). [nb02 mục 2.3, mục 5]

![Hình 3. Mức độ tập trung lượt bán theo sản phẩm và theo shop.](../../bao_cao/hinh/hinh_02_tap_trung_doanh_so.png){width=15cm}

## Thương hiệu lớn đắt hơn khoảng 3,2 lần nhưng không bán nhiều hơn

Giá trung vị của thương hiệu lớn là 476 nghìn, so với 147 nghìn của hàng không thương hiệu. Thương hiệu lớn giảm giá ít hơn (trung vị 23% so với 31–37%) và khi có bảo hành thì bảo hành dài hơn (trung vị 12 so với 3 tháng). Tuy vậy lượt bán trung vị không cao hơn: 25 so với 31,5 của hàng không thương hiệu; thương hiệu nhỏ thấp nhất với 17 (Hình 4). Hàng không thương hiệu chiếm 45% tổng lượt bán, thương hiệu lớn chỉ 23%. Mức chênh giá giữ chiều ở cả hai đợt nhưng khác về độ lớn (5,5 lần ở đợt 1, 2,3 lần ở đợt 2). [nb02 mục 3.2, mục 5]

Nhãn LazMall không đồng nghĩa với hàng cao cấp. Thương hiệu nhỏ có 84% là shop LazMall và 87% gửi từ nước ngoài, nhưng giá trung vị chỉ khoảng 170 nghìn, gần với hàng không thương hiệu. Riêng với thương hiệu lớn, tin của shop LazMall bán trung vị 32 so với 7 ở shop thường dù giá gần bằng nhau (490 so với 469 nghìn), và chiều này giữ ở cả hai đợt. [nb02 mục 3.2]

![Hình 4. Phân phối giá, lượt bán và % giảm (sản phẩm có giảm) theo nhóm thương hiệu.](../../bao_cao/hinh/hinh_04_so_sanh_nhom_thuong_hieu.png){width=15cm}

## Điểm sao bị thổi phồng khi sản phẩm có ít đánh giá

Với sản phẩm có 1–9 đánh giá, 76% đạt tròn 5,0 sao. Tỉ lệ này giảm đều khi số đánh giá tăng: 36% (10–49 đánh giá), 17% (50–199) và chỉ còn 10% ở nhóm từ 200 đánh giá (Hình 5). Độ lệch chuẩn của điểm cũng giảm từ 0,65 xuống 0,11: càng nhiều đánh giá, điểm càng hội tụ về khoảng 4,8. Điểm sao thậm chí tương quan âm với lượt bán (Spearman −0,25), trong khi số lượt đánh giá (0,84) và số đánh giá có hình/video (0,58) gắn chặt hơn nhiều. Phát hiện này giữ ở cả hai đợt. Với người mua, số lượt đánh giá là tín hiệu đáng tin hơn điểm sao. [nb02 mục 3.3, mục 5]

![Hình 5. Tỉ lệ đạt tròn 5,0 sao (trái) và điểm đánh giá từng sản phẩm (phải) theo số lượt đánh giá.](../../bao_cao/hinh/hinh_05_diem_sao_theo_so_danh_gia.png){width=15cm}

## Giá và mức giảm giá không quyết định lượt bán

Trên toàn bộ mẫu, giá chỉ có quan hệ âm yếu với lượt bán (Spearman −0,17), và chỉ nhóm rẻ nhất (đến 124 nghìn) bán tốt hơn rõ, với lượt bán trung vị 64,5 so với 9–18 ở ba nhóm giá còn lại (Hình 6). Khi tính riêng từng đợt, tương quan này gần bằng 0 (+0,05 ở đợt 1, −0,00 ở đợt 2): chiều âm chung đến từ việc đợt 1 vừa rẻ hơn vừa ít sản phẩm bán 0 hơn. Tương tự, % giảm và lượt bán tương quan dương yếu (0,28) nhưng chỉ còn 0,09 và 0,15 trong từng đợt, và mức giảm gắn với giá (Spearman giữa % giảm và giá là −0,45: hàng giảm sâu là hàng rẻ). % giảm còn dồn bất thường ở đúng 50% (109 sản phẩm) và 23% (398 sản phẩm, gần như toàn bộ từ hai shop đặt cùng một mức giảm). Kết luận thận trọng là nhãn giảm giá lớn chủ yếu là cách trình bày giá của hàng rẻ, chưa có bằng chứng rằng chính mức giảm làm tăng lượt bán. [nb02 mục 2.1, 3.1, 3.4, mục 5]

![Hình 6. Giá và lượt bán theo nhóm thương hiệu (trái), lượt bán trung vị theo tứ phân vị giá (phải).](../../bao_cao/hinh/hinh_03_gia_va_luot_ban.png){width=15cm}

## Tóm tắt và hạn chế

Các phát hiện vững qua hai đợt là: chênh giá theo thương hiệu, điểm sao bị thổi phồng khi ít đánh giá, lượt bán gắn chặt với số đánh giá và doanh số tập trung. Quan hệ giữa giá, % giảm và lượt bán thì không vững, nên báo cáo chỉ nêu là "rất yếu". Ngoài 5 phát hiện trên, notebook 02 còn ghi nhận: khai đủ thông số đi kèm bán tốt hơn ở hàng không thương hiệu (chỉ thấy ở đợt 1), tai nghe có chống ồn chủ động hoặc AI dịch đắt hơn nhưng không bán hơn, hàng mượn tên hãng lớn bán kém, và nơi gửi hàng có liên quan đến lượt bán. Các phát hiện này được kiểm định chính thức bằng tương quan và ANOVA ở mục 5.1.

Đây là các quan hệ tương quan, chưa chứng minh nhân quả. Lượt bán trên Lazada là số tích lũy và bị làm tròn (ví dụ "7.9K"); sản phẩm không hiện "Đã bán" và chưa có đánh giá được tính là bán 0, nhóm này tập trung ở đợt 2 (40% so với 5% ở đợt 1). Giá và lượt bán của đợt 2 không cùng thời điểm với số đánh giá, vì trang chi tiết được lấy dần đến 28/11. [nb02 Hạn chế]

# KẾT QUẢ PHÂN TÍCH

## Kiểm định thống kê: tương quan và ANOVA

Các phát hiện từ EDA được kiểm chứng bằng cả ba hệ số tương quan (**Pearson $r$, Spearman $\rho$, Kendall $\tau$**, mức $\alpha = 0,05$), **10 kiểm định ANOVA một yếu tố** (`stats.f_oneway`, đối chiếu phi tham số Kruskal–Wallis và Levene), hậu nghiệm **Tukey HSD**, **ANOVA hai yếu tố** (tổng bình phương loại II) và kiểm tra độ vững trên 4 tập con (đợt 1, đợt 2, bỏ shop lớn nhất chiếm 18,6% mẫu, bỏ 20 dòng giá ngoại lai).

### Tương quan theo ba phương pháp

![Hình 7. Ba ma trận tương quan Pearson ($r$), Spearman ($\rho$) và Kendall ($\tau$) giữa 12 biến định lượng chính.](../../bao_cao/hinh/hinh_07_heatmap_pearson_spearman_kendall.png){width=15cm}

- **Nhóm biến gắn với giá (`log_price`):** tương quan khá mạnh với giờ pin ($\rho = +0,529$; $n = 438$), trung bình với % đánh giá tích cực của shop ($+0,488$), phiên bản Bluetooth ($+0,410$), điểm sao ($+0,308$), và tương quan âm với % giảm giá ($-0,450$), tuổi shop ($-0,30$). Liên hệ giá – lượt bán rất yếu ($\rho = -0,168$) và biến mất khi xét riêng từng đợt ($+0,053$ ở đợt 1; $-0,002$ ở đợt 2, đều không có ý nghĩa).
- **Hai trường hợp các hệ số khác dấu (lý do cần so sánh 3 hệ số):**
  1. _Điểm sao – lượt bán:_ Pearson dương yếu ($r = +0,069$; $p = 0,041$) nhưng Spearman/Kendall âm ($\rho = -0,248$; $\tau = -0,174$; $p < 10^{-11}$) do 31 sản phẩm dưới 4,0 sao kéo đường thẳng lên; bỏ 31 dòng này Pearson đổi dấu thành $-0,111$ (sản phẩm 5,0 sao bán trung vị 28 so với 127 ở nhóm dưới 5,0 sao).
  2. _Bảo hành – giá:_ $r = +0,21$ nhưng $\rho = -0,056$ do quan hệ **chữ U** (0 tháng: 241 nghìn; 1–11 tháng: 131 nghìn; $\ge 12$ tháng: 640 nghìn) $\rightarrow$ bảo hành đưa vào mô hình ở dạng nhóm (`warranty_group`).

### ANOVA một yếu tố, ANOVA hai yếu tố và độ vững

![Hình 8. Kết quả 10 kiểm định ANOVA một yếu tố (`-log10(p-value)`).](../../bao_cao/hinh/hinh_08_ket_qua_10_anova.png){width=15cm}

| Mã | Giả thuyết kiểm định | $n$ | $F$ | $p$-value | $\eta^2$ | Kết luận chính (Tukey HSD & độ vững) |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **H1** | `log Giá` ~ Nhóm thương hiệu | 1.498 | 391,89 | 1,4e-137 | **0,344** | **Lớn (vững):** TH lớn gấp ~3,8× không TH; ~3,2× TH nhỏ |
| **H2** | `log Giá` ~ LazMall / thường | 1.498 | 109,91 | 7,3e-25 | 0,068 | Trung bình khi xét riêng (xem tương tác C.2) |
| **H3** | `log Giá` ~ Loại tai nghe | 1.498 | 5,73 | 6,7e-04 | 0,011 | Có ý nghĩa nhưng hiệu ứng nhỏ |
| **H4** | `log Lượt bán` ~ Thương hiệu | 1.382 | 7,86 | 4,0e-04 | 0,011 | Rất nhỏ (không vững khi bỏ shop lớn, $p = 0,83$) |
| **H5** | `log Lượt bán` ~ LazMall | 1.382 | 0,92 | 0,339 | 0,001 | Không có khác biệt có ý nghĩa |
| **H6** | `log Lượt bán` ~ Nơi gửi hàng | 1.382 | 38,10 | 1,2e-23 | **0,077** | **Trung bình (vững):** nước ngoài thấp nhất; TP.HCM/tỉnh khác cao nhất |
| **H7** | `log Lượt bán` ~ Loại tai nghe | 1.382 | 6,62 | 1,9e-04 | 0,014 | Có ý nghĩa nhưng hiệu ứng nhỏ |
| **H8** | `log Lượt bán` ~ Mức giảm giá | 1.382 | 54,87 | 5,7e-43 | 0,137 | 21–40% thấp nhất (do 1 shop lớn; bỏ shop $\eta^2 = 0,051$) |
| **H9** | `log Lượt bán` ~ Khai thông tin | 1.382 | 38,72 | 4,3e-17 | **0,053** | **Vững:** khai nhiều (4–5) bán cao hơn vừa (3) và ít (0–2) |
| **H10** | `Điểm sao` ~ Nhóm thương hiệu | 986 | 7,95 | 3,8e-04 | 0,016 | TH lớn cao hơn không TH (+0,127) và TH nhỏ (+0,100) |

_Bảng 2. Tóm tắt 10 kiểm định ANOVA một yếu tố (ANOVA và Kruskal–Wallis cùng kết luận ở cả 10 giả thuyết)._

![Hình 9. ANOVA hai yếu tố (C.2): tương tác giữa nhóm thương hiệu và LazMall lên `log Giá` ($F = 20,08$; $p < 0,0001$).](../../bao_cao/hinh/hinh_09_tuong_tac_thuong_hieu_lazmall.png){width=15cm}

- **ANOVA hai yếu tố C.1 – lượt bán ~ nguồn hàng × mức khai thông tin:** tương tác có ý nghĩa ($F = 13,78$; $p < 0,0001$; vững ở cả 2 đợt). Ở hàng trong nước ($n = 557$), khai càng nhiều thông số bán càng cao (`log_sold`: 1,29 $\rightarrow$ 1,58 $\rightarrow$ 2,00; $F = 23,74$; $p < 10^{-9}$); hàng nước ngoài không theo thứ tự và 58% khai ít thông số.
- **ANOVA hai yếu tố C.2 – giá ~ thương hiệu × LazMall (Hình 9):** thương hiệu chi phối áp đảo ($F = 325,6$), tương tác có ý nghĩa ($F = 20,08$; $p < 0,0001$). Ảnh hưởng chính của LazMall cũng có ý nghĩa ($F = 5,46$; $p = 0,020$) nhưng là trung bình của các ảnh hưởng ngược chiều nên không đọc riêng. Xét trong từng nhóm: LazMall đắt hơn ở không thương hiệu (204 so với 125 nghìn), **rẻ hơn** ở thương hiệu nhỏ (167 so với 203 nghìn) và **không khác biệt** ở thương hiệu lớn (490 so với 469 nghìn, $p = 0,39$). Tương tác chỉ có ý nghĩa ở đợt 1 ($p = 0,021$), nên độ lớn cần đọc thận trọng. Bỏ 20 dòng giá ngoại lai gần như không đổi kết luận.

---

## Mô hình dự đoán giá và so sánh 3 mô hình

### Xây dựng mô hình OLS M2c và diễn giải hệ số theo %

Từ bảng đặc trưng ABT (1.498 dòng × 42 cột, 28 biến đầu vào theo góc nhìn người mua, loại `original_price` vì rò rỉ, $\rho = 0,944$ với giá), dữ liệu được chia 80/20 theo hai cách song song: `tap` (1.198/300, phân tầng thương hiệu × đợt) và `tap_shop` (1.191/307, **0 shop trùng**). Mục tiêu dự đoán là $\log_{10}(\text{giá})$, nên hệ số $b$ đọc thành phần trăm thay đổi giá: $(10^b - 1) \times 100\%$.

Trên tập train, nhóm thử các công thức bằng 5-fold CV (CV theo shop lặp 10 lần): mốc M0 (CV theo shop $-0,061$), cơ sở M1 chỉ có thương hiệu (0,315), đầy đủ M2 28 biến (0,555), rút gọn bằng F-test HC3 còn M2b 21 biến (0,570), và chặn trên phí vận chuyển ở 100 nghìn tạo **M2c (21 biến)** để tránh ngoại suy vô lý từ tin có phí ship 1,93 triệu (giá dự đoán lớn nhất trên train giảm từ 10,8 triệu xuống 2,9 triệu). **M2c** đạt CV tốt nhất (ngẫu nhiên 0,624; theo shop 0,573). Nested CV theo shop (lọc biến bên trong từng fold) cho 0,528 (0,482 – 0,571); điểm test `tap_shop` (0,478) còn thấp hơn mức này một chút.

![Hình 10. Hệ số mô hình OLS M2c đọc theo % thay đổi giá (khoảng tin cậy 95%, sai số chuẩn bền HC3).](../../bao_cao/hinh/hinh_10_he_so_ols_m2c.png){width=15cm}

- **Diễn giải hệ số OLS M2c theo % (các biến khác giữ nguyên, HC3):**
  - _Tăng giá mạnh nhất:_ **thương hiệu lớn** đắt hơn không thương hiệu **+131,4%** (~2,3 lần; KTC 95%: 109% – 157%); thương hiệu nhỏ **+12,7%**; **mượn tên hãng lớn** trong tiêu đề **+116,3%**; **bảo hành $\ge 12$ tháng** **+57,3%** (1–11 tháng không khác 0 tháng, $p = 0,63$). Phí ship chặn 100 nghìn (**+314,3%**) và nơi gửi TP.HCM (**+28,4%** so với nước ngoài) phản ánh loại shop, không đọc riêng từng biến.
  - _Thuộc tính kỹ thuật & shop:_ phiên bản Bluetooth (**+20,0%**/phiên bản); chống ồn ANC (**+19,1%**); nhét tai / chụp tai (**+21,2% / +19,1%** so với TWS); điểm sao (**+12,6%**/sao, $p = 0,023$); trang có khai giờ pin (**+12,5%**), có % giao đúng hạn (**+22,2%**); % shop tích cực (**+8,8%**/điểm). Ngược lại, % giảm giá đi kèm giá thấp hơn (**$-0,9\%$**/điểm %), lượt bán gấp 10 lần đi kèm giá thấp hơn 8,1% (liên hệ, không phải nhân quả).
- **Kiểm tra giả định & độ nhạy:** không đa cộng tuyến (VIF lớn nhất $= 2,44 < 5$). Phần dư đuôi dày (Jarque–Bera $= 193,1$) và phương sai không đồng nhất (Breusch–Pagan $= 174,0$; $p \approx 0$) $\rightarrow$ dùng sai số chuẩn bền **HC3** và ngưỡng tỉ số giá (2× / 0,5×) thay vì khoảng dự đoán chuẩn. Khi bỏ 15 dòng giá ngoại lai trong train ($R^2_{\text{hiệu chỉnh}}$ 0,646 $\rightarrow$ 0,654) hoặc bỏ `phi_ship_chan` ($R^2_{\text{hiệu chỉnh}} = 0,591$), cả 8 biến cốt lõi giữ nguyên dấu và $p \le 0,0312$.

### Đánh giá trên tập test và so sánh 3 kiểu mô hình (+ hộp đen kiểm chứng)

Trên cùng 21 biến của M2c và cùng Pipeline chống rò rỉ, nhóm so **hồi quy tuyến tính OLS M2c** với **cây quyết định** (thử độ sâu 1–12 $\rightarrow$ chọn sâu 7, 45 lá), **Gradient Boosting** (lưới 8 tổ hợp $\rightarrow$ chọn 300 cây, tốc độ học 0,05, sâu 3) và hộp đen kiểm chứng **Random Forest** (notebook 05). Quy tắc chọn đặt trước: chỉ thay OLS nếu mô hình khác hơn ít nhất **0,03 $R^2$ ở CV theo shop**.

| Mô hình (cùng 21 biến M2c) | CV ngẫu nhiên | CV theo shop | Test `tap` ($R^2$ / RMSE log) | Test `tap_shop` ($R^2$ / RMSE log) | MAE log (`tap_shop`) | Sai số TV % (`tap_shop`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| M0 mốc (chỉ hệ số chặn) | $-0,004$ | $-0,061$ | 0,000 / 0,442 | 0,000 / 0,402 | 0,321 | 86,6% |
| **1. Hồi quy OLS M2c (chính) ★** | 0,624 | 0,573 | 0,562 / 0,293 | **0,478 / 0,290** | 0,232 | 61,3% |
| 2. Cây quyết định (sâu 7, 45 lá) | 0,603 | 0,430 | 0,612 / 0,275 | $-0,105$ / 0,422 | 0,303 | 61,6% |
| 3. Gradient Boosting (300 cây) | 0,714 | **0,597** | 0,707 / 0,239 | 0,425 / 0,305 | 0,237 | 55,7% |
| 4. Random Forest (kiểm chứng) | 0,706 | 0,569 | 0,705 / 0,240 | 0,474 / 0,291 | **0,224** | **47,5%** |

_Bảng 3. So sánh các mô hình trên train (CV 5-fold; theo shop lặp 10 lần) và trên tập test `tap` ($n = 300$), `tap_shop` ($n = 307$)._

![Hình 11. Kết quả trên tập test của mô hình OLS M2c: giá thật so với dự đoán.](../../bao_cao/hinh/hinh_11_test_gia_that_va_du_doan.png){width=15cm}

![Hình 12. $R^2$ CV ngẫu nhiên và CV theo shop của 3 kiểu mô hình trên train (cho thấy hiệu ứng "nhớ shop" của mô hình cây).](../../bao_cao/hinh/hinh_12_so_sanh_3_mo_hinh_cv.png){width=15cm}

- **Kết luận chọn mô hình:** các mô hình cây đạt điểm cao ở CV ngẫu nhiên và `tap` (0,61–0,71) nhờ "nhớ" shop đã gặp, nhưng với shop mới (`tap_shop`) cây đơn tụt xuống $-0,105$ (kém cả lấy giá trung bình). Gradient Boosting hơn OLS **0,025** ở CV theo shop (0,597 so với 0,573) – gần nhưng **chưa tới** ngưỡng 0,03 đặt trước – nên **giữ OLS M2c**. Trên `tap_shop`, OLS có $R^2$ và RMSE log tốt nhất (0,478; 0,290), nhưng **không thắng mọi chỉ số**: Gradient Boosting và Random Forest có sai số trung vị % thấp hơn (55,7% và 47,5% so với 61,3%), tức đoán sát hơn ở sản phẩm điển hình nhưng sai lớn hơn ở một số sản phẩm khó. Ba mô hình đồng ý về các biến quan trọng nhất (thương hiệu, % shop tích cực, phí ship; tương quan thứ hạng permutation importance 0,76 – 0,91). Vì vậy chọn OLS M2c vì đúng quy tắc đặt trước và **giải thích được bằng hệ số**, không phải vì chính xác hơn hẳn với shop mới.

## Ứng dụng chấm giá và khuyến nghị cho người mua

### Chấm giá ngoài mẫu cho 1.498 sản phẩm

Mô hình OLS M2c được huấn luyện lại trên toàn bộ 1.498 sản phẩm (lưu trọng số ra JSON/CSV, nạp lại cho cùng dự đoán). Để không sản phẩm nào bị chấm bởi một mô hình đã thấy chính nó, giá dự đoán được tính **ngoài mẫu** bằng 5-fold (`ket_qua_du_doan.csv`, sai số trung vị 41,8%). Mỗi tin được gắn nhãn tham khảo theo tỉ số **giá niêm yết / giá dự đoán**:

- **1.162 sản phẩm (77,6%) – trong khoảng bình thường** (tỉ số từ 0,5 đến 2 lần).
- **181 sản phẩm (12,1%) – đắt hơn hẳn (≥ 2 lần giá dự đoán):** nên kiểm tra lý do chênh giá trước khi mua. Đứng đầu là các mẫu **cao cấp chính hãng** (Bose Ultra Open, AirPods Max 2, Sony WF-1000XM6), vì dữ liệu không có biến cho biết dòng sản phẩm cao cấp hay phổ thông, nên mô hình định giá chúng như tai nghe thương hiệu lớn bình thường. Nhãn này **không** có nghĩa là tin bán đắt vô lý.
- **155 sản phẩm (10,3%) – rẻ hơn hẳn (≤ 0,5 lần giá dự đoán):** vùng nên cảnh giác hàng nhái hoặc tin câu khách. Ví dụ: tin "Wh-1000XM5" (mang tên một mẫu Sony cao cấp, xếp vào nhóm không thương hiệu) giá **250 nghìn đồng**, trong khi mô hình dự đoán khoảng **1,19 triệu** (tỉ số 0,21). Các tin có tỉ số thấp nhất chủ yếu là tai nghe giá rất thấp (15 – 49 nghìn) bị mô hình đoán cao lên, một phần do mô hình kéo giá về giữa.

### Khuyến nghị cho người mua tai nghe trên Lazada

1. **Không tin điểm 5,0 sao khi ít đánh giá:** 76% sản phẩm có 1–9 đánh giá đạt tròn 5,0 sao, so với chỉ 10% ở nhóm từ 200 đánh giá (nơi điểm hội tụ về khoảng 4,8). Nên xem **số lượt đánh giá** (Spearman 0,84 với lượt bán) và **đánh giá có hình/video** (0,58) thay vì chỉ nhìn điểm sao.
2. **Cảnh giác tin mượn tên hãng lớn và nhãn "-50%":**
   - 54 tin không thương hiệu nhưng mượn tên hãng lớn có giá trung vị khoảng 365 nghìn (OLS: đắt hơn hàng không thương hiệu khác 116,3%) nhưng bán kém (lượt bán trung vị 9,5) $\rightarrow$ kiểm tra cột **thương hiệu chính thức** của tin, và đặc biệt cẩn thận với nhóm 155 tin rẻ hơn hẳn.
   - % giảm giá tương quan âm với giá ($\rho = -0,45$), phân phối có hai đỉnh bất thường ở 23% và 50% $\rightarrow$ nhãn "-50%" chủ yếu là cách trình bày giá của hàng rẻ, không đồng nghĩa với món hời.
3. **Hiểu đúng LazMall:**
   - **LazMall không đồng nghĩa với cao cấp:** ở nhóm thương hiệu nhỏ, 84% là LazMall (87% gửi từ nước ngoài) nhưng giá trung vị chỉ khoảng 170 nghìn; trong nhóm này LazMall còn rẻ hơn shop thường (Hình 9).
   - Khi mua **thương hiệu lớn**, nên ưu tiên LazMall: giá gần như bằng shop thường (490 so với 469 nghìn) nhưng lượt bán trung vị cao hơn hẳn (32 so với 7), giữ ở cả hai đợt.
4. **Ưu tiên tin khai đủ thông số và bảo hành từ 12 tháng:** hàng gửi trong nước khai đủ thông số có lượt bán cao hơn (ANOVA H6, C.1 – đây là liên hệ, chưa phải nhân quả). Chỉ bảo hành **từ 12 tháng** mới đi kèm mức giá cao hơn rõ (+57,3%); bảo hành 1–11 tháng không khác không bảo hành.
5. **Dùng giá dự đoán để sàng lọc nhanh:** gặp tin trong nhóm **181 tin đắt ≥ 2 lần**, xác minh đó có phải dòng cao cấp chính hãng không; gặp tin trong nhóm **155 tin rẻ ≤ 0,5 lần**, xem kỹ ảnh thật từ người mua và uy tín shop (% đánh giá tích cực) trước khi đặt.

**Giới hạn:** mô hình chỉ giải thích khoảng 56% biến động log giá trên tập test ($R^2 = 0,562$; với shop mới 0,478) và không thấy chất lượng thật hay hàng nhái. Nhãn "đắt/rẻ hơn hẳn" là gợi ý nên xem kỹ, không phải kết luận tin đó bán sai giá.

## Dashboard Power BI và workbook

Để người mua (và người chấm) tự khám phá kết quả mà không cần chạy code, nhóm xây một dashboard Power BI gồm ba trang, mỗi trang trả lời một nhóm câu hỏi. Trang "Thị trường" cho bức tranh chung (số sản phẩm, số shop, giá và lượt bán trung vị, tỉ lệ LazMall, phân bố giá, mức tập trung doanh số theo shop). Trang "Yếu tố đi cùng giá" đặt cạnh nhau các phát hiện ở mục 4 và kết quả ANOVA ở mục 5.1. Trang "Giá có hợp lý không" so giá thật với giá mô hình M2c dự đoán ngoài mẫu, cho phép lọc ra 181 tin "đắt hơn hẳn" và 155 tin "rẻ hơn hẳn" kèm đường dẫn tới trang sản phẩm (Hình 13).

Dữ liệu được Python xuất sẵn theo mô hình hình sao (star schema): một bảng sự kiện 1498 sản phẩm, tám bảng phân loại nối một chiều, và bốn bảng kết quả tính sẵn (nhật ký làm sạch, ANOVA, hệ số OLS, so sánh ba mô hình) không nối quan hệ, được ghi rõ là không đổi theo bộ lọc. Bố cục đi từ thẻ chỉ số tới biểu đồ so sánh rồi bảng chi tiết; tiêu đề mỗi biểu đồ là câu hỏi hoặc kết luận; màu nhóm thương hiệu trùng với hình trong báo cáo.

Để chắc chắn dashboard hiển thị đúng, nhóm đối chiếu 9 chỉ số ở 8 ngữ cảnh lọc (toàn bộ, từng đợt, LazMall, tai nghe không dây, từng nhóm thương hiệu): giá trị do các công thức DAX trong Power BI tính được khớp với Python ở cả 72/72 phép so, chênh lệch lớn nhất 0,00005 do làm tròn. Ngoài ra, workbook Excel 13 sheet tập hợp từ điển dữ liệu, điểm chất lượng trước và sau làm sạch, nhật ký làm sạch, kết quả tương quan, ANOVA, nhật ký thí nghiệm và hệ số mô hình, cùng 100 dòng đối chiếu giá trị thô với giá trị sau làm sạch; mọi ô do Python ghi từ bảng notebook đã tính, không có công thức Excel.

![Hình 13. Trang "Giá có hợp lý không" của dashboard.](../../bao_cao/hinh/dashboard_trang3.png){width=15cm}

# KẾT LUẬN

Đề tài đã đi trọn chuỗi phân tích dữ liệu tai nghe Bluetooth trên Lazada Việt Nam (1.498 sản phẩm do nhóm tự thu thập qua 2 đợt): đánh giá 6 tiêu chí chất lượng, làm sạch, EDA, kiểm định thống kê, xây dựng khung mô hình hướng đối tượng và so sánh các kiểu mô hình dự đoán giá. Kết quả cho thấy **thương hiệu** là yếu tố đi cùng giá mạnh nhất (ANOVA $\eta^2 = 0,344$; theo OLS, thương hiệu lớn đắt hơn hàng không thương hiệu khoảng 131,4% khi các yếu tố khác như nhau), tiếp theo là uy tín shop, nơi gửi và phí ship (dấu hiệu của loại shop), bảo hành từ 12 tháng. Doanh số cực kỳ tập trung (10% sản phẩm chiếm 87,2% lượt bán), và điểm 5,0 sao bị thổi phồng ở tin ít đánh giá (76% sản phẩm có 1–9 đánh giá đạt tròn 5,0 sao). Mô hình hồi quy tuyến tính **OLS M2c (21 biến)** giải thích khoảng 56% biến động log giá trên tập test chính ($R^2 = 0,562$, sai số trung vị 45,7%), nhưng chỉ khoảng 48% với shop mới ($R^2 = 0,478$, sai số trung vị 61,3%). Gradient Boosting chỉ hơn OLS 0,025 $R^2$ ở CV theo shop (chưa tới ngưỡng 0,03 đặt trước), nên nhóm giữ OLS vì dễ giải thích; ba kiểu mô hình cùng đồng ý thương hiệu, uy tín shop và phí ship là các yếu tố chính. Ứng dụng cho người mua: 181 tin "đắt hơn hẳn" và 155 tin "rẻ hơn hẳn" giá dự đoán là những tin nên xem kỹ.

- **Hạn chế:** dữ liệu quan sát tại hai thời điểm, nên kết quả là liên hệ thống kê, chưa phải nhân quả; lượt bán bị Lazada làm tròn ở sản phẩm bán nhiều; dữ liệu không có biến cho biết dòng sản phẩm cao cấp hay phổ thông, nên mô hình định giá thấp các mẫu cao cấp; tập `tap_shop` còn rò rỉ chéo nhẹ vì công thức M2c được chọn trên tập train của `tap`.
- **Hướng phát triển:** bổ sung thông tin dòng sản phẩm, thu thập thêm nhiều shop để đánh giá tốt hơn với shop mới, và đưa mô hình chấm giá vào dashboard để người mua tự tra.

# TÀI LIỆU THAM KHẢO

[1] Lazada Việt Nam, danh mục và trang chi tiết sản phẩm tai nghe Bluetooth do nhóm tự thu thập, https://www.lazada.vn, truy cập 13/11/2026 và 19/11/2026.

[2] F. Pedregosa, G. Varoquaux, A. Gramfort, V. Michel, B. Thirion et al., "Scikit-learn: Machine Learning in Python", *Journal of Machine Learning Research*, vol. 12, pp. 2825–2830, 2011.

[3] S. Seabold, J. Perktold, "Statsmodels: Econometric and Statistical Modeling with Python", *Proceedings of the 9th Python in Science Conference (SciPy)*, 2010.

[4] P. Virtanen, R. Gommers, T. E. Oliphant, M. Haberland, T. Reddy et al., "SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python", *Nature Methods*, vol. 17, pp. 261–272, 2020.

[5] W. McKinney, "Data Structures for Statistical Computing in Python", *Proceedings of the 9th Python in Science Conference (SciPy)*, pp. 56–61, 2010.

[6] Slide bài giảng môn DS111 – Phân tích dữ liệu, Bài 01–05.

# PHỤ LỤC: PHÂN CÔNG NHIỆM VỤ

Nhóm 30, lớp DS111.R11, ngành Khoa học máy tính (KHMT).

| STT | Thành viên | MSSV | Nhiệm vụ |
|---:|---|---|---|
| 1 | Đào Xuân Minh Trí | 24521826 | Viết lại notebook làm sạch và EDA (01, 02); bổ sung notebook 04, bản đầu notebook 05, 06; dashboard Power BI và đối chiếu số; mục 5.4; kịch bản demo; công cụ kiểm tra tiến độ, README. Làm thay Trí Phan: gộp bộ hỏi–đáp, phân tích bổ sung I1, I2 (notebook 07). |
| 2 | Phan Minh Trí | 24521843 | Kiểm định tương quan và ANOVA (notebook 03); cải tiến mô hình (notebook 05, 06); báo cáo mục 3, 5.1–5.3 (kết quả và khuyến nghị cho người mua), mục 6. |
| 3 | Lê Minh Huy | 24520667 | Viết scraper và thu thập dữ liệu 2 đợt; chạy lại notebook 01–03, notebook 04 (chuẩn bị đặc trưng); báo cáo mục 1, 2, 4 và hình quy trình; rà workbook; gộp slide. |

