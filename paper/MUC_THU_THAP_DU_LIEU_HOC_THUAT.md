# Thu thập dữ liệu (bản nháp cho bài báo)

> Bản nháp do AI soạn từ dữ liệu và nhật ký trong repo. Người chạy scraper cần đọc lại, xác nhận các điểm ở mục "Cần xác nhận" rồi viết lại bằng lời của mình.

## 3.1. Nguồn dữ liệu và cách chọn mẫu

Dữ liệu gồm các tin rao bán tai nghe Bluetooth trên Lazada Việt Nam (lazada.vn), do nhóm tự thu thập. Đơn vị quan sát là một tin, xác định bằng mã sản phẩm của sàn. Nhóm không có danh sách đầy đủ các tin trên sàn, nên lấy mẫu từ các trang kết quả tìm kiếm.

Danh sách tin được lấy hai đợt (Hình 1a). Đợt 1, ngày 13/11/2026, dùng từ khóa "tai nghe bluetooth" trên 12 trang kết quả và thu được 444 tin. Đợt 2, ngày 19/11/2026, dùng năm từ khóa trên 52 trang: từ khóa của đợt 1 và "tai nghe không dây", "tai nghe nhét tai bluetooth", "tai nghe chụp tai bluetooth", "tai nghe true wireless". Sau khi bỏ các tin đã có, đợt 2 thêm 1106 tin. Bộ dữ liệu thô có 1550 tin và 80 cột.

## 3.2. Quy trình thu thập

Mỗi tin được đọc ở hai nơi. Trang kết quả tìm kiếm cho tên, giá, mức giảm, lượt bán và nơi gửi. Trang chi tiết cho thông tin shop, đánh giá, phí giao hàng, bảo hành và thông số kỹ thuật. Các trang chi tiết được mở tuần tự, nghỉ ngẫu nhiên 8–20 giây giữa hai tin và 2–4 phút sau mỗi 40 tin.

Phương thức truy cập thay đổi trong quá trình thu thập. Ở lần chạy thử, trình duyệt điều khiển tự động lấy được 49 tin thì gặp CAPTCHA. Từ đó, trang chi tiết được đọc bằng một đoạn mã JavaScript chạy trong trình duyệt Chrome thông thường, do một trợ lý AI nạp và vận hành. Đoạn mã đọc phần chữ hiển thị trên trang và dừng phiên khi phát hiện CAPTCHA; các tin còn lại được đọc ở phiên sau. Tệp trạng thái của đợt 2 ghi nhận bốn lần dừng như vậy. Danh sách tin cũng đến từ hai nguồn: đợt 1 lấy từ dữ liệu JSON của trang tìm kiếm, còn đợt 2 đọc chữ trên thẻ sản phẩm vì cách của đợt 1 bị chặn bằng CAPTCHA.

Cách đọc thẻ sản phẩm làm đợt 2 thiếu một số trường, nên ngày 28–29/11/2026 nhóm bổ sung hai việc. Thứ nhất, đọc lại 149 trang chi tiết đã quá thời gian chờ và lấy được 117 trang. Thứ hai, lấy lại danh sách đợt 2 từ nguồn JSON như đợt 1 và khớp được 788 trong 1106 tin (71,2%); với các tin khớp, thương hiệu, nhãn LazMall và tồn kho lấy theo JSON, còn giá và lượt bán giữ giá trị ngày 19/11. Với 283 tin đợt 2 còn lại trong tập sạch, nhãn LazMall được suy ra từ cam kết hàng chính hãng và được đánh dấu bằng một biến riêng.

## 3.3. Sàng lọc

Từ 1550 tin, nhóm loại 52 tin theo bốn bước (Hình 1b): 37 tin không có trang chi tiết (33 quá thời gian chờ, 4 chỉ xem được trên ứng dụng), 1 tin thuộc danh mục linh kiện thay thế, 13 tin trùng cả tên và shop với một tin khác, và 1 tin giá 77,2 triệu đồng chưa có lượt bán hay đánh giá. Tin cuối bị loại theo quyết định của nhóm sau khi đã xem dữ liệu, không theo ngưỡng đặt trước. Tập sạch có 1498 tin của 333 shop, gồm 441 tin đợt 1 và 1057 tin đợt 2, với 66 cột sau khi bỏ các cột rỗng, hằng số hoặc có dữ liệu dưới 15% và thêm các biến suy ra. Bảng phân tích giữ nguyên 1498 tin, có 42 cột, trong đó 28 cột là đặc trưng ứng viên. Giá trị khuyết được giữ nguyên trong bảng này và chỉ được điền bên trong từng tập huấn luyện.

## 3.4. Hạn chế của dữ liệu

- **Mẫu không ngẫu nhiên.** Tin được chọn theo kết quả tìm kiếm, nên phụ thuộc thuật toán xếp hạng của sàn, năm từ khóa và số trang đã duyệt. Kết quả mô tả các tin dễ được tìm thấy, không đại diện cho mọi tai nghe trên Lazada hay thị trường Việt Nam.
- **Chỉ có hai ngày chụp giá.** Mỗi tin có một mức giá, của ngày 13/11 hoặc 19/11/2026. Dữ liệu không cho phép nói về biến động giá hay ảnh hưởng của các đợt khuyến mãi.
- **Các trường của một tin không cùng thời điểm.** Trang chi tiết đợt 2 được ghi nhận từ 20/11 đến 28/11, tức có thể sau giá niêm yết tới 9 ngày.
- **Hai đợt không hoàn toàn đồng nhất.** Danh sách hai đợt lấy bằng hai cách, và một phần nhãn LazMall của đợt 2 là suy ra.
- **Tập trung theo shop.** Một shop chiếm 278 tin (18,6%), ba shop lớn nhất chiếm 490 tin (32,7%). Các tin cùng shop không độc lập, nên đánh giá chính của bài chia dữ liệu theo shop.
- **Thông số do shop tự khai.** Thời lượng pin hợp lệ khuyết 70,8% và phiên bản Bluetooth khuyết 24,4% số tin.

## 3.5. Cân nhắc đạo đức

Dữ liệu chỉ gồm thông tin hiển thị công khai trên trang bán hàng. Bộ dữ liệu có tên shop nhưng không có tên, tài khoản hay nội dung bình luận của người mua. Mã nguồn không giải CAPTCHA tự động và giãn cách các lượt truy cập để giảm tải cho sàn. Tuy vậy, sau khi trình duyệt tự động bị chặn, nhóm tiếp tục thu thập bằng cách truy cập khác, và nhóm không xin phép Lazada. [Bổ sung sau khi xác nhận: nhóm có đọc điều khoản sử dụng và `robots.txt` trước khi thu thập hay không.] Trong bài báo, tên shop nên được thay bằng mã, và việc công bố dữ liệu thô cần xét lại theo điều khoản của sàn.

## Caption hình

**Hình 1.** Thu thập và sàng lọc dữ liệu. (a) Hai đợt lấy danh sách tin, đọc trang chi tiết và bước bổ sung cho đợt 2; khi gặp CAPTCHA, phiên thu thập dừng và tiếp tục ở phiên sau. (b) Sơ đồ dòng kiểu PRISMA: trục trái là số tin còn lại, khung nét đứt là số tin bị loại và lý do. Bình hành là dữ liệu, chữ nhật là xử lý, thoi là quyết định, trụ là tập dữ liệu lưu trữ. File: `fig_01_data_collection_pipeline_vi`.

**Figure 1.** Data collection and screening. (a) Two listing waves, product-page reading, and gap filling for wave 2; a session stops when a CAPTCHA appears and resumes later. (b) PRISMA-style flow diagram: remaining listings on the left, exclusions with reasons in dashed boxes. Parallelograms denote data, rectangles processes, the diamond a decision, and cylinders stored data sets. File: `fig_01_data_collection_pipeline_en`.

**Hình 2.** Khung đánh giá mô hình. (a) Đánh giá chính bằng nested cross-validation: vòng trong chọn siêu tham số, vòng ngoài chấm điểm; ở cả hai vòng, một shop không nằm ở cả hai phía. Hình vẽ một trong 25 lượt chia ngoài. (b) Đánh giá phụ trên hai tập giữ lại, siêu tham số được chọn riêng trong từng tập học; phần gạch chéo là số tin dùng để chấm. Tiền xử lý được học lại trong từng tập học. Hai tập giữ lại đã được xem trong giai đoạn đồ án môn học, nên chỉ dùng để tham khảo. File: `fig_02_methodology_framework_vi`.

**Figure 2.** Model evaluation framework. (a) Primary evaluation by nested cross-validation: the inner loop selects hyperparameters and the outer loop scores the refitted model; no shop appears on both sides of any split. One of the 25 outer splits is shown. (b) Secondary evaluation on two hold-out sets, with hyperparameters selected within each training set; hatched areas show the number of held-out listings. Preprocessing is refitted within each training set. Both hold-out sets had been inspected during the preceding course project and are reported for reference only. File: `fig_02_methodology_framework_en`.

---

## Phụ lục nội bộ (không đưa vào bài)

### A. Bảng số – nguồn – cách tính

Ký hiệu: RAW = `data/raw/lazada_tai_nghe_1500.csv`; CLEAN = `data/clean/lazada_tai_nghe_clean.csv`; ABT = `data/data_model/lazada_tai_nghe_abt.csv`; DOM = `data/raw/details_dom/`. Các dòng có dấu ✓ được `tools/ve_diagram_thu_thap_hoc_thuat.py` hoặc `tools/ve_diagram_phuong_phap_hoc_thuat.py` tính lại mỗi lần vẽ hình.

| Số | Nguồn | Cách tính |
|---|---|---|
| 1550 × 80 ✓ | RAW | kích thước bảng; `item_id` không trùng |
| 444 / 1106 ✓ | RAW | đếm theo `dot_thu_thap` |
| 12 / 52 trang ✓ | RAW; `lazada_listing_moi_1106.json` | số `search_page` khác nhau của đợt 1; số dòng trong `log` của đợt 2 |
| Tin theo từ khóa, bộ thô: tai nghe bluetooth 561 (444 + 117), nhét tai 285, không dây 284, chụp tai 210, true wireless 210 | RAW | bảng chéo `search_query` × `dot_thu_thap`; khớp README |
| Tin theo từ khóa, tập sạch: 556, 270, 281, 193, 198 (cùng thứ tự) | CLEAN | đếm `search_query` |
| 1513 ✓ | RAW | `co_chi_tiet == 1` |
| 37 = 33 + 4 ✓ | RAW | `detail_status` là `timeout` và `app_only` |
| 1512 ✓ | RAW | bỏ `product_type == "Linh kiện thay thế"` |
| 1499 ✓ | RAW | bỏ `trung_lap == 1` (13 tin) |
| 1498 × 66 ✓ | CLEAN | kích thước bảng; tin bị bỏ cuối cùng có giá 77.245.000 đồng, 0 lượt bán, 0 đánh giá |
| 1498 × 42, 28 đặc trưng ✓ | ABT; `src/dac_trung.py` | kích thước bảng; độ dài `DAC_TRUNG` |
| 441 / 1057 | CLEAN | đếm theo `dot_thu_thap` |
| 333 shop ✓ | CLEAN | số `seller_name` khác nhau |
| 278 tin (18,6%); 490 tin (32,7%) | CLEAN | shop lớn nhất; ba shop lớn nhất 278 + 140 + 72 |
| 149 trang đọc lại ✓ | DOM`hang_cho_cao_lai_2811.json` | độ dài `item_id` |
| 117 trang lấy được ✓ | hàng chờ trên, ghép RAW | số tin có `co_chi_tiet == 1`; cả 117 có `detail_time` ngày 28/11 |
| 788 / 1106 (71,2%) ✓ | RAW, `ghi_chu_sua` | số tin đợt 2 có ghi chú "lấy từ JSON trang tìm kiếm" |
| 283 tin LazMall suy ra | CLEAN | `lazmall_inferred == 1` (288 tin trong bộ thô) |
| 4 lần dừng vì CAPTCHA ở đợt 2 | DOM `lz1500_chitiet_STATUS*captcha*.json` | 4 tệp có `reason: "captcha"`, tại mốc 472, 472, 583 và 992 tin đã đọc |
| 49 tin ở lần chạy thử | `scraper/README.md` mục 2; `logs/01_…log` | theo nhật ký; tin tiếp theo gặp CAPTCHA |
| 13–14/11 và 20–28/11 | RAW, `detail_time` | nhỏ nhất, lớn nhất theo đợt |
| 70,8% và 24,4% khuyết | `bao_cao/bang/nb01_tu_dien_tap_sach.csv` | 100 − 29,2 và 100 − 75,6 |
| 1198/300 và 1191/307 ✓ | ABT | đếm `tap`, `tap_shop`; tập `tap` có 81 shop ở cả hai phía, `tap_shop` có 0 |
| 5 fold × 5 lần, 5 fold trong, 30 cấu hình ✓ | `tools/tuning_va_so_sanh_r2_paper.py` | đọc hằng số trong code |
| Nghỉ 8–20 giây, 2–4 phút mỗi 40 tin | `scraper/lazada_detail_dom.js` | tham số mặc định; lần đọc lại 28/11 theo README là 8–15 giây và 2–3 phút |

### B. Chỗ lệch với tài liệu cũ

1. **117, không phải 116.** README mục 9 cộng 72 + 44 = 116 và ghi còn 33 trang. Dữ liệu cho 117 trong 149, còn 32; trang thứ 33 thuộc đợt 1, không nằm trong hàng chờ. Báo cáo môn học mục 2.1 cũng đang ghi 116.
2. **CAPTCHA ở đợt 2.** Báo cáo môn học chỉ nói bước chi tiết của đợt 1 không gặp CAPTCHA, chưa nói đợt 2 có. Tệp trạng thái cho thấy đợt 2 dừng bốn lần.
3. **`detail_time` của đợt 2 không phải giờ mở trang.** 432 tin có cùng mốc 01:58 ngày 20/11, không thể đọc tuần tự trong một phút; đây nhiều khả năng là giờ gộp tệp. Vì vậy bài chỉ nêu khoảng ngày, không dùng `detail_lag_hours`.
4. **Nhật ký đợt 2 cộng lại được 1090 tin mới**, còn tệp danh sách và dữ liệu có 1106. Chênh 16 tin, đều ở từ khóa "tai nghe không dây" (268 so với 284). Bài dùng 1106.

### C. Cần người chạy scraper xác nhận

- [ ] Sau bốn lần dừng vì CAPTCHA ở đợt 2, phiên sau tiếp tục được bằng cách nào: chờ, hay có người giải CAPTCHA bằng tay?
- [ ] Có đọc điều khoản sử dụng và `robots.txt` của Lazada trước khi thu thập không?
- [ ] Trình duyệt có đăng nhập tài khoản không? Giá hiển thị có thể phụ thuộc tài khoản.
- [ ] 16 tin chênh giữa nhật ký và danh sách đợt 2 đến từ đâu?
- [ ] Tin KZ AN01 (mã 13441144316) đúng là linh kiện, không phải tai nghe hoàn chỉnh? Tên tin ghi "Tai Nghe Bluetooth 5.4 Không Dây KZ AN01".
- [ ] Số trang JSON lấy lại ngày 29/11 là 110 như README? Dữ liệu còn lại không đủ để đếm, nên bài không nêu số này.
