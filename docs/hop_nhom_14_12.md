# Họp nhóm 30 phút – Thứ Hai 14/12/2026

Người chủ trì: Trí Đào. Mục tiêu: chốt 4 việc A1, A4, A5, A6 trong `CHECKLIST.md`, để Huy Lê và Trí Phan viết báo cáo không bị chặn. Ghi quyết định ngay vào file này rồi tick checklist.

## 1. Thông tin bìa báo cáo và phụ lục phân công (A1) – 5 phút

Mỗi người điền dòng của mình (ngành theo template: KHDL / CNTT / HTTT):

| STT | Họ tên | MSSV | Ngành |
|---|---|---|---|
| 1 | Đào Xuân Minh Trí | 24521826 | KHMT |
| 2 | Phan Minh Trí | 24521843 | KHMT |
| 3 | Lê Minh Huy | 24520667 | KHMT |

(✅ 15/12: Trí Đào cung cấp đủ: **Nhóm 30**, lớp **DS111.R11**, ngành **KHMT** (Khoa học máy tính).)

- Số nhóm (theo danh sách của thầy): **Nhóm 30** – lớp DS111.R11
- Tên file nộp sẽ là `Nhom<số>_Bao_cao.docx`, `Nhom<số>_Bao_cao.pdf`, `Nhom<số>_Slide.pptx` (template: tên sản phẩm bắt đầu bằng tên nhóm).

## 2. Tin Kinera 77,2 triệu: giữ hay bỏ? (A4) – 5 phút

**Thông tin:** tin Kinera Verdandi giá 77.245.000 đ, gấp 5,2 lần giá cao thứ hai; 0 lượt bán, 0 đánh giá, shop thường gửi từ nước ngoài (notebook 04 mục A.2). Tin này đã được đánh dấu `price_outlier = 1` (cùng 20 tin khác), nằm trong tập train của cách chia chính và tập test của cách chia theo shop.

**Đề xuất: GIỮ, và ghi vào phần hạn chế.** Lý do:
1. Đây là tin thật trên Lazada, không phải lỗi nhập liệu; bỏ đi phải có lý do rõ ràng.
2. Notebook 05 mục 4.3 đã kiểm tra độ nhạy: bỏ các tin `price_outlier = 1` khỏi train thì R² hiệu chỉnh từ 0,637 lên 0,653, và **cả 8 hệ số cốt lõi giữ nguyên dấu và ý nghĩa**. Kết luận không phụ thuộc vào tin này.
3. Mô hình dùng log giá và sai số trung vị theo %, ít bị một tin cực đắt kéo lệch.
4. Bỏ tin này thì phải chạy lại notebook 01 → 06 và **sửa mọi con số** trong báo cáo, dashboard, workbook, trong khi chỉ còn 8 ngày tới hạn nộp.

Quyết định của nhóm: ☐ Giữ (ghi vào hạn chế)  ☑ **Bỏ** (Trí Đào chốt 15/12). Đã loại ở notebook 01 mục B.5 (bước `B5-loại tin`), chạy lại notebook 01–06 và cập nhật số trong notebook, README, dashboard, workbook, các bản nháp.

## 3. Câu cam kết dùng AI (A5) – 10 phút

Template bắt buộc đoạn 2 của mục Giới thiệu phải cam kết minh bạch về bộ dữ liệu và việc dùng AI; thiếu thì bị trừ điểm. Câu cam kết phải **đúng với việc nhóm thật sự đã làm**. Mọi người đọc 2 bản nháp, chọn hoặc sửa:

**Bản A (ghi cụ thể – đề xuất):**
> Bộ dữ liệu do nhóm tự thu thập trên lazada.vn trong hai đợt 13/11 và 19/11/2026 bằng script tự viết [1]; đề tài và toàn bộ phân tích do nhóm thực hiện, không dựa trên đề tài có sẵn. Nhóm có sử dụng trợ lý AI (Claude, Anthropic) để hỗ trợ viết và rà soát code, gợi ý bố cục dashboard, soạn bản nháp một số đoạn văn và kiểm tra số liệu trong báo cáo khớp với kết quả chạy. Mọi kết quả đều do nhóm chạy lại, kiểm tra và chịu trách nhiệm; các thành viên giải thích được từng bước đã làm.

**Bản B (ngắn):**
> Dữ liệu do nhóm tự thu thập trên lazada.vn (13/11 và 19/11/2026) [1]. Nhóm có dùng công cụ AI (Claude) hỗ trợ lập trình và trình bày; mọi kết quả do nhóm tự chạy, kiểm tra và giải thích được.

Lưu ý khi chọn: thầy vấn đáp từng người, nên ai cũng phải tự giải thích được phần mình viết, kể cả phần AI soạn nháp.

Quyết định: ☑ **Giữ câu cam kết ghi cụ thể** (Trí Đào chốt 15/12): dùng đoạn Huy viết trong `bao_cao/noi_dung/muc1_gioi_thieu.md` (giống Bản A, có ghi script cào chạy qua Claude in Chrome), bỏ câu tham khảo [2] theo mục 4.

## 4. Có ghi việc tham khảo repo nhóm khác không? (A6) – 5 phút

**Thông tin:** nhóm có đọc repo `Vie-is-mee/Data-Analysis_DS111` (một nhóm khác cùng môn, đề tài xe cũ Craigslist) để học **cách tổ chức tài liệu**: README, workbook Excel, ý tưởng đối chiếu số giữa dashboard và Python. Nhóm **không dùng code, dữ liệu hay văn bản** của họ (`docs/so_sanh_voi_repo_tham_khao.md`). Template có dòng "Bộ dữ liệu, đề tài có sử dụng/tham khảo dự án mẫu … [1]".

**Đề xuất: GHI.** Chỉ cần một câu, ghi vào cuối đoạn cam kết và có mục trong tài liệu tham khảo:
> Nhóm có tham khảo cách tổ chức tài liệu (README, workbook) của một đồ án cùng môn [2]; dữ liệu, code và nội dung phân tích là của nhóm.

Lý do: nếu thầy biết repo đó mà nhóm không ghi, sẽ khó giải thích vì sao workbook và cách đối chiếu dashboard giống ý tưởng của họ. Ghi ra thì an toàn và đúng tinh thần minh bạch của template.

Quyết định: ☐ Ghi  ☑ **Không ghi** (Trí Đào chốt 15/12). Việc kéo theo: bỏ câu "nhóm chỉ tham khảo cách tổ chức tài liệu … [2]" trong đoạn cam kết mục 1 (`bao_cao/noi_dung/muc1_gioi_thieu.md`, đang ở nhánh `huy-muc2-quy-trinh`) và không đưa mục [2] vào tài liệu tham khảo.

## 5. Nhắc lịch – 5 phút

- Huy Lê: mục 2 + hình quy trình **hạn 14/12**, mục 4 **15/12**, mục 1 **16/12**.
- Trí Phan: khuyến nghị **15/12**, mục 3 **15/12**, mục 6 **16/12**, mục 5.1–5.3 **17/12**.
- Rà workbook (M): **16/12**.
- **Mốc 1 – 17/12:** đủ bản nháp 6 mục trong `bao_cao/noi_dung/`.
- Ai muốn Claude soạn bản nháp đầu cho mục của mình thì nói, nhưng phải tự đọc, sửa thành lời của mình và kiểm lại số.
- Dashboard (Trí Đào) đã **xong 13/12**, workbook đã có: mọi người `git pull` để xem.
