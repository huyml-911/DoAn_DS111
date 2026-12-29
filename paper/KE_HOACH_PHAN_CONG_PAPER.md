# Kế hoạch và phân công – bổ sung theo góp ý của thầy, hướng tới paper

Nhóm 30, DS111. Lập ngày 29/12/2026. Nhánh làm việc: `phat-trien-paper`. Không sửa `main`, `NỘP`, `FINAL` vì đó là hồ sơ đã nộp.

## 1. Thầy yêu cầu gì, ai chịu trách nhiệm

| # | Góp ý của thầy | Nhóm hiểu là | Người chịu trách nhiệm | Sản phẩm |
|---|---|---|---|---|
| 1 | Mô tả lại quy trình thu thập dữ liệu bằng diagram học thuật | Vẽ lại quy trình và viết lại mục thu thập dữ liệu, số nào cũng truy được về nguồn | **Lê Minh Huy** | `fig_01`, `MUC_THU_THAP_DU_LIEU_HOC_THUAT.md` |
| 2 | Tìm hiểu cách thiết kế diagram học thuật | Có tài liệu quy ước chung, mọi hình tuân theo | **Lê Minh Huy** | `CHUAN_DIAGRAM_VA_MAU_PAPER.md`, `fig_02` |
| 3 | Xem lại chuẩn màu để đăng paper | Màu an toàn cho người mù màu, in đen trắng vẫn đọc được | **Lê Minh Huy** | `src/academic_style.py`, `fig_00` |
| 4 | Trình bày các mô hình trên thang R², thêm tham số tuning | So mọi mô hình trên cùng một thang R² và cùng cách chia dữ liệu; công khai không gian tham số và giá trị được chọn | **Trí Phan** | `KET_QUA_MO_HINH_R2_TUNING.md`, `fig_03`, `fig_04`, `bang_tuning_*`, `bang_so_sanh_*` |
| 5 | Minh bạch kết quả, giải thích các biến | Biết mỗi biến từ đâu ra, vì sao giữ hay loại, hệ số nghĩa là gì, mô hình sai ở đâu | **Trí Đào** (trưởng nhóm) | `MINH_BACH_BIEN_VA_KET_QUA.md`, `fig_05`, `fig_06`, `bang_dong_chay_*`, `bang_giai_thich_*`, `bang_minh_bach_*` |
| + | Hướng tới paper | Tổng quan nghiên cứu, đề cương, nơi nộp | **Trí Đào** điều phối, cả nhóm viết | `BAN_THAO_PAPER.md`, `PHAN_TICH_BO_SUNG.md`, `DE_CUONG_PAPER.md`, `TONG_QUAN_VA_NOI_NOP.md`, `references.bib` |

Cách chia này theo phần mỗi người đã làm ở đồ án: Huy viết mục dữ liệu và hình quy trình, Trí Phan làm notebook so sánh mô hình, Trí Đào làm OLS, dashboard và ghép bài.

## 2. Việc của từng người và hạn

**Hạn của thầy: thứ Ba 12/01/2027.** Nhóm khóa nội dung ngày 10/01 và gửi thầy tối 11/01, chừa một ngày dự phòng. Trí Đào thi ngày 05/01 nên việc nặng của Trí Đào bắt đầu từ 06/01.

Code, hình, bảng và khung bản thảo do Claude tạo. **Người phụ trách phải kiểm lại, viết lại bằng lời mình và giải thích được**, vì thầy sẽ hỏi người chứ không hỏi file. Việc ghi **(bắt buộc)** không xong thì không gửi được; việc còn lại làm khi còn thời gian.

### Lê Minh Huy – dữ liệu, diagram, chuẩn màu

| Mã | Việc | Hạn | Xong khi |
|---|---|---|---|
| H1 **(bắt buộc)** | Trả lời phụ lục C của `MUC_THU_THAP_DU_LIEU_HOC_THUAT.md`: cách chạy tiếp sau 4 lần gặp CAPTCHA, có đọc điều khoản hay xin phép không. So số trên `fig_01` với `scraper/logs` | T5 31/12 | Trả lời được ghi ngay trong phụ lục C |
| H2 **(bắt buộc)** | Xử lý quyền xem repo và thư mục Drive theo quyết định của nhóm và thầy (Huy là chủ repo) | T5 31/12 | Nhóm biết ai đang xem được dữ liệu thô |
| H3 **(bắt buộc)** | Viết lại mục 3 (Dữ liệu) trong `BAN_THAO_PAPER.md` bằng lời mình, gồm hạn chế chọn mẫu và đạo đức | T3 05/01 | Trí Đào đọc hiểu, không cần hỏi lại |
| H4 | In đen trắng khổ A4 mọi hình của bài, ghi chỗ không đọc được | T3 05/01 | Danh sách lỗi hình, hoặc ghi "không có lỗi" |
| H5 **(bắt buộc)** | Phản biện chéo phần của Trí Phan: chạy notebook 09, hỏi lại 5 câu về cách đánh giá | T6 08/01 | Ghi tên và nhận xét vào `CHECKLIST_PAPER.md` |

### Trí Phan – mô hình, thang R², tuning

| Mã | Việc | Hạn | Xong khi |
|---|---|---|---|
| P1 **(bắt buộc)** | Chạy `notebooks/09_paper_tuning_r2_minh_bach.ipynb` trên máy mình | T5 31/12 | 0 ô lỗi, in ra "Mọi kiểm tra đều đạt" |
| P2 **(bắt buộc)** | Giải thích được không nhìn tài liệu: vì sao chia theo shop, nested CV, từng tham số tuning, vì sao R² có thể âm, phép thử cơ chế ở `PHAN_TICH_BO_SUNG.md` | T7 02/01 | Gọi 15 phút, giảng cho Trí Đào nghe |
| P3 | Xem các tham số nằm sát biên, trước hết là HistGradientBoosting (`KET_QUA_MO_HINH_R2_TUNING.md` mục 2.4). Nếu mở rộng khoảng tìm thì chạy trên Kaggle | T3 05/01 | Ghi quyết định: mở rộng, hoặc nêu là hạn chế |
| P4 **(bắt buộc)** | Viết lại mục 2.3, 4.2, 4.3, 5.2, 5.3 trong `BAN_THAO_PAPER.md` bằng lời mình | T4 06/01 | Mọi số khớp file CSV |
| P5 **(bắt buộc)** | Phản biện chéo phần của Trí Đào: chọn 5 biến, dò từ cột thô tới hệ số | T6 08/01 | Ghi tên và nhận xét vào `CHECKLIST_PAPER.md` |

### Trí Đào (trưởng nhóm) – biến, minh bạch kết quả, ghép bài

| Mã | Việc | Hạn | Xong khi |
|---|---|---|---|
| D1 **(bắt buộc)** | Hỏi thầy 5 câu ở mục 4, trước hết là quyền dùng dữ liệu | T4 30/12 | Có câu trả lời, hoặc đã nhắc lại sau 3 ngày |
| D2 **(bắt buộc)** | Commit, push nhánh `phat-trien-paper`; báo nhóm bộ biến chính là 20 biến | T4 30/12 | Huy và Trí Phan pull được |
| D3 | Đọc toàn văn `wang2024lazada`: họ có chia dữ liệu theo người bán không | T7 02/01 | Ghi một dòng kết luận vào `TONG_QUAN_VA_NOI_NOP.md` |
| – | Thi ngày 05/01, không xếp việc từ 03/01 đến 05/01 | | |
| D4 **(bắt buộc)** | Kiểm bảng 20 biến; viết lại mục 1, 2.1, 2.2, 4.1, 5.1, 5.4, 5.5, 6–8 bằng lời mình | T6 08/01 | Mọi số khớp file CSV |
| D5 **(bắt buộc)** | Bỏ mọi trích dẫn chưa ai đọc; phản biện chéo phần của Huy | T7 09/01 | Danh sách "cần đọc" ở đầu bản thảo đã trống |
| D6 **(bắt buộc)** | Ghép bài, thống nhất thuật ngữ, xuất Word/PDF, gửi thầy | T2 11/01 | Đã gửi, cả nhóm nhận bản cuối |

## 3. Lịch chung

| Mốc | Phải có |
|---|---|
| T4 30/12 | Khung đã push, mỗi người xác nhận nhận việc, câu hỏi đã gửi thầy |
| T5 31/12 | H1, H2, P1. **Có gì sai ở dữ liệu hay số thì báo ngay hôm đó** |
| T7 02/01 | P2, D3. Gọi nhóm 20 phút: chốt cách nói về OLS (mục 4b) |
| T3 05/01 | H3, H4, P3 |
| T6 08/01 | H5, P4 (từ 06/01), P5, D4 |
| CN 10/01 | Khóa nội dung. Cả nhóm đọc bản ghép một lượt, mỗi người thử trả lời 5 câu của người khác |
| T2 11/01, tối | Gửi thầy |
| **T3 12/01** | **Hạn của thầy** (dự phòng) |

**Nếu trễ:** cắt H4, P3, D3 trước. Không cắt kiểm số và phản biện chéo. Ai trễ quá một ngày thì báo để Trí Đào chuyển việc.

**Nếu thầy không cho dùng dữ liệu Lazada để công bố:** bản gửi 12/01 vẫn là phần bổ sung đồ án. Hướng paper chuyển sang bộ dữ liệu công khai có mã người bán (`TONG_QUAN_VA_NOI_NOP.md` mục 3).

## 4. Năm câu cần hỏi thầy

1. **Quyền dùng dữ liệu (hỏi trước tiên).** Điều khoản hiện hành của Lazada cấm thu thập tự động và dùng nội dung để huấn luyện mô hình khi chưa có phép bằng văn bản. Nhóm có được dùng dữ liệu này để công bố không? Có nên khóa Drive và dữ liệu thô trong repo không? Trong lúc chờ: **không cào thêm**. Chi tiết: `TONG_QUAN_VA_NOI_NOP.md` mục 4.
2. Bản nộp ngày 12/01 cần ở dạng nào: báo cáo sửa lại, phụ lục, hay bản thảo paper?
3. Thầy muốn hướng tới hội nghị hay tạp chí nào, viết tiếng Việt hay tiếng Anh?
4. Thầy có đứng tên đồng tác giả hoặc tác giả liên hệ không, thứ tự tác giả thế nào?
5. Trọng tâm bài: giải thích giá bằng mô hình hồi quy, hay so sánh cách đánh giá mô hình (chia ngẫu nhiên và chia theo shop)?

## 4b. Bộ biến và cách nói về OLS

- **Bộ biến chính: 20 biến (trưởng nhóm chốt ngày 29/12/2026).** Bỏ phí ship vì biến này làm lộ giá ở shop lớn nhất. Bộ 21 biến giữ để đối chiếu. Hình 3–6 dùng bản có hậu tố `_bo_phi_ship`. **Trí Đào báo lại cho Huy và Trí Phan.**
- **Nói thế nào về OLS (nhóm còn phải chốt).** Đồ án kết luận giữ OLS theo ngưỡng 0,03; đánh giá mới có mô hình vượt ngưỡng. Đề xuất: Extra Trees để dự đoán, OLS để giải thích, và nói rõ khác biệt chưa có ý nghĩa thống kê.

## 5. Quy tắc chung

- Không bịa số. Số trong bài phải có trong file CSV hoặc output đã chạy.
- Hình dùng chung `src/academic_style.py`, xuất PDF và PNG, chữ khi in từ 7pt trở lên.
- Một phần chỉ tính là xong khi người phụ trách giải thích được và người phản biện chéo đã ký tên vào `CHECKLIST_PAPER.md`.
- Nếu kết quả mới khác báo cáo đã nộp, ghi rõ khác ở đâu và vì sao, không sửa lặng lẽ.
- Khai báo việc dùng AI trong bản gửi thầy và trong paper.
