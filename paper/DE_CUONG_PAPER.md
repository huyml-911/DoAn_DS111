# Đề cương paper

Lập ngày 29/12/2026. Trích dẫn theo khóa trong `references.bib`. Bối cảnh và lý do ở `TONG_QUAN_VA_NOI_NOP.md`.

**Bộ biến:** kết quả chính dùng 20 biến (bỏ phí vận chuyển), 21 biến để đối chiếu; chốt ngày 29/12/2026. fig_03 đến fig_06 lấy bản có hậu tố `_bo_phi_ship`. Trong bài phải nói rõ quyết định này đưa ra sau khi thấy kết quả.

**Điều kiện trước khi viết bản thảo:** thầy đồng ý cách xử lý quyền dùng dữ liệu Lazada (mục 4 của `TONG_QUAN_VA_NOI_NOP.md`).

**Khung bản thảo đã viết ở `BAN_THAO_PAPER.md`.** Ba phân tích ở mục 6 đã chạy xong ngày 29/12/2026.

## 1. Tên bài đề xuất

1. **Đánh giá theo người bán trong dự đoán giá trên sàn thương mại điện tử: bằng chứng từ tai nghe Bluetooth trên Lazada Việt Nam**
   *Seller-Grouped Evaluation of Price Prediction on E-commerce Platforms: Evidence from Bluetooth Headphones on Lazada Vietnam*
2. **Mô hình giá hedonic và học máy cho tai nghe Bluetooth trực tuyến: giải thích giá và khả năng tổng quát hóa sang người bán mới**
   *Hedonic and Machine Learning Price Models for Online Bluetooth Headphones: Explanation and Generalization to New Sellers*
3. **Yếu tố nào đi cùng giá tai nghe Bluetooth trên sàn thương mại điện tử Việt Nam? Một phân tích hedonic**
   *What Is Associated with Bluetooth Headphone Prices on a Vietnamese E-commerce Platform? A Hedonic Analysis*

Khuyến nghị tên 1 cho hội nghị CNTT, tên 2 cho tạp chí kinh tế. Tên 3 là phương án lùi nếu kết quả tuning không giữ được khoảng chênh.

## 2. Câu hỏi nghiên cứu

- **RQ1.** Đặc điểm nào của sản phẩm, shop và tin đăng đi cùng giá niêm yết, và liên hệ nào còn đứng vững khi tính phụ thuộc trong cùng shop?
- **RQ2.** R² theo CV ngẫu nhiên cao hơn R² theo CV theo shop bao nhiêu, và khoảng chênh khác nhau thế nào giữa mô hình tuyến tính và mô hình cây?
- **RQ3.** Khi dự đoán cho shop chưa gặp, mô hình phức tạp có còn hơn hồi quy hedonic không, và sai số có đủ nhỏ để dùng làm giá tham chiếu không?

## 3. Đóng góp

| # | Đóng góp | Trạng thái |
|---|---|---|
| C1 | Đo khoảng chênh giữa CV ngẫu nhiên và CV theo shop cho 11 mô hình trên cùng tập biến | Có số và khoảng tin cậy (`PHAN_TICH_BO_SUNG.md`) |
| C2 | Hệ số hedonic kèm sai số cụm theo shop và phép thử độ vững. Bốn liên hệ giữ dấu ở mọi phép thử: thương hiệu lớn, tên mượn hãng lớn, bảo hành từ 12 tháng, % đánh giá tích cực | Có số (`MINH_BACH_BIEN_VA_KET_QUA.md`) |
| C3 | Kiểm toán rò rỉ từng biến, phát hiện phí vận chuyển gần như suy ra từ giá ở shop lớn nhất | Có số |

**Không được viết:**

- "Lần đầu tiên", hay "mô hình tốt nhất".
- "Yếu tố *quyết định* giá" hoặc từ ngữ nhân quả. Dùng "đi cùng", "liên hệ".
- "Mô hình cây ghi nhớ shop" như một kết luận. Phép thử cơ chế không tách được dấu hiệu của shop với sản phẩm giống nhau.
- Kết luận cho "thị trường Việt Nam". Mẫu là kết quả tìm kiếm của 5 từ khóa trên một sàn trong hai ngày.
- "Định giá đúng" hoặc "phát hiện bán sai giá". Chỉ là giá tham chiếu để xem kỹ hơn.

## 4. Khung bài IMRaD

Tên đầy đủ: **Huy** = Lê Minh Huy, **Trí Phan** = Phan Minh Trí, **Trí Đào** = Đào Xuân Minh Trí.

| Mục | Ý chính | Hình, bảng | Trích dẫn | Người viết |
|---|---|---|---|---|
| **Tóm tắt** (viết cuối) | Vấn đề, dữ liệu, cách đánh giá, khoảng chênh, hàm ý, giới hạn | – | – | Trí Đào |
| **1. Giới thiệu** | Người mua khó biết giá có hợp lý; nghiên cứu dự đoán giá hay chia ngẫu nhiên; tin cùng shop giống nhau nên cách chia này có thể lạc quan; ba câu hỏi; ba đóng góp | – | `kapoor2023`, `roberts2017`, `wang2024lazada` | Trí Đào |
| **2. Nghiên cứu liên quan** | | | | Trí Đào |
| 2.1 Giá hedonic | Từ lý thuyết tới đồ điện tử và dữ liệu web | – | `lancaster1966`, `rosen1974`, `bajari2025`, `listianingrum2021` | Trí Đào |
| 2.2 Dự đoán giá trên sàn, uy tín người bán | Các bài gần nhất và cách họ đánh giá | Bảng so sánh: dữ liệu, mô hình, cách chia | `wang2024lazada`, `lam2023shopee`, `park2026`, `tadelis2016` | Trí Đào |
| 2.3 Rò rỉ và dữ liệu có cụm | Không gian, tin gần trùng, còn thiếu người bán | – | `kaufman2012`, `deppner2022`, `thalji2026`, `guignard2024` | Trí Phan |
| **3. Dữ liệu** | | | | |
| 3.1 Thu thập | Hai đợt, 5 từ khóa, 1550 tin; nhịp truy cập; CAPTCHA và đổi cách truy cập; lần lấy lại 28–29/11 | **fig_01** | `brown2025` | Huy |
| 3.2 Làm sạch | 1550 → 1498 tin, 333 shop; tiêu chí loại; 1 shop chiếm 18,6% | fig_01, bảng mô tả | – | Huy |
| 3.3 Biến | 28 biến ứng viên, 21 biến qua bước lọc, bỏ phí vận chuyển còn 20 biến chính; loại giá gốc; cờ khuyết | Bảng giải thích biến (rút gọn) | `kaufman2012` | Trí Đào |
| 3.4 Đạo đức | Điều khoản sàn, mã hóa shop, chia sẻ dữ liệu | – | `brown2025` | Huy viết, Trí Đào duyệt |
| **4. Phương pháp** | | **fig_02** | | |
| 4.1 Mô hình hedonic | log10 giá, cách đọc hệ số, HC3 và sai số cụm theo shop | – | `rosen1974`, `mackinnon1985`, `long2000`, `cameron2015` | Trí Đào |
| 4.2 Mô hình học máy | Các họ mô hình, không gian siêu tham số | Bảng siêu tham số (`bang_tuning_sieu_tham_so.csv`) | `grinsztajn2022` | Trí Phan |
| 4.3 Cách đánh giá | Hai cách chia; nested CV; tập test shop mới; so sánh có tính bất định | fig_02 | `roberts2017`, `varma2006`, `cawley2010`, `nadeau2003` | Trí Phan |
| **5. Kết quả** | | | | |
| 5.1 Yếu tố đi cùng giá (RQ1) | Bốn liên hệ đứng vững; bốn hệ số mất ý nghĩa khi dùng sai số cụm; thương hiệu nhỏ không chắc; độ lớn của thương hiệu lớn khác nhau giữa hai đợt | **fig_05**, bảng độ vững | `cameron2015` | Trí Đào |
| 5.2 Khoảng chênh (RQ2) | R² hai cách chia cho mọi mô hình; lợi thế của mô hình cây giảm khi chia theo shop nhưng không mất | **fig_03**, **fig_07**, bảng so sánh | – | Trí Phan |
| 5.3 Độ nhạy siêu tham số | Tham số nào ảnh hưởng nhiều; tuning lợi +0,017 đến +0,045 ở mô hình tổ hợp (20 biến) | **fig_04** | `cawley2010` | Trí Phan |
| 5.4 Biến quan trọng và rò rỉ | Ba biến đứng đầu giống nhau ở ba mô hình; đối chiếu 20 và 21 biến | **fig_06a** | `kaufman2012` | Trí Đào |
| 5.5 Sai số cho người mua (RQ3) | Sai số theo phân khúc; yếu ở hàng trên 455 nghìn đồng | **fig_06b** | – | Trí Đào |
| **6. Thảo luận** | Vì sao khoảng chênh xuất hiện, gồm các giải thích khác; hàm ý cho người làm mô hình và người mua; so với bài trước | – | `deppner2022`, `thalji2026`, `tadelis2016`, `park2026` | Trí Đào |
| **7. Hạn chế** | Một sàn, một loại hàng, hai ngày; một shop lớn; biến tự khai; thiếu dòng sản phẩm; quyền dữ liệu | – | – | Trí Đào |
| **8. Kết luận** | Trả lời ba câu hỏi, không thêm số mới | – | – | Trí Đào |
| **Khai báo** | AI, dữ liệu, mã nguồn, đóng góp tác giả, xung đột lợi ích | – | – | Trí Đào |

Nếu nơi nộp giới hạn 6–10 trang: giữ fig_01, fig_03, fig_05; gộp fig_02 vào phần chữ; chuyển fig_04 và fig_06 sang phụ lục. CTST chỉ cho 20 tài liệu, cần bỏ ít nhất 2.

## 5. Việc theo người

| Người | Trước khi viết | Bản thảo |
|---|---|---|
| **Lê Minh Huy** | Xác nhận trình tự thu thập, gồm các lần gặp CAPTCHA ở đợt 2 và việc có đọc điều khoản trước khi cào không | 3.1, 3.2, 3.4; fig_01, fig_02 |
| **Phan Minh Trí** (Trí Phan) | Hiểu phép thử cơ chế ở mục 6; đọc `deppner2022`, `guignard2024`, `varma2006` | 2.3, 4.2, 4.3, 5.2, 5.3; fig_03, fig_04 |
| **Đào Xuân Minh Trí** (trưởng nhóm) | Hỏi thầy về quyền dữ liệu; đọc toàn văn `wang2024lazada`, `listianingrum2021` | 1, 2.1, 2.2, 3.3, 4.1, 5.1, 5.4, 5.5, 6–8; fig_05, fig_06; ghép bài |

Trưởng nhóm đang giữ nhiều mục nhất. Nếu cần cân lại, chuyển 2.2 cho Huy.

## 6. Phân tích cần thêm trước khi nộp

Kết quả đầy đủ và hạn chế: `PHAN_TICH_BO_SUNG.md`. Lệnh: `tools/phan_tich_bo_sung_paper.py`.

1. **Khoảng tin cậy của khoảng chênh: xong.** Khoảng chênh trên 0 ở cả bảy mô hình. Lợi thế so với OLS giảm rõ ở Random Forest, Gradient Boosting, XGBoost; chưa kết luận cho Extra Trees.
2. **Phép thử cơ chế: xong.** Sai số giảm khi train có thêm tin cùng shop; chỉ có 22 shop đủ tin.
3. **Bỏ shop lớn nhất cho nhiều mô hình: xong.** Khoảng chênh vẫn trên 0. Dùng siêu tham số cố định, chưa chạy lại nested tuning.

Số đã có, R² hơn OLS trên tập train cũ (n = 1198), cột `r2_cv_ngau_nhien` và `r2_cv_shop_tap`:

| Mô hình | 20 biến: ngẫu nhiên → theo shop | 21 biến: ngẫu nhiên → theo shop |
|---|---|---|
| Random Forest | +0,070 → +0,036 | +0,094 → +0,003 |
| Gradient Boosting | +0,099 → +0,052 | +0,076 → +0,033 |
| XGBoost | +0,095 → +0,042 | +0,078 → +0,023 |
| Extra Trees | +0,067 → +0,058 | +0,055 → +0,026 |

Lợi thế giảm ở cả bốn mô hình nhưng mức giảm rất khác nhau. Không viết "phần lớn lợi thế mất đi".
**Còn nên có:** lặp lại trên một bộ dữ liệu công khai có mã người bán. Việc này để sau ngày 12/01.

Viết được: "chia ngẫu nhiên quá lạc quan khi dự đoán cho shop chưa gặp". Không viết: "mô hình cây hơn OLS có ý nghĩa thống kê với shop mới".

## 7. Phản biện dễ gặp

| Câu hỏi | Cách đáp | Còn thiếu |
|---|---|---|
| "CV theo nhóm đã có từ lâu, mới ở đâu?" | Đồng ý phương pháp không mới. Đóng góp là đo độ lớn cho cụm người bán và so giữa các họ mô hình | Đọc toàn văn các bài gần nhất |
| "Chỉ một sàn, một loại hàng, hai ngày" | Nhận là hạn chế, thu hẹp kết luận | Bộ dữ liệu thứ hai |
| "Kết quả do một shop chiếm 18,6% mẫu" | Với 20 biến, bỏ shop này thì CV theo shop của OLS tăng từ 0,532 lên 0,556 và bốn liên hệ chính giữ dấu; với 21 biến gần như không đổi (0,573) | Không (đã chạy cho bảy mô hình) |
| "Phí vận chuyển là rò rỉ" | Đã tự phát hiện và bỏ khỏi bộ chính; OLS giảm từ 0,573 còn 0,532 và bốn kết luận giữ nguyên | Không (đã chạy bản bỏ phí cho mọi mô hình) |
| "Khoảng chênh là do shop mới bán hàng khác, không phải do ghi nhớ" | Trên cùng tập tin được chấm, sai số vẫn giảm khi train có tin cùng shop, nên cách giải thích này không đủ. Không khẳng định "ghi nhớ" | Tách dấu hiệu shop với sản phẩm giống nhau |
| "Chênh lệch giữa các mô hình có ý nghĩa không?" | Báo khoảng tin cậy; không tuyên bố thắng thua; p Holm nhỏ nhất là 0,078 | Không |
| "Các tin cùng shop không độc lập, p-value sai" | Báo sai số cụm và wild cluster bootstrap bên cạnh HC3 | Không |
| "Bỏ phí vận chuyển sau khi thấy kết quả là chọn số?" | Nói rõ thời điểm quyết định, báo cả hai bộ; bộ 20 biến cho R² thấp hơn ở mọi mô hình trừ cây quyết định | Không |
| "Chọn biến và ước lượng trên cùng dữ liệu" | Thừa nhận p-value lạc quan; dẫn kết quả trên 300 tin test | Không |
| "Đã xem tập test từ đồ án" | Nói rõ test đã dùng trong đồ án; lấy nested CV theo shop làm kết quả chính | Không (đã có) |
| "Lượt bán, % giảm chịu ảnh hưởng ngược từ giá" | Chỉ nói liên hệ; bỏ lượt bán làm CV của OLS giảm 0,009; đã tách phần cơ học của % giảm | Không |
| "Sai số trung vị 58,5% với shop mới thì giá tham chiếu dùng để làm gì?" | Chỉ dùng để gợi ý xem kỹ tin, không phải định giá. Nêu rõ trong bài | Cân nhắc báo khoảng dự đoán |
| "Có được phép thu thập dữ liệu không?" | Mô tả đúng sự việc và điều khoản tại từng ngày; không công bố dữ liệu thô | **Quyết định của thầy** |

## 8. Khai báo dùng AI

Bản nháp để nhóm sửa cho đúng thực tế:

> Các tác giả đã dùng Claude (Anthropic) để hỗ trợ viết và rà soát mã nguồn, gồm cả mã thu thập dữ liệu, điều khiển trình duyệt trong một phần quá trình thu thập, tạo bản nháp hình và bảng, tìm tài liệu và soạn bản nháp một số đoạn. Các tác giả đã kiểm tra mã, chạy lại phân tích, đọc các tài liệu được trích và chịu hoàn toàn trách nhiệm về nội dung.

- Chỉ giữ câu "đã đọc các tài liệu được trích" khi điều đó đúng.
- Ghi phiên bản công cụ, và phần nào của bản thảo có dùng AI.
- AI không đứng tên tác giả.
- Tạp chí ĐH Mở TP.HCM cho dùng AI hỗ trợ nếu khai báo. ICCIES cấm văn bản do AI tạo. Đọc quy định nơi nộp **trước khi** dùng bản nháp này; an toàn nhất là tự viết lại toàn bộ.

## 9. Tuyên bố dữ liệu (bản nháp)

> Dữ liệu gồm thông tin hiển thị trên các trang sản phẩm của một sàn thương mại điện tử. Do điều khoản của nền tảng, dữ liệu thô không được công bố. Mã phân tích, từ điển biến và các bảng tổng hợp có tại [địa chỉ]. Người bán được thay bằng mã.

Tuyên bố này chỉ đúng khi thư mục Drive và dữ liệu thô trong repo công khai đã được xử lý.
