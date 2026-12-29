# Tổng quan nghiên cứu, định vị đóng góp và nơi nộp

Lập ngày 29/12/2026. Trích dẫn dùng khóa trong `references.bib`. Đây là tài liệu nội bộ, chưa phải văn bản đưa thẳng vào bài.

## 0. Ba điều cần biết trước

1. **Quyền dùng dữ liệu là rủi ro lớn nhất, lớn hơn cả chất lượng mô hình.** Điều khoản sử dụng của Lazada Việt Nam hiệu lực từ 26/11/2026 cấm công cụ tự động thu thập dữ liệu và cấm dùng nội dung để huấn luyện mô hình máy học khi chưa có phép bằng văn bản. Bản trước đó, áp dụng cho hai ngày chụp 13/11 và 19/11, cũng hạn chế sao chép và lưu trữ (mục 4). Cần hỏi thầy trước khi viết tiếp.
2. **Ý tưởng "chia ngẫu nhiên làm điểm quá đẹp khi dữ liệu có cụm" không mới.** Cái nhóm có thể đóng góp là bằng chứng đo được cho trường hợp cụm là *shop* trên sàn thương mại điện tử.
3. **Nơi nộp hợp nhất về nội dung là Tạp chí Khoa học Đại học Mở TP.HCM – Kinh tế và Quản trị kinh doanh**: nhận tiếng Việt, không thu phí. Tạp chí này yêu cầu tác giả tôn trọng điều khoản của nền tảng, nên điểm 1 phải xử lý trước.

## 1. Tổng quan nghiên cứu

### 1.1. Danh mục 22 công trình

Tác giả, năm, nơi đăng và DOI đã đối chiếu với Crossref (riêng `cawley2010` với trang JMLR). **Chưa có bài nào được đọc toàn văn.** Người viết phải đọc bài trước khi trích.

- **TT**: đã đọc tóm tắt.
- **TM**: chỉ xác nhận thông tin thư mục, vì trang nguồn không có tóm tắt hoặc không mở được.

| Khóa | Nội dung liên quan | Dùng để làm gì | Mức đọc |
|---|---|---|:-:|
| **Giá hedonic** | | | |
| `lancaster1966` | Lý thuyết tiêu dùng mới | Nền tảng lý thuyết | TM |
| `rosen1974` | Giá hedonic và thị trường ẩn | Nền tảng lý thuyết | TM |
| `bajari2025` | Đặc trưng học từ văn bản và ảnh sản phẩm may mặc trên Amazon; R² ngoài mẫu 80–90% | Mốc so sánh; gợi ý thêm đặc trưng văn bản | TT |
| `listianingrum2021` | 1120 điện thoại, giá cào từ nhiều trang TMĐT Indonesia; OLS kèm Random Forest và XGBoost | **Gần nhất về thiết kế hedonic** cho đồ điện tử Đông Nam Á | TT |
| **Dự đoán giá trên sàn** | | | |
| `wang2024lazada` | Giá hàng điện tử trên Lazada; hồi quy tuyến tính, Random Forest, XGBoost; Random Forest tốt nhất | **Gần nhất về nguồn dữ liệu.** Phải đọc toàn văn để biết họ chia dữ liệu thế nào | TT |
| `lam2023shopee` | Phân loại sản phẩm bị đặt giá sai từ dữ liệu TMĐT; Random Forest đạt 83,02% trên tập sản phẩm | Nghiên cứu ở Việt Nam, gần với phần "giá tham chiếu" | TT |
| `deppner2022` | Mô hình cây cho giá thuê nhà: CV thường lạc quan do phụ thuộc không gian; đề xuất CV theo không gian | **Tiền lệ trực tiếp** của lập luận chính | TT |
| `thalji2026` | 10.921 tin xe cũ ở Jordan; CV theo nhóm lặp lại; nhóm là các tin gần trùng (hãng, mẫu, năm, nhiên liệu, khoảng số km) | **Tiền lệ gần** cho tin rao bán; nhóm theo sản phẩm, không theo người bán | TT + một phần mục 3.3 |
| **Uy tín người bán** | | | |
| `tadelis2016` | Tổng quan về hệ thống uy tín và phản hồi trên sàn, gồm vấn đề thiên lệch | Giải thích biến % đánh giá tích cực | TT |
| `park2026` | 1039 phiên đấu giá điện tử tân trang trên eBay Anh; SHAP; tín hiệu người bán có tương tác phi tuyến | Mô hình giải thích được cho uy tín và giá | TT |
| **Rò rỉ và cách đánh giá** | | | |
| `kaufman2012` | Định nghĩa, phát hiện, tránh rò rỉ | Khung khái niệm; lý do loại giá gốc | TT |
| `kapoor2023` | Rò rỉ ở 17 lĩnh vực, 294 bài; sau khi sửa lỗi, mô hình phức tạp không hơn đáng kể hồi quy logistic trong dự báo nội chiến | Động cơ nghiên cứu | TT |
| `roberts2017` | CV ngẫu nhiên đánh giá thấp sai số khi dữ liệu có cấu trúc; đề xuất CV theo khối | Cơ sở cho CV theo shop | TT |
| `guignard2024` | Phân tích số phần tử bị rò rỉ khi chia đều dữ liệu có cụm | Cơ sở toán học cho phép thử cơ chế ở mục 3 | TT |
| `varma2006` | Dùng chính CV để chọn tham số và báo sai số thì bị lệch | Lý do dùng nested CV | TT |
| `cawley2010` | Chọn mô hình cũng bị quá khớp; mức lệch có thể lớn | Lý do dùng nested CV | TT |
| `nadeau2003` | Suy luận cho sai số tổng quát hóa | Kiểm định so sánh mô hình | TM |
| `grinsztajn2022` | Mô hình cây vẫn mạnh trên dữ liệu bảng cỡ vừa (khoảng 10 nghìn mẫu) | Lý do chọn mô hình cây, không dùng học sâu | TT |
| **Suy luận thống kê** | | | |
| `mackinnon1985` | Ước lượng phương sai vững với phương sai không đều | Nguồn gốc HC3 | TT (bản 1983) |
| `long2000` | Khuyên dùng HC3 khi N ≤ 250; không nên chọn sai số vững dựa vào kiểm định sàng lọc | Lý do dùng HC3 | TT |
| `cameron2015` | Suy luận vững theo cụm | Lý do dùng sai số cụm theo shop | TM |
| **Đạo đức dữ liệu web** | | | |
| `brown2025` | Khung pháp lý, đạo đức, thể chế và khoa học khi cào web để nghiên cứu (trọng tâm Hoa Kỳ) | Mục khai báo đạo đức | TT |

Hai điểm dễ trích sai:

- `long2000` khuyên HC3 cho mẫu nhỏ. Mẫu train có 1198 tin nên HC3 là lựa chọn an toàn, không phải bắt buộc. Vấn đề đáng lo hơn là tin cùng shop không độc lập, nên sai số cụm theo shop phải là kết quả chính.
- `nadeau2003` thường được dẫn cho kiểm định t hiệu chỉnh khi chia ngẫu nhiên lặp lại. Không mặc nhiên áp dụng cho CV theo shop. Phương án thay thế là bootstrap theo shop trên chênh lệch sai số.

Đã xác minh nhưng để dự bị, chưa đưa vào `.bib`: Melnik và Alm 2002 (10.1111/1467-6451.00180), Pakes 2003 (10.1257/000282803322655455), Hu và cộng sự 2009 về phân bố đánh giá hình chữ J (10.1145/1562764.1562800), van Garderen và Shah 2002 về đọc hệ số biến giả khi vế trái là log (10.1111/1368-423x.00078), Krotov và cộng sự 2020 về cào web (10.17705/1cais.04724).

### 1.2. Tóm lược mạch lập luận

Nghiên cứu hedonic coi giá là hàm của các đặc điểm sản phẩm. Hướng này đã được dùng cho đồ điện tử với dữ liệu cào từ web, và nhiều bài thêm mô hình cây để dự đoán tốt hơn. Song song, các nghiên cứu về rò rỉ cho thấy chia ngẫu nhiên không phù hợp khi quan sát nằm trong cụm. Bất động sản đã có câu trả lời cho cụm *không gian*, xe cũ đã có cho cụm *tin gần trùng*. Trong các nguồn nhóm tìm được, chưa có bài nào đo mức lạc quan do cụm *shop* khi dự đoán giá trên sàn thương mại điện tử.

Câu cuối chỉ dựa trên một lượt tìm kiếm trên web và Crossref, không phải tổng quan hệ thống. Khi viết, dùng "trong phạm vi tìm kiếm của chúng tôi", **không dùng "lần đầu tiên"**.

## 2. Định vị đóng góp

> **Câu định vị:** Với tin tai nghe Bluetooth trên một sàn thương mại điện tử Việt Nam, chia dữ liệu ngẫu nhiên làm lợi thế của mô hình cây so với hồi quy hedonic trông lớn hơn khi dự đoán cho shop chưa gặp; vì vậy nên đánh giá theo shop khi xây giá tham chiếu cho người mua. *(Sửa ngày 29/12 theo kết quả tuning: lợi thế giảm nhưng không mất hẳn, số ở mục 6 của `DE_CUONG_PAPER.md`.)*

Số liệu hiện có đỡ cho câu này (`Model/so_sanh_3_mo_hinh.csv`, `models/bang_thi_nghiem.csv`, 21 biến, train n = 1198, siêu tham số của đồ án):

| Mô hình | R² CV ngẫu nhiên | R² CV theo shop | Chênh | Hơn OLS khi chia ngẫu nhiên | Hơn OLS khi chia theo shop |
|---|---:|---:|---:|---:|---:|
| OLS M2c | 0,624 | 0,573 | 0,051 | – | – |
| Cây quyết định | 0,603 | 0,430 | 0,173 | −0,021 | −0,142 |
| Random Forest | 0,706 | 0,569 | 0,136 | +0,082 | −0,003 |
| Gradient Boosting | 0,714 | 0,597 | 0,117 | +0,090 | +0,025 |

Các số này sẽ được thay bằng kết quả tuning mới. **Nếu kết quả mới đổi thứ hạng, phải viết lại câu định vị.**

### Phần nào mới, phần nào không

| Nội dung | Mới không? | Ghi chú |
|---|---|---|
| Hồi quy hedonic cho đồ điện tử bằng dữ liệu cào web | Không | `listianingrum2021` |
| So OLS với Random Forest, XGBoost trên dữ liệu Lazada | Không | `wang2024lazada` |
| CV theo nhóm để tránh lạc quan | Không | `roberts2017`, `deppner2022`, `thalji2026` |
| Uy tín người bán đi cùng giá | Không | `tadelis2016`, `park2026` |
| Đo mức lạc quan theo cụm **shop**, so giữa các họ mô hình | Có, mức vừa | Đóng góp chính |
| Kiểm toán rò rỉ của một biến trông vô hại (phí vận chuyển gần như suy ra từ giá ở shop lớn nhất) | Có, mức nhỏ | Là một ca cụ thể, chưa chắc khái quát được |
| Bằng chứng cho tai nghe trên sàn Việt Nam | Có, về bối cảnh | Bối cảnh mới một mình không đủ thành đóng góp |
| Giá tham chiếu cho người mua | Ứng dụng | Sai số trung vị 61,3% với shop mới, chưa đủ để gọi là công cụ định giá |

### Độ mạnh thật

- **Dữ liệu nhỏ và hẹp:** 1498 tin, một sàn, một loại hàng, hai ngày cách nhau 6 ngày. Không nói được gì về biến động theo thời gian, sàn khác hay thị trường Việt Nam nói chung.
- **Cỡ mẫu hiệu dụng còn nhỏ hơn.** Một shop chiếm 18,6% mẫu. Train có 284 shop nhưng mức tập trung chỉ tương đương khoảng 18 shop bằng nhau (`MINH_BACH_BIEN_VA_KET_QUA.md`).
- **"Mô hình cây ghi nhớ shop" vẫn là giả thuyết.** Mô hình không có mã shop, chỉ có thể nhận ra shop qua các đặc điểm như % đánh giá tích cực hay nơi gửi. Khoảng chênh còn có thể do shop mới bán hàng khác loại. Cần phép thử ở mục 3 trước khi viết như kết luận.
- **OLS "thắng" trên test shop mới (0,478 so với 0,425 của Gradient Boosting) chỉ là một lần chia.** Trên CV theo shop, Gradient Boosting lại nhỉnh hơn. Không viết "OLS tốt hơn".
- **Phí vận chuyển rò rỉ giá.** Bỏ biến này, CV theo shop của OLS giảm từ 0,573 còn 0,532. Bài lấy bản 20 biến (bỏ phí) làm chính và báo cáo bản 21 biến để đối chiếu.

Đánh giá chung: đủ cho hội nghị trong nước, hội nghị sinh viên hoặc tạp chí trong nước nếu viết chặt. Chưa đủ cho tạp chí quốc tế có uy tín.

## 3. Hướng tăng độ mạnh

Công sức là ước lượng cho sinh viên làm bán thời gian, tính bằng ngày-người.

| Ưu tiên | Hướng | Làm gì | Công sức | Được gì |
|:-:|---|---|---|---|
| **1** | **Phép thử cơ chế và độ bất định, dùng dữ liệu đang có** | (a) Lặp CV ngẫu nhiên và CV theo shop nhiều lần, báo khoảng tin cậy của *khoảng chênh* bằng bootstrap theo shop. (b) Với mỗi tin, xem sai số giảm thế nào khi số tin cùng shop trong train tăng từ 0 lên 1, 2, 5, 10. (c) Lặp lại khi bỏ shop lớn nhất và khi bỏ phí vận chuyển. | 3–5 | Biến "hai con số khác nhau" thành bằng chứng về cơ chế. Không cần cào thêm. |
| **2** | **Lặp lại trên bộ dữ liệu công khai có mã người bán** | Ứng viên là bộ Olist (Brazil), có giá, danh mục và mã người bán. Chạy cùng quy trình, chỉ so khoảng chênh. | 4–7 | Trả lời phản biện "chỉ một sàn, một loại hàng". Cần tự xác nhận giấy phép trên trang Kaggle; nguồn thứ cấp ghi CC BY-NC-SA 4.0. |
| **3** | **Đặc trưng văn bản từ tên sản phẩm** | TF-IDF hoặc trích dòng sản phẩm từ tên, học trong từng fold | 3–6 | Bù chỗ mô hình yếu nhất là không phân biệt dòng cao cấp. Có thể làm khoảng chênh *tăng* vì tên mang dấu hiệu shop, đó cũng là kết quả đáng báo cáo. |
| Tạm dừng | Thu thập đợt 3, hoặc thêm danh mục từ Lazada | Kiểm tra theo thời gian, theo loại hàng | 4–8, chưa tính chờ phép | Có giá trị khoa học cao nhưng **không nên làm khi chưa có phép bằng văn bản**, vì điều khoản hiện hành cấm rõ. |

## 4. Pháp lý và đạo đức

Phần này tóm tắt nguồn công khai, không phải tư vấn pháp lý. Cần thầy hoặc phòng phụ trách khoa học của trường xác nhận.

### 4.1. Nguồn nói gì

| Nguồn (mở ngày 29/12/2026) | Nội dung liên quan |
|---|---|
| [robots.txt](https://www.lazada.vn/robots.txt) | Chặn trang đăng nhập và vài đường dẫn lỗi. **Không chặn** trang tìm kiếm hay trang sản phẩm. |
| [Điều khoản hiệu lực 29/07/2026](https://cdn.contract.alibaba.com/terms/common_platform_service/20261103162903344/20261103162903344_1_0_40002945.html?lng=en), bản trước, áp dụng cho 13/11 và 19/11 | Khoản 4.2: không sao chép, phân phối, công bố lại hay lưu nội dung vào hệ thống khi chưa có phép; cho tải và dùng cho mục đích cá nhân, phi thương mại. Nhóm không thấy điều khoản nêu đích danh việc cào dữ liệu khi tìm theo từ khóa. |
| [Điều khoản hiệu lực 26/11/2026](https://cdn.contract.alibaba.com/terms/common_platform_service/20261103162903344/20261103162903344.html?lng=en), hiện hành | Khoản 1.6: cấm bot, script và công cụ AI, gồm cả tiện ích trình duyệt có AI, truy cập hoặc thu thập dữ liệu khi chưa có phép; nêu rõ việc huấn luyện mô hình máy học và lập cơ sở dữ liệu so sánh giá. Cấm lách CAPTCHA và cơ chế phát hiện bot. Khoản 4.2 thêm việc dùng nội dung làm đầu vào cho mô hình máy học. Ngoại lệ cho quyền nêu trong robots.txt chỉ có khi Lazada cho phép rõ ràng. |
| Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, hiệu lực 01/01/2026 ([Điều 2](https://hethongphapluat.com/luat-bao-ve-du-lieu-ca-nhan-2025/dieu-2), [Điều 14](https://hethongphapluat.com/luat-bao-ve-du-lieu-ca-nhan-2025/dieu-14), [Điều 19](https://hethongphapluat.com/luat-bao-ve-du-lieu-ca-nhan-2025/dieu-19)) | Thông tin giúp xác định một người cụ thể là dữ liệu cá nhân; sau khi khử nhận dạng thì không còn. Điều 19 về xử lý không cần đồng ý không nêu riêng nghiên cứu khoa học hay dữ liệu đã công khai. Đọc trên trang tra cứu, chưa đối chiếu Công báo và Nghị định 356/2025/NĐ-CP. |

### 4.2. Áp vào việc nhóm đã làm

| Việc | Ngày | Mức lo ngại |
|---|---|---|
| Cào đợt 1 và đợt 2 | 13/11, 19/11 | **Trung bình.** Trước khi có điều cấm đích danh, nhưng khoản 4.2 cũ hạn chế lưu trữ và công bố lại. |
| Đổi sang Chrome thật sau khi trình duyệt tự động bị CAPTCHA | 13/11, 19/11 | **Cao về mặt đạo đức.** Nhóm không giải CAPTCHA tự động, nhưng phản biện có thể coi đây là đi vòng qua cơ chế chặn. |
| Cào lại 149 trang chi tiết; lấy lại danh sách JSON | 28–29/11 | **Cao.** Sau ngày điều khoản mới có hiệu lực, và có dùng công cụ AI điều khiển trình duyệt. |
| Lấy 10 tin cho phần demo | 19–20/12 | **Cao.** Không đưa vào bài. |
| Công khai dữ liệu thô trên Google Drive và GitHub | Đang mở | **Cao, xử lý được ngay.** Cả hai liên kết mở được khi không đăng nhập (29/12). Dữ liệu thô có tên và mã shop. |

### 4.3. Khuyến nghị

1. **Hỏi thầy ngay về việc dùng dữ liệu này để công bố.** Các lựa chọn: xin phép Lazada bằng văn bản, xin ý kiến của trường, hoặc chuyển trọng tâm thực nghiệm sang dữ liệu công khai và giữ dữ liệu Lazada cho phần đồ án.
2. **Không cào thêm** cho tới khi có câu trả lời.
3. **Không công bố dữ liệu thô có tên shop.** Nên giới hạn quyền xem thư mục Drive và gỡ dữ liệu thô khỏi repo công khai. Việc này do trưởng nhóm và chủ repo quyết, sau khi hỏi thầy vì liên kết đã ghi trong báo cáo nộp. Xóa file ở commit mới không xóa được bản trong lịch sử git.
4. **Trong bài:** thay tên shop bằng mã, bỏ URL và mã tin, không nêu tên shop lớn nhất. Một số shop có thể là cá nhân kinh doanh nên tên shop có thể là dữ liệu cá nhân. Lưu ý rằng tên sản phẩm và giá vẫn có thể giúp dò lại shop.
5. **Chia sẻ thay thế:** mã phân tích, từ điển biến, bảng tổng hợp; dữ liệu đã mã hóa chỉ chia sẻ nếu được phép.
6. **Viết trung thực:** nêu ngày thu thập, nhịp truy cập, việc gặp CAPTCHA và đổi cách truy cập, việc không có phép trước. Không viết "tuân thủ điều khoản" hay "dữ liệu công khai nên được phép dùng".

## 5. Nơi nộp

"Chưa công bố" nghĩa là không tìm thấy thông báo năm 2027 vào ngày 29/12/2026.

| Nơi | Phạm vi, ngôn ngữ | Mẫu, độ dài | Phí | Hạn 2027 | Độ khó | Rủi ro, ghi chú |
|---|---|---|---|---|---|---|
| **[Tạp chí Khoa học ĐH Mở TP.HCM – Kinh tế và QTKD](https://journalofscience.ou.edu.vn/index.php/econ-vi/index)** | Kinh tế, kinh doanh số, liên ngành; nhận tiếng Việt, tóm tắt phải có tiếng Anh | APA 7; 6.000–9.000 từ; từ 20 tài liệu; cần mã JEL | Miễn phí toàn bộ | Không thấy hạn cố định | Trung bình–khó | Rủi ro thấp. Phản biện kín hai chiều. Cho dùng AI hỗ trợ nếu khai báo. Yêu cầu tôn trọng điều khoản nền tảng. |
| **[CTST 2027](https://easychair.org/cfp/CTST2027)** (ĐH Giao thông vận tải TP.HCM, 15/05/2027) | Có nhánh CNTT–AI, nhánh kinh tế và **nhánh sinh viên**; tiếng Việt hoặc Anh | LaTeX; 6–10 trang; tối đa 20 tài liệu | Chưa thấy nêu | **31/03/2027** | Dễ–trung bình | Rủi ro thấp. Chủ đề chính là giao thông nên bài hơi lạc. Kỷ yếu có ISBN hoặc chọn tạp chí JTST. |
| **[VNICT 2027](https://vnict.vn)** | CNTT, khai phá dữ liệu, CNTT trong kinh tế – xã hội; ngôn ngữ bài chưa thấy nêu | Chưa thấy nêu | 2026: 1.000.000đ | Chưa công bố. 2026: 30/06, gia hạn 15/08 | Trung bình | Rủi ro thấp. Kỷ yếu có ISBN. |
| **[FAIR 2027](https://fair.conf.vn)** | CNTT cơ bản và ứng dụng, khoa học dữ liệu | Chưa thấy nêu | Chưa thấy nêu | Chưa công bố. 2026: 15/08 theo EasyChair, 31/08 theo trang chính thức | Trung bình | Rủi ro thấp. Hai trang còn ghi khác nhau về nhà xuất bản kỷ yếu 2026, cần hỏi lại. |
| **[CITA 2027](https://easychair.org/cfp/CITA2026)** (trang của năm 2026) | AI và khoa học dữ liệu, kinh tế số; tiếng Anh | Springer LNCS; tối đa 12 trang | Chưa thấy nêu | Chưa công bố. 2026: 31/01/2026 | Khó | Rủi ro thấp. Kỷ yếu 2026 ở Springer CCIS. Nếu theo lịch cũ thì quá gấp. |
| **[MAPR 2027](https://mapr.uit.edu.vn)** (tên miền UIT) | Học máy, AI giải thích được, ứng dụng AI; tiếng Anh | IEEE; tối đa 6 trang; ẩn danh hai chiều | 2026, sinh viên là tác giả: 5,5–7,5 triệu đồng | Chưa công bố. 2026: 30/04, sau ghi 15/05 | Khó | Rủi ro thấp. Trọng tâm là đa phương tiện và nhận dạng mẫu nên bài khá lệch. |
| **[ISDS 2027](https://easychair.org/cfp/isds2026)** (trang của năm 2026) | Hệ thông minh, khoa học dữ liệu | Springer LNCS; bài dài 12–15 trang, bài ngắn 6–8 | 2026: 100–250 USD tùy nơi đăng, cho tác giả Việt Nam | Chưa công bố. 2026: 14/08 | Khó | Rủi ro thấp. Năm 2026 tổ chức ở Đài Loan. |
| **[VNUHCM Journal of Economics, Business and Law](https://ebl.vnuhcmjournal.com.vn/)** | Kinh tế, kinh doanh, luật; ngôn ngữ bài cần hỏi | Chưa thấy nêu trên trang đã mở | Trường ĐH Kinh tế – Luật chi trả phí xuất bản cho số thường kỳ | Không thấy hạn cố định | Khó | Rủi ro thấp. Thuộc ĐHQG-HCM. |
| **NCKH sinh viên UIT, rồi Giải Euréka** | Euréka có lĩnh vực CNTT và kinh tế | Theo mẫu của trường và của giải | Chưa thấy nêu | Chưa công bố. Quy trình UIT bản 2020 mở đăng ký tháng 2 và tháng 7; Euréka 2026 trao giải 13/12 | Dễ–trung bình | Không phải công bố khoa học nhưng hợp sinh viên. Kiểm tra việc nộp giải có ảnh hưởng tới việc đăng bài không. |

- **ICCIES 2027** (ĐH Tôn Đức Thắng, Springer CCIS) đã hết hạn: trang ghi 01/11 và 15/11/2026. Hội nghị này cấm bài có văn bản do AI tạo, nên năm sau nếu nộp phải tự viết hoàn toàn.
- **SoICT, RIVF, KSE, FDSE 2027**: chưa thấy thông báo.

### Tránh nơi xuất bản săn mồi

Dấu hiệu nên dừng: thư mời tới tấp, hứa nhận trong vài ngày, phí chỉ lộ ra sau khi nhận bài, chỉ số lạ thay cho Scopus/WoS, hội nghị chỉ thấy trên trang tổng hợp kiểu "conference alert". Trước khi nộp, kiểm ISSN, danh mục Scopus hiện hành, DOAJ và danh mục của Hội đồng Giáo sư nhà nước.

### Khuyến nghị thứ tự – cần thầy quyết

1. **Tạp chí Khoa học ĐH Mở TP.HCM – Kinh tế và QTKD**, nếu thầy đồng ý cách xử lý dữ liệu. Hợp chủ đề, miễn phí, đủ chỗ giải thích biến.
2. **CTST 2027, nhánh sinh viên, hạn 31/03/2027**, nếu nhóm cần một mốc chắc chắn và phản hồi sớm.
3. **VNICT 2027 hoặc FAIR 2027**, nếu thầy muốn nhấn vào phương pháp đánh giá mô hình. Theo lịch 2026, hạn rơi vào khoảng tháng 6–8.

Chỉ nộp một nơi tại một thời điểm. **Thầy cần quyết:** có dùng dữ liệu Lazada để công bố không, nơi nộp, ngôn ngữ, tác giả liên hệ và thứ tự tác giả.

## 6. Điều chưa xác minh được

- Cách chia dữ liệu trong `wang2024lazada`. Nếu họ đã chia theo shop thì khoảng trống ở mục 1.2 không còn.
- Toàn văn của cả 22 bài.
- Phí và quy định nhánh sinh viên của CTST 2027 (trang chính thức chặn truy cập tự động); mẫu và ngôn ngữ của VNICT, FAIR.
- Danh mục tính điểm 2026 của Hội đồng Giáo sư nhà nước có những tạp chí nào ở trên.
- Lịch NCKH sinh viên UIT năm 2027; thể lệ Euréka 2027.
- Giấy phép bộ Olist trên trang gốc.
- Hiệu lực pháp lý thực tế của điều khoản Lazada với người xem không đăng nhập.
