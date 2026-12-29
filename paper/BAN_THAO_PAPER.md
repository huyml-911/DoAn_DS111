# Đánh giá theo người bán trong dự đoán giá trên sàn thương mại điện tử: bằng chứng từ tai nghe Bluetooth trên Lazada Việt Nam

*Seller-Grouped Evaluation of Price Prediction on E-commerce Platforms: Evidence from Bluetooth Headphones on Lazada Vietnam*

Đào Xuân Minh Trí, Phan Minh Trí, Lê Minh Huy (thứ tự tác giả và tác giả liên hệ: chờ thống nhất với thầy)

<!-- ===== PHẦN NỘI BỘ: xóa trước khi nộp ===== -->

> **BẢN NHÁP CÓ AI HỖ TRỢ, lập ngày 29/12/2026.** Người phụ trách từng mục phải kiểm lại số, đọc tài liệu được trích và viết lại bằng lời của mình. Không nộp nguyên văn bản này. Nguồn của số nằm trong chú thích HTML ngay sau mỗi đoạn, bảng.
>
> **Điều kiện trước khi nộp:** thầy cho ý kiến về quyền dùng dữ liệu Lazada (mục 7).
>
> **Số liệu:** đã đủ cho mọi mục. Còn trống: ô `[CẦN ĐỌC]` ở Bảng 1, bảng mô tả biến ở mục 3, phần khai báo.

### Cần đọc toàn văn trước khi giữ câu trích

Chưa ai đọc toàn văn bài nào dưới đây. Đọc xong thì đánh dấu; nếu bài không đỡ được câu trích thì sửa hoặc bỏ câu đó. "TM" là mới xác nhận thông tin thư mục, "TT" là mới đọc tóm tắt.

| Xong | Khóa | Mức hiện có | Dùng ở mục |
|:-:|---|:-:|---|
| [ ] | `lancaster1966` | TM | 2.1 |
| [ ] | `rosen1974` | TM | 2.1, 4.1 |
| [ ] | `bajari2025` | TT | 2.1 |
| [ ] | `listianingrum2021` | TT | 2.1, 2.2 (Bảng 1) |
| [ ] | `wang2024lazada` | TT | 1, 2.2 (cần xem họ chia dữ liệu thế nào) |
| [ ] | `lam2023shopee` | TT | 2.2 |
| [ ] | `tadelis2016` | TT | 2.2, 6 |
| [ ] | `park2026` | TT | 2.2, 6 |
| [ ] | `kaufman2012` | TT | 2.3, 3.3 |
| [ ] | `kapoor2023` | TT | 1 |
| [ ] | `roberts2017` | TT | 1, 2.3, 4.3 |
| [ ] | `deppner2022` | TT | 2.2 (Bảng 1), 2.3, 6 |
| [ ] | `thalji2026` | TT, một phần mục 3.3 | 2.2 (Bảng 1), 2.3, 6 |
| [ ] | `guignard2024` | TT | 2.3 |
| [ ] | `brown2025` | TT | 3.4 |
| [ ] | `mackinnon1985` | TT của bản 1983 | 4.1 |
| [ ] | `long2000` | TT | 4.1 |
| [ ] | `cameron2015` | TM | 4.1 |
| [ ] | `grinsztajn2022` | TT | 4.2 |
| [ ] | `varma2006` | TT | 4.3 |
| [ ] | `cawley2010` | TT | 4.3 |
| [ ] | `nadeau2003` | TM | 4.3 |

<!-- ===== HẾT PHẦN NỘI BỘ ===== -->

## Tóm tắt

> Phụ trách: Đào Xuân Minh Trí · Việc còn lại: viết lại sau cùng, sau khi các mục khác đã duyệt; dịch tiếng Anh.

Khi chia tin rao ngẫu nhiên để đánh giá mô hình dự đoán giá, tin của cùng một shop có thể nằm ở cả phần học lẫn phần chấm. Bài báo so sánh cách chia ngẫu nhiên với cách chia theo shop trên 1498 tin tai nghe Bluetooth của 333 shop, lấy từ kết quả tìm kiếm trên Lazada Việt Nam trong tháng 11/2026. Chúng tôi ước lượng một mô hình hedonic cho log10 giá và mười mô hình học máy trên cùng 20 biến. R² khi chia ngẫu nhiên cao hơn khi chia theo shop ở mọi mô hình. Khoảng chênh là 0,042 (KTC 95%: 0,019–0,063) ở hồi quy OLS và từ 0,064 đến 0,119 ở bốn mô hình tổ hợp cây; kết quả giữ nguyên hướng khi bỏ shop lớn nhất. Theo nested cross-validation chia theo shop, Extra Trees đạt R² 0,593 và OLS đạt 0,518, nhưng chênh lệch này không đạt mức ý nghĩa 5% sau hiệu chỉnh Holm. Trong mô hình hedonic, bốn đặc điểm đi cùng giá cao hơn ở mọi phép thử độ vững: thương hiệu lớn, tên mượn hãng lớn, bảo hành từ 12 tháng và tỉ lệ đánh giá tích cực của shop. Sai số với shop chưa gặp còn lớn, nên dự đoán chỉ phù hợp làm giá tham chiếu để xem kỹ hơn. Kết quả giới hạn ở một sàn, một loại hàng và hai ngày thu thập giá.

<!-- nguồn: bang/bang_so_sanh_mo_hinh_r2_bo_phi_ship.csv; bang/bang_so_sanh_kiem_dinh_cap.csv; bang/bang_bo_sung_khoang_chenh.csv; MINH_BACH_BIEN_VA_KET_QUA.md mục 1, 4; MUC_THU_THAP_DU_LIEU_HOC_THUAT.md mục 3.1, 3.3 -->

**Từ khóa:** giá hedonic; dự đoán giá; cross-validation theo nhóm; rò rỉ dữ liệu; thương mại điện tử.

## 1. Giới thiệu

> Phụ trách: Đào Xuân Minh Trí · Việc còn lại: đọc `wang2024lazada`, `kapoor2023`, `roberts2017`; viết lại đoạn mở đầu bằng ví dụ của nhóm.

Người mua tai nghe Bluetooth trên sàn thương mại điện tử gặp nhiều tin có mô tả giống nhau nhưng giá khác nhau. Một mô hình dự đoán giá từ đặc điểm của tin có thể cho một mức tham chiếu. Mức này chỉ có ích nếu sai số trên những tin chưa gặp đủ nhỏ.

Học máy đã được dùng để dự đoán giá hàng điện tử trên Lazada [@wang2024lazada]. Câu hỏi của chúng tôi là sai số của loại mô hình này nên được đo thế nào. Một shop thường đăng nhiều tin, và các tin đó có chung tỉ lệ đánh giá, nơi gửi hàng và phong cách đặt tên. Khi chia tin ngẫu nhiên, mô hình được chấm trên những shop mà nó đã thấy lúc học. Nghiên cứu về dữ liệu có cấu trúc cho thấy cross-validation ngẫu nhiên có thể đánh giá thấp sai số trong tình huống như vậy [@roberts2017]. Rò rỉ dữ liệu cũng đã được ghi nhận ở nhiều lĩnh vực dùng học máy [@kapoor2023].

Trong phạm vi tìm kiếm của chúng tôi, chưa thấy bài nào đo mức lạc quan do cụm người bán khi dự đoán giá trên sàn thương mại điện tử. Đây không phải tổng quan hệ thống. <!-- nguồn: TONG_QUAN_VA_NOI_NOP.md mục 1.2. Nếu wang2024lazada đã chia theo shop thì phải bỏ đoạn này. -->

Bài báo trả lời ba câu hỏi:

- **RQ1.** Đặc điểm nào của sản phẩm, shop và tin đăng đi cùng giá niêm yết, và liên hệ nào còn đứng vững khi tính đến phụ thuộc trong cùng shop?
- **RQ2.** R² khi chia ngẫu nhiên cao hơn R² khi chia theo shop bao nhiêu, và khoảng chênh khác nhau thế nào giữa mô hình tuyến tính và mô hình cây?
- **RQ3.** Khi dự đoán cho shop chưa gặp, mô hình phức tạp có còn hơn hồi quy hedonic không, và sai số có đủ nhỏ để làm giá tham chiếu không?

Bài báo có ba đóng góp: (i) đo khoảng chênh giữa hai cách chia cho 11 mô hình trên cùng tập biến; (ii) báo cáo hệ số hedonic với sai số chuẩn cụm theo shop và các phép thử độ vững; (iii) kiểm tra rò rỉ từng biến, với một trường hợp cụ thể là phí vận chuyển. Chia theo nhóm không phải phương pháp mới; phần bổ sung là số đo cho trường hợp nhóm là người bán.

<!-- nguồn: DE_CUONG_PAPER.md mục 2, 3 -->

## 2. Nghiên cứu liên quan

### 2.1. Giá hedonic

> Phụ trách: Đào Xuân Minh Trí · Việc còn lại: đọc toàn văn `listianingrum2021`; đối chiếu biến và cách đọc hệ số với bài của nhóm.

Cách tiếp cận hedonic xem hàng hóa là một tập đặc điểm và xem giá là hàm của các đặc điểm đó. Nền tảng của hướng này là lý thuyết tiêu dùng của Lancaster [@lancaster1966] và mô hình thị trường ẩn của Rosen [@rosen1974]. Với dữ liệu bán lẻ trực tuyến, một nghiên cứu ở Indonesia dùng giá điện thoại thu thập từ các trang thương mại điện tử, kết hợp hồi quy tuyến tính với mô hình cây [@listianingrum2021]. Một nghiên cứu khác học đặc trưng từ văn bản và ảnh sản phẩm để dự đoán giá hàng may mặc trên Amazon [@bajari2025]. Bài báo này dùng các đặc điểm có cấu trúc và một số từ khóa trong tên, không dùng ảnh.

### 2.2. Dự đoán giá trên sàn và uy tín người bán

> Phụ trách: Đào Xuân Minh Trí (có thể chuyển cho Lê Minh Huy) · Việc còn lại: đọc toàn văn để điền cột "Cách chia dữ liệu" của Bảng 1.

Nghiên cứu gần nhất với chúng tôi về nguồn dữ liệu so sánh hồi quy tuyến tính, Random Forest và XGBoost cho giá hàng điện tử trên Lazada [@wang2024lazada]. Ở Việt Nam, học máy đã được dùng để nhận diện sản phẩm bị đặt giá sai từ dữ liệu thương mại điện tử [@lam2023shopee]. Chúng tôi không gán nhãn đúng hay sai cho giá.

Về uy tín người bán, đã có tổng quan về hệ thống phản hồi trên sàn và các thiên lệch của nó [@tadelis2016]. Một nghiên cứu về đấu giá hàng điện tử tân trang dùng mô hình giải thích được để phân tích tín hiệu người bán [@park2026].

**Bảng 1. Các nghiên cứu gần nhất.**

| Nghiên cứu | Dữ liệu | Mô hình | Cách chia dữ liệu |
|---|---|---|---|
| [@listianingrum2021] | 1120 điện thoại, Indonesia | OLS, Random Forest, XGBoost | [CẦN ĐỌC] |
| [@wang2024lazada] | Hàng điện tử trên Lazada | Hồi quy tuyến tính, Random Forest, XGBoost | [CẦN ĐỌC] |
| [@deppner2022] | Giá thuê nhà | Mô hình cây | Theo không gian |
| [@thalji2026] | 10.921 tin xe cũ, Jordan | [CẦN ĐỌC] | Theo nhóm tin gần trùng |
| Bài báo này | 1498 tin tai nghe, Lazada Việt Nam | OLS và 10 mô hình khác | Ngẫu nhiên và theo shop |

<!-- nguồn: TONG_QUAN_VA_NOI_NOP.md mục 1.1 -->

### 2.3. Rò rỉ và dữ liệu có cụm

> Phụ trách: Phan Minh Trí · Việc còn lại: đọc `deppner2022`, `thalji2026`, `guignard2024`; viết rõ khác biệt giữa cụm không gian, cụm tin gần trùng và cụm người bán.

Rò rỉ dữ liệu xảy ra khi mô hình được học từ thông tin đáng lẽ không có lúc dự đoán [@kaufman2012]. Rò rỉ có thể đến từ một biến, chẳng hạn một biến được tính từ giá. Nó cũng có thể đến từ cách chia, khi các quan sát phụ thuộc nhau nằm ở cả hai phía. Với loại thứ hai, một hướng xử lý là chia theo khối hoặc theo nhóm [@roberts2017].

Với giá thuê nhà, cross-validation theo không gian được đề xuất để xử lý phụ thuộc giữa các vị trí gần nhau [@deppner2022]. Với xe cũ, các tin gần trùng được xếp vào cùng một nhóm trước khi chia [@thalji2026]. Số phần tử bị rò rỉ khi chia ngẫu nhiên dữ liệu có cụm cũng đã được phân tích về mặt tổ hợp [@guignard2024]. Bài báo này xét một loại cụm khác: các tin của cùng một người bán.

## 3. Dữ liệu

### 3.1. Thu thập

> Phụ trách: Lê Minh Huy · Việc còn lại: xác nhận cách tiếp tục sau CAPTCHA, trạng thái đăng nhập, 16 tin lệch giữa nhật ký và danh sách đợt 2.

Dữ liệu là các tin tai nghe Bluetooth trên lazada.vn. Đơn vị quan sát là một tin, xác định bằng mã sản phẩm của sàn. Mẫu lấy từ các trang kết quả tìm kiếm.

Danh sách tin được lấy hai đợt (Hình 1). Đợt 1, ngày 13/11/2026, dùng một từ khóa trên 12 trang và thu được 444 tin. Đợt 2, ngày 19/11/2026, dùng năm từ khóa trên 52 trang và thêm 1106 tin mới. Bộ thô có 1550 tin. Giá, mức giảm, lượt bán và nơi gửi lấy từ trang tìm kiếm; các trường còn lại lấy từ trang chi tiết. Theo thiết lập mặc định, các trang chi tiết được mở tuần tự, nghỉ 8–20 giây giữa hai tin và 2–4 phút sau mỗi 40 tin.

Ở lần chạy thử, trình duyệt tự động gặp CAPTCHA sau 49 tin. Từ đó, trang chi tiết được đọc bằng mã JavaScript chạy trong trình duyệt Chrome thông thường, do một trợ lý AI nạp và vận hành. Mã dừng phiên khi phát hiện CAPTCHA, và các tin còn lại được đọc ở phiên sau. Đợt 2 ghi nhận bốn lần dừng như vậy.

Ngày 28–29/11/2026, chúng tôi đọc lại 149 trang chi tiết đã quá thời gian chờ và lấy được 117 trang. Chúng tôi cũng lấy lại danh sách đợt 2 từ nguồn JSON và khớp được 788 trong 1106 tin (71,2%). Với các tin khớp, giá và lượt bán vẫn là giá trị ngày 19/11.

<!-- nguồn: MUC_THU_THAP_DU_LIEU_HOC_THUAT.md mục 3.1, 3.2, phụ lục A -->

![Hình 1](hinh/fig_01_data_collection_pipeline_vi.png)

**Hình 1.** Thu thập và sàng lọc dữ liệu. (a) Hai đợt lấy danh sách, đọc trang chi tiết và bước bổ sung cho đợt 2. (b) Số tin còn lại và số tin bị loại ở từng bước.

### 3.2. Làm sạch

> Phụ trách: Lê Minh Huy · Việc còn lại: xác nhận tin linh kiện bị loại; thêm bảng mô tả biến (trung bình, trung vị, tỉ lệ).

Từ 1550 tin, 52 tin bị loại: 37 tin không có trang chi tiết, 1 tin thuộc danh mục linh kiện, 13 tin trùng cả tên và shop với tin khác, và 1 tin giá 77,2 triệu đồng chưa có lượt bán hay đánh giá. Tin cuối bị loại sau khi đã xem dữ liệu, không theo ngưỡng đặt trước. Tập sạch có 1498 tin của 333 shop, gồm 441 tin đợt 1 và 1057 tin đợt 2.

Shop lớn nhất có 278 tin, chiếm 18,6% mẫu; ba shop lớn nhất chiếm 32,7%.

<!-- nguồn: MUC_THU_THAP_DU_LIEU_HOC_THUAT.md mục 3.3, 3.4 -->

### 3.3. Biến

> Phụ trách: Đào Xuân Minh Trí · Việc còn lại: thêm bảng giải thích biến rút gọn từ `bang/bang_giai_thich_20_bien_bo_phi_ship.csv`.

Biến mục tiêu là log10 của giá niêm yết. Bảng phân tích có 28 biến ứng viên. Giá gốc không nằm trong số này, vì giá gốc cùng với phần trăm giảm cho biết gần như chính xác giá bán, một dạng rò rỉ từ biến [@kaufman2012]. Từ 28 biến, 21 biến được giữ theo F-test với sai số HC3 trên tập huấn luyện, ngưỡng p < 0,05; cờ khuyết được giữ nếu biến đi cùng còn trong mô hình. <!-- nguồn: MINH_BACH_BIEN_VA_KET_QUA.md mục 2, 5; bang/bang_minh_bach_ro_ri_gia.csv -->

Khi kiểm tra từng biến, chúng tôi thấy phí vận chuyển có rò rỉ giá, tập trung ở shop lớn nhất. Shop này chỉ dùng hai mức phí. Cả 69 tin giá từ 566 nghìn đồng trở lên có phí 529.000 đồng, còn 208 trong 209 tin giá từ 520 nghìn đồng trở xuống có phí 32.700 đồng. Một ngưỡng giá đủ để đoán đúng mức phí của 99,6% số tin. Khi bỏ biến phí, R² ngoài mẫu của OLS bên trong shop này giảm từ 0,527 còn 0,193. <!-- nguồn: MINH_BACH_BIEN_VA_KET_QUA.md mục 5; bang/bang_minh_bach_bang_chung_khac.csv; bang/bang_minh_bach_ro_ri_gia.csv -->

Vì lý do đó, kết quả chính của bài dùng **20 biến**, tức bộ 21 biến bỏ phí vận chuyển. Quyết định này được đưa ra **sau khi đã thấy kết quả của cả hai bộ biến**, nên bộ 21 biến được báo cáo để đối chiếu. Bỏ phí vận chuyển làm R² của mọi mô hình giảm, trừ cây quyết định. <!-- nguồn: MINH_BACH_BIEN_VA_KET_QUA.md mục 1, 5; KET_QUA_MO_HINH_R2_TUNING.md mục 2.2 -->

Hai mươi biến gồm ba nhóm và các cờ khuyết. Nhóm sản phẩm có thương hiệu, loại tai nghe, phiên bản Bluetooth, chống nước và từ khóa trong tên. Nhóm shop có tỉ lệ đánh giá tích cực, tỉ lệ giao đúng hạn và nơi gửi. Nhóm tin đăng có phần trăm giảm giá, điểm sao, lượt bán, số biến thể và bảo hành. "Tên mượn hãng lớn" chỉ các tin được xếp vào nhóm không thương hiệu nhưng tên có nhắc tới một hãng lớn. Giá trị khuyết của biến số được điền bằng trung vị học từ phần huấn luyện. <!-- nguồn: MINH_BACH_BIEN_VA_KET_QUA.md mục 3 -->

### 3.4. Đạo đức và quyền dữ liệu

> Phụ trách: Lê Minh Huy viết, Đào Xuân Minh Trí duyệt · Việc còn lại: xác nhận nhóm có đọc điều khoản và `robots.txt` trước khi thu thập không; sửa theo ý kiến thầy.

Thu thập dữ liệu web cho nghiên cứu đặt ra các vấn đề pháp lý và đạo đức [@brown2025]. Dữ liệu của chúng tôi chỉ gồm thông tin hiển thị trên trang bán hàng, không có tên, tài khoản hay bình luận của người mua. Mã thu thập không giải CAPTCHA tự động. Tuy vậy, chúng tôi đã tiếp tục bằng cách truy cập khác sau khi trình duyệt tự động bị chặn, và chúng tôi không xin phép Lazada.

Bản điều khoản áp dụng cho ngày 13/11 và 19/11 hạn chế sao chép và lưu trữ nội dung khi chưa có phép. Bản có hiệu lực từ 26/11/2026 cấm công cụ tự động thu thập dữ liệu và cấm dùng nội dung để huấn luyện mô hình học máy khi chưa có phép. Bước bổ sung ngày 28–29/11 diễn ra sau ngày này. Trong bài, người bán không được nêu tên, và dữ liệu thô không được công bố kèm bài.

<!-- nguồn: MUC_THU_THAP_DU_LIEU_HOC_THUAT.md mục 3.5; TONG_QUAN_VA_NOI_NOP.md mục 4. Câu cuối chỉ đúng khi Drive và dữ liệu thô trong repo công khai đã được xử lý. -->

## 4. Phương pháp

### 4.1. Mô hình hedonic

> Phụ trách: Đào Xuân Minh Trí · Việc còn lại: viết công thức theo mẫu của nơi nộp; đọc `cameron2015`, `long2000`.

Chúng tôi ước lượng hồi quy OLS theo cách tiếp cận hedonic [@rosen1974]:

log10(giá_i) = β₀ + Σ_k β_k x_ik + ε_i

trong đó x_ik là đặc điểm k của tin i. Khi x_k tăng một đơn vị và các biến khác giữ nguyên, giá khác đi (10^β_k − 1) × 100%. Các hệ số chỉ mô tả liên hệ.

Hệ số được ước lượng trên tập huấn luyện 1198 tin của 284 shop. Chúng tôi báo cáo hai loại sai số chuẩn. HC3 xử lý phương sai không đều [@mackinnon1985; @long2000] nhưng không xử lý phụ thuộc giữa các tin cùng shop. Vì vậy, kết luận dựa trên sai số cụm theo shop [@cameron2015]. Do kích thước cụm rất lệch, chúng tôi bổ sung p-value từ wild cluster bootstrap với 1999 lần lặp. <!-- nguồn: MINH_BACH_BIEN_VA_KET_QUA.md phần mở đầu, mục 3 -->

### 4.2. Mô hình học máy

> Phụ trách: Phan Minh Trí · Việc còn lại: thêm tài liệu gốc của từng thuật toán vào `references.bib`.

Mười một mô hình được so sánh: bốn mô hình tuyến tính (OLS, Ridge, Lasso, ElasticNet), SVR với nhân RBF, cây quyết định và năm mô hình tổ hợp cây (Random Forest, Extra Trees, Gradient Boosting, HistGradientBoosting, XGBoost). Hai mốc tham chiếu là giá trung bình và mô hình chỉ có nhóm thương hiệu. Mô hình cây được ưu tiên vì vẫn mạnh trên dữ liệu bảng cỡ vừa [@grinsztajn2022]. Mười mô hình có siêu tham số đều được thử 30 cấu hình (Bảng 2).

**Bảng 2. Không gian siêu tham số.**

| Mô hình | Khoảng tìm |
|---|---|
| Ridge | alpha 1e-3 – 1e4 |
| Lasso | alpha 1e-5 – 1 |
| ElasticNet | alpha 1e-5 – 1; l1_ratio 0,05 – 1 |
| SVR-RBF | C 1e-2 – 1e2; gamma 1e-4 – 1; epsilon 0,01 – 0,3 |
| Cây quyết định | max_depth 2 – 15; min_samples_leaf 1 – 50; ccp_alpha 1e-5 – 1e-2 |
| Random Forest, Extra Trees | max_depth không giới hạn, 5, 8, 12, 20; min_samples_leaf 1 – 20; max_features 0,1 – 1 |
| Gradient Boosting | n_estimators 50 – 600; learning_rate 0,01 – 0,3; max_depth 2 – 6; min_samples_leaf 1 – 30; subsample 0,6 – 1; max_features 0,2 – 1 |
| HistGradientBoosting | max_iter 50 – 600; learning_rate 0,01 – 0,3; max_leaf_nodes 4 – 63; min_samples_leaf 5 – 60; l2_regularization 1e-3 – 10 |
| XGBoost | n_estimators 50 – 600; learning_rate 0,01 – 0,3; max_depth 2 – 8; min_child_weight 1 – 20; subsample 0,6 – 1; colsample_bytree 0,4 – 1; reg_lambda 0,1 – 30 |

<!-- nguồn: bang/bang_tuning_sieu_tham_so.csv; KET_QUA_MO_HINH_R2_TUNING.md mục 1 -->

### 4.3. Cách đánh giá

> Phụ trách: Phan Minh Trí · Việc còn lại: đọc `varma2006`, `nadeau2003`; bổ sung tài liệu cho hiệu chỉnh Holm vào `references.bib`.

**Đánh giá chính** là nested cross-validation chia theo shop (Hình 2). Dùng cùng một vòng cross-validation để vừa chọn siêu tham số vừa báo cáo sai số có thể cho kết quả lạc quan [@varma2006; @cawley2010]. Vòng ngoài chia shop thành 5 phần và lặp 5 lần, cho 25 lượt chấm. Vòng trong chia 5 phần theo shop để chọn siêu tham số. Điền khuyết, chuẩn hóa và mã hóa được học lại trong từng phần huấn luyện.

**So sánh hai cách chia** được thực hiện trên cùng tập huấn luyện 1198 tin. Với mỗi mô hình, chúng tôi giữ nguyên siêu tham số và chỉ đổi cách chia: ngẫu nhiên theo tin, hoặc theo shop như khuyến nghị cho dữ liệu có cấu trúc [@roberts2017]. Mỗi cách dùng 5 phần, lặp 5 lần. "Khoảng chênh" là R² khi chia ngẫu nhiên trừ R² khi chia theo shop. Siêu tham số được chọn trên chính tập này, nên chỉ đọc chênh lệch, không đọc từng giá trị R².

**Độ bất định của khoảng chênh** được tính trên cả 1498 tin với bảy mô hình. Hai cách chia có cỡ phần bằng nhau. Siêu tham số cố định ở cấu hình được chọn nhiều nhất trong nested cross-validation. Khoảng tin cậy lấy từ bootstrap theo shop 10.000 lần trên dự đoán ngoài mẫu. Bootstrap này không huấn luyện lại mô hình, nên khoảng tin cậy có thể hẹp hơn thực tế. Phép tính được lặp lại sau khi bỏ shop lớn nhất.

**Phép thử với tin cùng shop** dùng 22 shop có từ 12 tin trở lên. Với mỗi shop, chúng tôi chấm một tập tin cố định khi phần huấn luyện chứa 0, 1, 2, 5 hoặc 10 tin khác của chính shop đó. Thêm tin cùng shop thì bớt số tin tương ứng của shop khác, nên cỡ huấn luyện không đổi. Mỗi shop có một trọng số.

<!-- nguồn: PHAN_TICH_BO_SUNG.md mục 2 -->

**So sánh với OLS** dùng kiểm định t hiệu chỉnh cho lấy mẫu lặp lại [@nadeau2003] trên 25 lượt chấm, với p-value hiệu chỉnh Holm cho 10 so sánh. Đây là phép xấp xỉ khi các phần chia theo shop có kích thước không đều. Hai tập giữ lại, một chia ngẫu nhiên (300 tin) và một chia theo shop (307 tin), chỉ để tham khảo vì đã được xem trong đồ án môn học trước đó.

R² được tính trên log10 giá. Sai số trung vị là trung vị của 10^|e| − 1, với e là sai số trên thang log10.

<!-- nguồn: KET_QUA_MO_HINH_R2_TUNING.md mục 1, 2.5, 3; MUC_THU_THAP_DU_LIEU_HOC_THUAT.md phụ lục A -->

![Hình 2](hinh/fig_02_methodology_framework_vi.png)

**Hình 2.** Khung đánh giá. (a) Nested cross-validation theo shop, vẽ một trong 25 lượt chia ngoài. (b) Hai tập giữ lại dùng để tham khảo.

## 5. Kết quả

### 5.1. Đặc điểm đi cùng giá (RQ1)

> Phụ trách: Đào Xuân Minh Trí · Việc còn lại: viết lại phần đọc hệ số; quyết định giữ Bảng 3 trong bài hay chuyển phụ lục.

Bốn liên hệ giữ dấu dương ở mọi mẫu và mọi cách chọn biến đã thử (Bảng 3, Hình 5): thương hiệu lớn, tên mượn hãng lớn, bảo hành từ 12 tháng và tỉ lệ đánh giá tích cực của shop. Trên tập huấn luyện, cả bốn có p < 0,001 với sai số cụm.

**Bảng 3. Phần trăm chênh lệch giá đi cùng bốn đặc điểm chính, bộ 20 biến.** "ns": p cụm ≥ 0,05.

| Đặc điểm | Gốc [KTC 95% cụm] | Bỏ shop lớn nhất | Chỉ đợt 1 | Chỉ đợt 2 | 21 biến | 300 tin test |
|---|---:|---:|---:|---:|---:|---:|
| Thương hiệu lớn (so với không thương hiệu) | +161,8 [129,7; 198,4] | +163,3 | +267,9 | +125,2 | +131,4 | +117,1 |
| Tên mượn hãng lớn | +109,6 [66,6; 163,6] | +109,8 | +78,9 | +121,5 | +116,3 | +123,7 |
| Bảo hành ≥ 12 tháng (so với không bảo hành) | +50,3 [18,3; 90,9] | +50,4 | +143,3 | +16,5 (ns) | +57,3 | +83,0 |
| Đánh giá tích cực (+1 điểm %) | +7,5 [4,8; 10,2] | +7,7 | +7,1 | +7,2 | +8,8 | +5,1 |

<!-- nguồn: MINH_BACH_BIEN_VA_KET_QUA.md mục 3 (Bảng 1), mục 4 (Bảng 2), mục 4b; bang/bang_minh_bach_do_vung_bo_phi_ship.csv -->

Độ lớn kém ổn định hơn dấu. Chênh lệch đi cùng thương hiệu lớn là +267,9% ở đợt 1 và +125,2% ở đợt 2. Chúng tôi vì vậy chỉ kết luận rằng giá của nhóm này cao khoảng gấp đôi trở lên so với hàng không thương hiệu có cùng các đặc điểm còn lại. Liên hệ với bảo hành từ 12 tháng cùng dấu nhưng không đạt mức 5% khi chỉ dùng đợt 2. <!-- nguồn: MINH_BACH_BIEN_VA_KET_QUA.md mục 4 -->

Với HC3, 20 trong 28 hệ số có p < 0,05; với sai số cụm còn 16, và với wild cluster bootstrap còn 13. Bốn hệ số mất ý nghĩa khi chuyển từ HC3 sang sai số cụm: loại nhét tai, chống nước có mã IP, tỉ lệ giao đúng hạn và cờ có hiện tỉ lệ này. Thương hiệu nhỏ là trường hợp không chắc: p cụm là 0,019 với 20 biến và 0,062 với 21 biến, còn p bootstrap là 0,059 với 20 biến. <!-- nguồn: MINH_BACH_BIEN_VA_KET_QUA.md mục 1, 3, 4b; bang/bang_giai_thich_20_bien_bo_phi_ship.csv -->

Phần trăm giảm giá cần đọc riêng, vì nó có quan hệ cơ học với giá bán. Tăng 10 điểm phần trăm giảm đi cùng giá thấp hơn 9,3%, trong khi phần cơ học một mình tương ứng với 15,4%. Phần chênh phản ánh việc tin giảm sâu hơn có giá gốc niêm yết cao hơn. <!-- nguồn: MINH_BACH_BIEN_VA_KET_QUA.md mục 5 -->

![Hình 5](hinh/fig_05_ols_hc3_forest_plot_academic_bo_phi_ship_vi.png)

**Hình 5.** Phần trăm chênh lệch giá theo từng biến, bộ 20 biến (n = 1198, 284 shop). Thanh dày: KTC 95% với HC3; thanh mảnh: KTC 95% cụm theo shop.

### 5.2. Khoảng chênh giữa hai cách chia (RQ2)

> Phụ trách: Phan Minh Trí · Việc còn lại: viết lại đoạn diễn giải bằng lời mình; cân nhắc gộp Bảng 4 với Hình 7a.

Chia ngẫu nhiên cho R² cao hơn chia theo shop ở cả 11 mô hình (Bảng 4). Với 20 biến, khoảng chênh là 0,038 ở bốn mô hình tuyến tính, từ 0,047 đến 0,091 ở năm mô hình tổ hợp và 0,129 ở cây quyết định.

**Bảng 4. R² theo hai cách chia, cùng tập huấn luyện (n = 1198).**

| Mô hình | Ngẫu nhiên, 20 biến | Theo shop, 20 biến | Khoảng chênh, 20 biến | Hơn OLS, 20 biến: ngẫu nhiên → theo shop | Khoảng chênh, 21 biến |
|---|---:|---:|---:|---:|---:|
| Extra Trees | 0,640 | 0,594 | 0,047 | +0,067 → +0,058 | 0,075 |
| Random Forest | 0,643 | 0,572 | 0,071 | +0,070 → +0,036 | 0,137 |
| Gradient Boosting | 0,673 | 0,588 | 0,085 | +0,099 → +0,052 | 0,089 |
| XGBoost | 0,669 | 0,578 | 0,091 | +0,095 → +0,042 | 0,101 |
| HistGradientBoosting | 0,628 | 0,547 | 0,081 | +0,054 → +0,011 | 0,096 |
| SVR-RBF | 0,633 | 0,576 | 0,056 | +0,059 → +0,040 | 0,061 |
| Ridge | 0,575 | 0,537 | 0,038 | +0,002 → +0,001 | 0,046 |
| ElasticNet | 0,574 | 0,536 | 0,038 | +0,001 → 0,000 | 0,047 |
| Lasso | 0,574 | 0,536 | 0,038 | 0,000 → 0,000 | 0,047 |
| OLS | 0,574 | 0,536 | 0,038 | – | 0,046 |
| Cây quyết định | 0,523 | 0,395 | 0,129 | −0,050 → −0,141 | 0,169 |

<!-- nguồn: bang/bang_so_sanh_mo_hinh_r2_bo_phi_ship.csv và bang/bang_so_sanh_mo_hinh_r2.csv, cột r2_cv_ngau_nhien, r2_cv_shop_tap; các hiệu tính từ số chưa làm tròn -->

Hệ quả là lợi thế của mô hình phức tạp so với OLS nhỏ hơn khi chia theo shop. Lợi thế của Extra Trees gần như giữ nguyên (+0,067 và +0,058), còn của Random Forest giảm khoảng một nửa (+0,070 và +0,036). Với 21 biến, lợi thế của Random Forest gần như không còn (+0,094 và +0,003). Mức giảm phụ thuộc cả vào mô hình lẫn bộ biến. <!-- nguồn: như Bảng 4; DE_CUONG_PAPER.md mục 6 -->

Các số trên là ước lượng điểm trên tập huấn luyện. Trên cả 1498 tin, khoảng chênh có KTC 95% nằm trên 0 ở cả bảy mô hình được tính (Hình 7a): 0,042 [0,019; 0,063] ở OLS, 0,064 [0,031; 0,098] ở Extra Trees, 0,080 [0,039; 0,122] ở Random Forest, 0,089 [0,041; 0,136] ở Gradient Boosting và 0,119 [0,059; 0,175] ở XGBoost. Lợi thế so với OLS giảm khi chia theo shop ở Random Forest (0,038 [0,012; 0,065]), Gradient Boosting (0,047 [0,018; 0,076]) và XGBoost (0,077 [0,037; 0,115]). Với Extra Trees, mức giảm là 0,022 [−0,001; 0,044], chưa đủ để kết luận. XGBoost đứng đầu khi chia ngẫu nhiên nhưng đứng thứ tư khi chia theo shop. <!-- nguồn: bang/bang_bo_sung_khoang_chenh.csv; PHAN_TICH_BO_SUNG.md mục 3 -->

Khoảng chênh không phải do một shop tạo ra. Khi bỏ shop lớn nhất, nó vẫn trên 0 ở mọi mô hình, từ 0,035 ở Ridge đến 0,106 ở XGBoost. <!-- nguồn: bang/bang_bo_sung_bo_shop_lon_nhat.csv; PHAN_TICH_BO_SUNG.md mục 5 -->

Trên cùng tập tin được chấm, sai số giảm khi phần huấn luyện có thêm tin cùng shop (Hình 7b). Với 10 tin cùng shop, sai số tuyệt đối trung bình trên thang log10 giảm 4,6% ở OLS và từ 10,5% đến 13,4% ở bốn mô hình cây. XGBoost và Gradient Boosting giảm nhiều hơn OLS ở cả ba cách chọn nhóm shop đã thử; với Random Forest và Extra Trees, kết luận thay đổi theo nhóm shop. <!-- nguồn: bang/bang_bo_sung_co_che_k.csv; PHAN_TICH_BO_SUNG.md mục 4 -->

![Hình 7](hinh/fig_07_seller_leakage_gap_vi.png)

**Hình 7.** (a) R² khi chia ngẫu nhiên trừ R² khi chia theo shop, với KTC 95% bootstrap theo shop. (b) Thay đổi sai số khi phần huấn luyện có k tin cùng shop, so với k = 0 (22 shop). [Đánh số lại hình theo thứ tự xuất hiện.]

**So sánh mô hình trên shop chưa gặp.** Bảng 5 và Hình 3 trình bày nested cross-validation trên toàn bộ 1498 tin.

**Bảng 5. Nested cross-validation chia theo shop.** KTC của hiệu là 95%, chưa hiệu chỉnh cho nhiều so sánh.

| Mô hình | R², 20 biến | Hiệu so với OLS [KTC 95%] | p Holm | Sai số trung vị, 20 biến | R², 21 biến |
|---|---:|---:|---:|---:|---:|
| Extra Trees | 0,593 | +0,075 [0,022; 0,129] | 0,078 | 43,3% | 0,617 |
| Random Forest | 0,570 | +0,052 [−0,005; 0,109] | 0,634 | 44,9% | 0,589 |
| Gradient Boosting | 0,564 | +0,047 [−0,024; 0,117] | 1,000 | 44,9% | 0,606 |
| XGBoost | 0,563 | +0,045 [−0,027; 0,116] | 1,000 | 45,3% | 0,599 |
| HistGradientBoosting | 0,552 | +0,034 [−0,046; 0,113] | 1,000 | 46,8% | 0,583 |
| SVR-RBF | 0,550 | +0,032 [−0,015; 0,080] | 1,000 | 43,1% | 0,592 |
| Ridge | 0,521 | +0,003 [−0,008; 0,015] | 1,000 | 51,4% | 0,564 |
| ElasticNet | 0,519 | +0,001 [−0,012; 0,014] | 1,000 | 51,4% | 0,565 |
| Lasso | 0,519 | +0,001 [−0,006; 0,008] | 1,000 | 50,9% | 0,562 |
| OLS | 0,518 | – | – | 51,6% | 0,561 |
| Cây quyết định | 0,460 | −0,058 [−0,145; 0,030] | 1,000 | 54,0% | 0,445 |
| Mốc: chỉ nhóm thương hiệu | 0,299 | – | – | 81,4% | 0,299 |
| Mốc: giá trung bình | −0,050 | – | – | 114,6% | −0,050 |

<!-- nguồn: KET_QUA_MO_HINH_R2_TUNING.md mục 2.1, 2.1b, 2.2; bang/bang_so_sanh_kiem_dinh_cap.csv -->

Sáu mô hình phi tuyến có ước lượng điểm cao hơn OLS từ 0,032 đến 0,075. Sau hiệu chỉnh Holm, không hiệu nào đạt mức 5%; giá trị nhỏ nhất là 0,078 ở Extra Trees. Dữ liệu cũng không cho phép nói các mô hình tương đương, vì khoảng tin cậy còn chứa những mức hơn đáng kể. Extra Trees đứng đầu ở cả hai bộ biến. <!-- nguồn: như Bảng 5 -->

![Hình 3](hinh/fig_03_unified_r2_comparison_bo_phi_ship_vi.png)

**Hình 3.** R² của các mô hình theo nested cross-validation chia theo shop, bộ 20 biến.

### 5.3. Độ nhạy với siêu tham số

> Phụ trách: Phan Minh Trí · Việc còn lại: quyết định có nới khoảng tìm không; viết phần tham số nào ảnh hưởng nhiều.

Với 20 biến, tinh chỉnh làm R² nested cross-validation của năm mô hình tổ hợp tăng từ 0,017 đến 0,045 so với cấu hình mặc định. Mức tăng ở SVR là 0,005. Lasso và ElasticNet tăng 0,569, nhưng chỉ vì mức phạt mặc định ép mọi hệ số về 0 trên thang log10. Cây quyết định tăng 0,324, vì cây mặc định không giới hạn độ sâu. Sau hiệu chỉnh Holm, chỉ ba mức tăng của Lasso, ElasticNet và cây quyết định có ý nghĩa ở mức 5%. HistGradientBoosting thường chọn giá trị sát biên của khoảng tìm ở ba siêu tham số, nên khoảng tìm của mô hình này có thể còn hẹp. <!-- nguồn: KET_QUA_MO_HINH_R2_TUNING.md mục 2.4; bang/bang_tuning_loi_ich_bo_phi_ship.csv; bang/bang_tuning_sieu_tham_so_bo_phi_ship.csv -->

Sau tinh chỉnh, năm mô hình tổ hợp vẫn có R² trên phần huấn luyện từ 0,774 đến 0,868, cao hơn nhiều so với trên phần chấm. Ngân sách 30 cấu hình còn mỏng, nên tìm kiếm kỹ hơn vẫn có thể có lợi. <!-- nguồn: KET_QUA_MO_HINH_R2_TUNING.md mục 2.1, 3 -->

![Hình 4](hinh/fig_04_hyperparameter_tuning_curves_bo_phi_ship_vi.png)

**Hình 4.** R² khi đổi một siêu tham số và giữ các tham số còn lại, bộ 20 biến. Hình chỉ để mô tả.

### 5.4. Biến quan trọng và rò rỉ

> Phụ trách: Đào Xuân Minh Trí · Việc còn lại: cân nhắc tính lại độ quan trọng với siêu tham số đã tinh chỉnh.

Độ quan trọng của một biến là mức giảm R² khi xáo trộn biến đó trên các shop chưa gặp. Ở OLS, Random Forest và Gradient Boosting, ba biến đứng đầu là như nhau: nhóm thương hiệu, tỉ lệ đánh giá tích cực và phần trăm giảm giá. Xáo trộn nhóm thương hiệu làm R² giảm 0,317, 0,464 và 0,352 theo thứ tự ba mô hình. Từ hạng tư trở đi, thứ tự khác nhau (Hình 6a). Phần này dùng siêu tham số của đồ án trước, chưa dùng kết quả tinh chỉnh ở mục 5.3. <!-- nguồn: MINH_BACH_BIEN_VA_KET_QUA.md mục 7; bang/bang_minh_bach_do_quan_trong_bo_phi_ship.csv -->

Với 21 biến, phí vận chuyển nằm trong bốn biến đứng đầu ở cả ba mô hình. Sự đồng thuận đó không chứng minh biến hợp lệ. Bỏ phí vận chuyển làm R² của OLS theo cross-validation chia theo shop giảm từ 0,573 còn 0,532. Nếu loại shop lớn nhất trước, mức giảm chỉ còn 0,017. Phí vận chuyển vì vậy có thể vẫn mang thông tin ở các shop khác; bộ 20 biến là lựa chọn thận trọng. Không hệ số nào đổi dấu giữa hai bộ. <!-- nguồn: MINH_BACH_BIEN_VA_KET_QUA.md mục 4b, 5, 7 -->

### 5.5. Sai số theo phân khúc (RQ3)

> Phụ trách: Đào Xuân Minh Trí · Việc còn lại: cân nhắc thêm khoảng dự đoán và sai số của Extra Trees theo phân khúc.

Mục này dùng OLS 20 biến, chia theo shop, trung bình của 10 cách xếp shop trên 1498 tin. Sai số trung vị toàn mẫu là 49,7%; con số này khác 51,6% ở Bảng 5 vì cách chia khác. <!-- nguồn: MINH_BACH_BIEN_VA_KET_QUA.md mục 6; KET_QUA_MO_HINH_R2_TUNING.md mục 2.1 -->

Sai số tập trung ở hàng đắt (Hình 6b). Tin trên 455 nghìn đồng có sai số trung vị 74,9% và chiếm 45,7% tổng bình phương sai số. Trong nhóm này, giá thật cao hơn giá dự đoán 79,1%. Ở nhóm rẻ nhất, từ 124 nghìn đồng trở xuống, mô hình đoán cao. Một phần của hai độ lệch này là hệ quả của việc chia nhóm theo giá thật. Khi chia theo giá dự đoán, độ lệch chỉ nằm trong khoảng −9,0% đến +4,9%. R² bên trong nhóm thương hiệu lớn là 0,145, có thể vì dữ liệu không có dòng sản phẩm. <!-- nguồn: MINH_BACH_BIEN_VA_KET_QUA.md mục 1, 6 (Bảng 4), 8 -->

![Hình 6](hinh/fig_06_feature_importance_and_error_audit_bo_phi_ship_vi.png)

**Hình 6.** (a) Mức giảm R² khi xáo trộn từng biến. (b) Sai số trung vị và độ lệch theo phân khúc. Bộ 20 biến.

## 6. Thảo luận

> Phụ trách: Đào Xuân Minh Trí · Việc còn lại: viết lại bằng lời mình; so sánh cụ thể với các bài đã đọc toàn văn.

**Vì sao có khoảng chênh.** Có ít nhất hai cách giải thích. Cách thứ nhất là mô hình nhận ra shop qua các đặc điểm chung của shop, như tỉ lệ đánh giá tích cực hay nơi gửi, dù không có mã shop trong dữ liệu. Cách thứ hai là các shop bán những loại hàng khác nhau, nên shop chưa gặp khó dự đoán hơn ngay cả khi mô hình không dựa vào dấu hiệu của shop. Hai cách này không loại trừ nhau. Phép thử ở Hình 7b giữ nguyên tập tin được chấm mà sai số vẫn giảm, nên cách thứ hai không giải thích được toàn bộ khoảng chênh. Phép thử vẫn không cho biết mô hình dùng thông tin nào: tin cùng shop vừa mang dấu hiệu của shop, vừa có thể là sản phẩm giống tin được chấm. Vì vậy chúng tôi không kết luận rằng mô hình ghi nhớ shop.

**Hàm ý cho người xây mô hình.** Cách chia nên khớp với tình huống sử dụng. Nếu mô hình phục vụ những shop đã có trong dữ liệu, chia ngẫu nhiên có thể phù hợp hơn. Nếu mô hình phải dự đoán cho shop mới, nên chia theo shop. Lập luận này gần với các đề xuất cho dữ liệu bất động sản [@deppner2022] và xe cũ [@thalji2026], nhưng đơn vị phụ thuộc ở đây là người bán.

Trường hợp phí vận chuyển cho thấy một biến trông vô hại vẫn có thể mang thông tin về giá. Vấn đề chỉ lộ ra khi xem quan hệ giữa phí và giá bên trong từng shop. Đây là một trường hợp cụ thể, chưa đủ để khái quát.

**Giải thích và dự đoán.** Extra Trees có ước lượng điểm cao nhất và là lựa chọn hợp lý nếu mục tiêu chỉ là dự đoán. OLS vẫn hữu ích khi cần đọc liên hệ của từng đặc điểm.

**Tín hiệu của shop và của tin.** Tỉ lệ đánh giá tích cực đi cùng giá cao hơn, phù hợp với sự quan tâm của các nghiên cứu trước về uy tín người bán [@tadelis2016; @park2026]. Dữ liệu quan sát không cho biết chiều của liên hệ. Với các tin có tên mượn hãng lớn, chúng tôi không kiểm chứng được đó là hàng tương thích, hàng nhái hay lỗi phân loại.

**Hàm ý cho người mua.** Với sai số trung vị trên 40% ở mọi mô hình, dự đoán không phải là định giá. Một mức giá lệch xa giá dự đoán chỉ là lý do để xem kỹ tin, nhất là với hàng trên 455 nghìn đồng, nơi mô hình yếu nhất. <!-- nguồn: KET_QUA_MO_HINH_R2_TUNING.md mục 2.1; MINH_BACH_BIEN_VA_KET_QUA.md mục 6 -->

## 7. Hạn chế

> Phụ trách: Đào Xuân Minh Trí · Việc còn lại: hỏi thầy về quyền dữ liệu.

- **Quyền sử dụng dữ liệu.** Dữ liệu được thu thập khi chưa có phép của Lazada, và điều khoản hiện hành cấm thu thập tự động lẫn dùng nội dung để huấn luyện mô hình khi chưa có phép. [NỘI BỘ: việc dùng dữ liệu này để công bố đang chờ ý kiến thầy. Không nộp bài trước khi có câu trả lời.]
- **Phạm vi.** Mẫu gồm một sàn, một loại hàng và hai ngày chụp giá. Tin được chọn qua năm từ khóa và thứ hạng tìm kiếm của sàn, nên không đại diện cho thị trường Việt Nam.
- **Thời điểm không đồng nhất.** Trang chi tiết của đợt 2 có thể được đọc sau giá niêm yết tới 9 ngày.
- **Tập trung theo shop.** Một shop chiếm 18,6% mẫu. Tập huấn luyện có 284 shop, nhưng mức tập trung tương đương khoảng 18 shop có kích thước bằng nhau.
- **Phân tích khoảng chênh.** Siêu tham số được cố định và chọn trên chính dữ liệu này, và khoảng tin cậy không gồm bất định do huấn luyện lại. Phép thử với tin cùng shop chỉ có 22 shop lớn, không đại diện cho các shop nhỏ. Các khoảng tin cậy chưa hiệu chỉnh cho nhiều so sánh.
- **Biến do shop tự khai.** Thương hiệu, bảo hành, chống nước và từ khóa trong tên chưa được kiểm chứng. Dữ liệu không có dòng sản phẩm.
- **Chọn biến.** Bộ 20 biến được chốt sau khi thấy kết quả của cả hai bộ. Biến được chọn trên chính tập huấn luyện và nằm ngoài nested cross-validation, nên p-value và R² có thể lạc quan.
- **Tập giữ lại đã được xem** trong đồ án môn học, nên không phải kiểm tra độc lập.
- **Chiều của liên hệ.** Lượt bán có thể chịu ảnh hưởng ngược từ giá. Bỏ lượt bán khỏi bộ 20 biến làm R² của OLS giảm 0,009 và không đổi dấu bốn liên hệ chính.

<!-- nguồn: MUC_THU_THAP_DU_LIEU_HOC_THUAT.md mục 3.4, 3.5; MINH_BACH_BIEN_VA_KET_QUA.md mục 3, 8; KET_QUA_MO_HINH_R2_TUNING.md mục 3; TONG_QUAN_VA_NOI_NOP.md mục 4 -->

## 8. Kết luận

> Phụ trách: Đào Xuân Minh Trí · Việc còn lại: viết lại sau cùng; không thêm số mới.

Về RQ1, bốn đặc điểm đi cùng giá cao hơn ở mọi phép thử trong bài: thương hiệu lớn, tên mượn hãng lớn, bảo hành từ 12 tháng và tỉ lệ đánh giá tích cực của shop.

Về RQ2, chia ngẫu nhiên cho R² cao hơn chia theo shop ở mọi mô hình, kể cả khi bỏ shop lớn nhất. Lợi thế so với OLS giảm khi chia theo shop ở Random Forest, Gradient Boosting và XGBoost; với Extra Trees chưa kết luận được. Có thêm tin cùng shop trong phần huấn luyện làm sai số giảm, nhưng chúng tôi chưa tách được nguồn gốc của lợi ích này.

Về RQ3, các mô hình tổ hợp có ước lượng điểm cao hơn OLS trên shop chưa gặp, nhưng bằng chứng thống kê chưa đủ sau hiệu chỉnh. Sai số còn lớn, nên dự đoán chỉ nên dùng để gợi ý xem kỹ tin. Khi mục tiêu là dự đoán cho người bán mới, chúng tôi khuyến nghị báo cáo kết quả chia theo người bán bên cạnh kết quả chia ngẫu nhiên.

## Khai báo

> Phụ trách: Đào Xuân Minh Trí · Việc còn lại: cả ba tác giả xác nhận từng câu; đối chiếu quy định về AI của nơi nộp.

**Sử dụng AI.** Các tác giả đã dùng Claude (Anthropic) [ghi phiên bản] để hỗ trợ viết và rà soát mã nguồn, gồm cả mã thu thập dữ liệu, điều khiển trình duyệt trong một phần quá trình thu thập, tạo bản nháp hình và bảng, tìm tài liệu và soạn bản nháp của bản thảo. [Chỉ thêm khi đã đúng: các tác giả đã kiểm tra mã, chạy lại phân tích, đọc các tài liệu được trích và chịu trách nhiệm về nội dung.]

**Dữ liệu và mã nguồn.** [Chờ ý kiến thầy.] Dữ liệu thô không được công bố do điều khoản của nền tảng. Mã phân tích, từ điển biến và các bảng tổng hợp có tại [địa chỉ].

**Đóng góp tác giả.** [Bản nháp] Lê Minh Huy: dữ liệu. Phan Minh Trí: mô hình và đánh giá. Đào Xuân Minh Trí: phân tích hedonic, kiểm tra rò rỉ, bản thảo.

**Xung đột lợi ích.** [Các tác giả xác nhận.]

<!-- nguồn: DE_CUONG_PAPER.md mục 5, 8, 9 -->

## Tài liệu tham khảo

Sinh tự động từ `references.bib`. Xóa trường `note` trước khi nộp.
