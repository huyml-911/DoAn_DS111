# Checklist nộp đồ án DS111 (GĐ7 dashboard, GĐ8 báo cáo – slide – vấn đáp)

Cách dùng:
- Xong việc nào thì đổi `- [ ]` thành `- [x]`. Trên GitHub và trong VS Code (Ctrl+Shift+V) ô sẽ hiện thành dấu tick.
- Việc có ghi **Bằng chứng** là file mà việc đó phải tạo ra. Chạy `python tools/kiem_tra_tien_do.py`, mục 4 sẽ tự so ô đã tick với file thật:
  - `!!` = đã tick nhưng **chưa có file**;
  - `??` = đã có file nhưng **chưa tick**.
- Việc không có bằng chứng (ví dụ hỏi nhóm, rà soát) thì tự tick bằng tay.
- Chi tiết từng việc (vì sao, làm thế nào): `docs/KE_HOACH_BAO_CAO_SLIDE.md`, mục 6–8. Chữ cái A–M trùng với bảng ở mục 6.

## Lịch đến hạn nộp (chốt 13/12/2026)

**Nộp tất cả sản phẩm: thứ Ba 22/12/2026. Thuyết trình: thứ Năm 24/12/2026.** Mục tiêu nộp **sáng 22/12**, để buổi chiều làm dự phòng.

Có 3 mốc kiểm tra. Đến mốc mà việc chưa xong thì cả nhóm họp ngay để gỡ, không đợi tới ngày nộp:

| Ngày | Trí Đào | Huy Lê | Trí Phan | Claude |
|---|---|---|---|---|
| **CN 13/12** | push nhánh, gửi phân công cho nhóm; dựng Power BI: nạp dữ liệu, quan hệ, measure (mục 0–3 của hướng dẫn) | đọc `CHECKLIST.md`, `docs/KE_HOACH_BAO_CAO_SLIDE.md` | như Huy | workbook (L2) |
| **T2 14/12** | **họp online 30 phút** chốt A1, A4, A5, A6; dashboard trang 1 (K1) | mục 2 Mô tả dữ liệu (E2); hình quy trình (D) | bắt đầu khuyến nghị (B) | bản nháp gợi ý cho mục được nhờ |
| **T3 15/12** | trang 2 (K2) | mục 4 Thăm dò (E4) | khuyến nghị (B) xong; mục 3 Phương pháp (E3) | |
| **T4 16/12** | trang 3 (K3) | mục 1 Giới thiệu (E1); rà workbook sheet 00–07, 12 (M) | mục 6 Kết luận (E6); rà workbook sheet 08–11 (M) | |
| **T5 17/12 – MỐC 1** | đối chiếu 72 số (K4), chụp ảnh (K5), viết mục 5.4 | rà số mục 3, 5 của Trí Phan (E7) | mục 5.1–5.3 (E5); rà số mục 1, 2, 4 của Huy (E7) | rà số toàn bộ bản nháp |
| **T6 18/12** | kiểm tra bản Word | slide phần dữ liệu + EDA | slide phần kiểm định + mô hình | **đổ nội dung vào template** (F1) |
| **T7 19/12** | slide dashboard; cả nhóm kiểm tra 5–10 trang, style, tài liệu tham khảo (F2) | như Trí Đào | như Trí Đào; tùy chọn I1, I2 (chỉ khi đã xong phần chính) | sửa theo góp ý |
| **CN 20/12 – MỐC 2** | **tập thuyết trình lần 1**, bấm giờ 10 phút + 5 phút demo | **gộp slide** (G) | **gộp bộ hỏi–đáp** (H) | |
| **T2 21/12** | sửa theo buổi tập; xuất PDF (F3); **merge lên `main`** (N3) | đặt tên file theo nhóm, không nén (N4) | sửa theo buổi tập | chạy lại toàn bộ (N1), README (N2) |
| **T3 22/12 – NỘP** | **nộp buổi sáng**: báo cáo .docx + .pdf, code + data, slide | | | |
| T4 23/12 | **tập lần 2 + vấn đáp chéo**: mỗi người hỏi 2 người kia | như Trí Đào | như Trí Đào | |
| **T5 24/12** | **thuyết trình** | | | |

Cách đẩy nhanh:
- **Làm song song:** dashboard (Trí Đào) không phụ thuộc báo cáo; ba người viết ba phần khác nhau cùng lúc.
- **Claude soạn bản nháp đầu** cho mục nào được nhờ, từ README và output notebook. Người phụ trách đọc, sửa thành lời của mình và kiểm số. Người phụ trách vẫn phải hiểu từng câu, vì thầy vấn đáp từng người. Ghi việc dùng AI vào cam kết (A5).
- **Viết Markdown trước** (`bao_cao/noi_dung/`), chưa cần căn chỉnh Word; đổ vào template một lần ở ngày 18/12.
- Mỗi tối tick checklist rồi chạy `python tools/kiem_tra_tien_do.py`. Mục 4 sẽ in **"QUÁ HẠN"** cho việc trễ.

## Phân công (chốt 13/12/2026)

Nhóm 3 người: **Trí Đào**, **Trí Phan**, **Huy Lê**. Mỗi người khoảng **10–11 giờ** việc còn lại, chia theo phần đã làm trước đó, để ai viết phần nào cũng là người hiểu phần đó nhất khi bị thầy vấn đáp.

| Người | Đã làm trước đó (git) | Việc còn lại | Giờ ước lượng |
|---|---|---|---|
| **Trí Đào** | làm sạch, EDA (27/11); notebook 04 bổ sung, 05, 06 bản đầu; README, công cụ kiểm tra | **Dashboard Power BI** (K1–K5, khoảng 7 giờ); báo cáo mục 5.4; slide dashboard; kịch bản demo (N5); gom thông tin nhóm (A1, A2); xuất PDF, merge lên `main` | khoảng 11 |
| **Huy Lê** | cào dữ liệu (scraper), chạy lại notebook 01–03, notebook 04 | Báo cáo **mục 1, 2, 4** (giới thiệu, mô tả dữ liệu + cách thu thập, thăm dò); hình quy trình (D); rà workbook sheet dữ liệu (M); slide phần dữ liệu + EDA và **gộp slide** (G); kiểm tra tên file nộp (N4) | khoảng 10,5 |
| **Trí Phan** | ANOVA (notebook 03), cải tiến mô hình (notebook 05, 06) | Báo cáo **mục 3, 5.1–5.3, 6** (phương pháp, kiểm định, mô hình, kết luận); **khuyến nghị cho người mua** (B); rà workbook sheet mô hình (M); slide kiểm định + mô hình; **gộp bộ hỏi–đáp** (H); tùy chọn I1, I2 | khoảng 10,5 |
| Claude | – | chuẩn bị dữ liệu và hướng dẫn dashboard (J), workbook (L), bảng mô tả (C), đổ nội dung vào template (F1), README (N2), hỗ trợ từng người khi được gọi | – |

Hướng dẫn chi tiết phần Trí Phan (khuyến nghị, gộp hỏi–đáp, các mục báo cáo): `docs/huong_dan_tri_phan.md`.

Ai cũng phải: viết 10 câu hỏi–đáp về phần mình (H), rà số trong mục mình viết (E7), đọc toàn bộ báo cáo trước buổi vấn đáp.

## A. Thông tin cần nhóm chốt
- [x] **A1** Số nhóm, họ tên, MSSV, ngành từng người (cho bìa và phụ lục phân công) (điền vào `docs/hop_nhom_14_12.md` mục 1; cần trước 18/12 để làm bìa; ✅ 15/12 đủ: Nhóm 30, lớp DS111.R11, ngành KHMT, họ tên + MSSV 3 người) — Ai: Trí Đào (gom thông tin) — Hạn: 14/12
- [x] **A2** Hạn nộp và ngày thuyết trình (✅ nộp 22/12, thuyết trình 24/12) — Ai: Trí Đào (gom thông tin) — Hạn: 13/12
- [x] **A3** Ai dựng file Power BI — Ai: ✅ Trí Đào
- [x] **A4** Giữ hay bỏ tin Kinera 77,2 triệu (✅ 15/12: **BỎ** – loại ở notebook 01 mục B.5, chạy lại notebook 01–06, cập nhật mọi số) — Ai: cả nhóm (họp) — Hạn: 14/12
- [x] **A5** Câu cam kết dùng AI (ghi ở mục Giới thiệu và slide 3) (✅ 15/12: **GIỮ** câu cam kết ghi cụ thể – bản Huy viết trong mục 1, bỏ câu tham khảo [2] theo A6) — Ai: cả nhóm (họp) — Hạn: 14/12
- [x] **A6** Có ghi đã tham khảo cách tổ chức repo của nhóm khác không (✅ 15/12: **KHÔNG ghi** – bỏ câu tham khảo và mục [2] trong mục 1, tài liệu tham khảo) — Ai: cả nhóm (họp) — Hạn: 14/12
- [x] **A0** Tài liệu họp 14/12: bảng điền thông tin, đề xuất cho A4 và A6, 2 bản nháp câu cam kết AI — Ai: Claude, Trí Đào chủ trì — Hạn: 14/12 — Bằng chứng: `_luu_tru/docs/hop_nhom_14_12.md`

## B–E. Nội dung báo cáo (bản nháp Markdown, chưa đổ vào template)
- [x] **C** Bảng mô tả 16 cột cốt lõi, tính bằng code — Ai: Claude — Bằng chứng: `bao_cao/so_lieu/bang_mo_ta_du_lieu.md`
- [x] **B** Tổng hợp và khuyến nghị cho người mua (mục 5.3) (✅ 15/12: bản Trí Phan gửi qua Zalo, Claude thay số theo 1498 dòng; **Trí Phan đọc lại**) — Ai: Trí Phan + Claude — Hạn: 15/12 — Bằng chứng: `bao_cao/noi_dung/muc5_3_khuyen_nghi.md`
- [x] **D** Hình quy trình tự vẽ — Ai: Huy Lê + Claude — Hạn: 14/12 — Bằng chứng: `bao_cao/hinh/hinh_00_quy_trinh.png`
- [x] **E1** Mục 1 Giới thiệu (2 đoạn, có cam kết) — Ai: Huy Lê — Hạn: 16/12 — Bằng chứng: `bao_cao/noi_dung/muc1_gioi_thieu.md`
- [x] **E2** Mục 2 Mô tả bộ dữ liệu (cách thu thập + bảng 16 cột) — Ai: Huy Lê — Hạn: 14/12 — Bằng chứng: `bao_cao/noi_dung/muc2_mo_ta_du_lieu.md`
- [x] **E3** Mục 3 Phương pháp phân tích (hình quy trình, khung mô hình) (✅ 15/12: Trí Phan đẩy lên main 20:15, Claude thay số theo 1498 dòng; **Trí Phan đọc lại**) — Ai: Trí Phan — Hạn: 15/12 — Bằng chứng: `bao_cao/noi_dung/muc3_phuong_phap.md`
- [x] **E4** Mục 4 Phân tích thăm dò — Ai: Huy Lê — Hạn: 15/12 — Bằng chứng: `bao_cao/noi_dung/muc4_tham_do.md`
- [x] **E5** Mục 5 Kết quả phân tích (kiểm định, mô hình, dashboard) (✅ 15/12: 5.1–5.2 từ bản Trí Phan gửi qua Zalo, Claude thay số theo 1498 dòng và sửa lý do chọn OLS; **Trí Phan đọc lại**) — Ai: Trí Phan (5.1–5.3; mục 5.4 ở việc E54) — Hạn: 17/12 — Bằng chứng: `bao_cao/noi_dung/muc5_ket_qua.md`
- [x] **E54** Mục 5.4 Dashboard và workbook (bản nháp, Trí Đào đọc lại và sửa thành lời của mình) — Ai: Trí Đào — Hạn: 17/12 — Bằng chứng: `bao_cao/noi_dung/muc5_4_dashboard_workbook.md`
- [x] **E6** Mục 6 Kết luận + tài liệu tham khảo + phụ lục phân công (✅ 15/12: Trí Phan đẩy lên main 20:15, Claude thay số, sửa phụ lục theo phân công thật; **Trí Phan đọc lại**; còn thiếu số nhóm, ngành) — Ai: Trí Phan — Hạn: 16/12 — Bằng chứng: `bao_cao/noi_dung/muc6_ket_luan.md`
- [x] **E7** Rà số: mọi con số trong bản nháp đều có trong output notebook — Ai: cả nhóm (mỗi người rà mục mình viết; ✅ 15/12: mục 5.4 và mục 1, 2, 4 của Huy đã cập nhật số trên dữ liệu 1498 dòng – Huy đọc lại; mục 5.1–5.3 của Trí Phan đã thay số 15/12 – Trí Phan đọc lại; ✅ 15/12 rà tự động đủ 6 mục (1, 2, 3, 4, 5.1–5.4, 6): mọi số đều có trong output; Huy và Trí Phan vẫn đọc lại mục mình) — Hạn: 17/12

## J–K. Dashboard Power BI
- [x] **J1** Script xuất dữ liệu Star Schema + kiểm tra khóa — Ai: Claude — Bằng chứng: `src/xuat_power_bi.py`, `dashboard/du_lieu/Fact_SanPham.csv`
- [x] **J2** Bảng số đúng để đối chiếu với Power BI — Ai: Claude — Bằng chứng: `dashboard/doi_chieu_so_lieu.csv`
- [x] **J3** File thiết kế: mục tiêu từng trang, bố cục, màu, công thức DAX, hướng dẫn dựng — Ai: Claude — Bằng chứng: `dashboard/THIET_KE_DASHBOARD.md`
- [x] **K1** Dựng trang 1 "Thị trường" — Ai: Trí Đào — Hạn: 14/12
- [x] **K2** Dựng trang 2 "Yếu tố đi cùng giá và lượt bán" — Ai: Trí Đào — Hạn: 15/12
- [x] **K3** Dựng trang 3 "Giá này có hợp lý không?" — Ai: Trí Đào — Hạn: 16/12 — Bằng chứng: `dashboard/*.pbix`
- [x] **K4** Ghi kết quả đối chiếu số Power BI so với Python (✅ chạy lại 15/12 trên 1498 dòng: 72/72) — Ai: Trí Đào — Hạn: 17/12 — Bằng chứng: `dashboard/ket_qua_doi_chieu.csv`
- [x] **K5** Chụp ảnh 3 trang cho báo cáo và slide (✅ chụp lại 15/12 trên 1498 dòng; .pbix lưu lại 15/12) — Ai: Trí Đào — Hạn: 17/12 — Bằng chứng: `bao_cao/hinh/dashboard_trang*.png`

## L–M. Workbook Excel
- [x] **L1** Thêm `luu_bang` vào notebook 01, 03 (bảng mô hình đã có sẵn trong `Model/`, `models/`) và chạy lại — Ai: Claude — Bằng chứng: `bao_cao/bang/*.csv`
- [x] **L2** Script ghép 13 sheet — Ai: Claude — Hạn: 14/12 — Bằng chứng: `_luu_tru/tools/tao_workbook.py`, `bao_cao/Workbook_DS111_Lazada.xlsx`
- [x] **M** Rà nội dung từng sheet, viết sheet 00 mục lục (✅ 15/12: Huy rà đủ 13 sheet, gồm cả sheet 08–11 thay Trí Phan – Trí Đào xác nhận) — Ai: Huy Lê (sheet 00–07, 12), Trí Phan (sheet 08–11) — Hạn: 16/12

## F–H. Sản phẩm nộp
- [x] **F1** Đổ nội dung vào đúng file template của thầy (giữ style) (✅ 18/12: `bao_cao/Nhom30_Bao_cao.docx` tạo bằng `python -X utf8 tools/tao_bao_cao_word.py` từ bản gọn + đúng file template: bìa Nhóm 30 – DS111.R11, 3 thành viên KHMT; header DS111, footer tên nhóm + số trang; **thân bài 10 trang** (Trang 1–10), TLTK + phụ lục 3 trang sau; Huy, Trí Phan chưa đọc lại bản gọn – sửa xong thì chạy lại script) — Ai: Claude, Trí Đào kiểm tra — Hạn: 18/12 — Bằng chứng: `bao_cao/*_Bao_cao.docx`
- [ ] **F2** Kiểm tra 5–10 trang, không có code trong thân bài, tài liệu tham khảo đúng style — Ai: cả nhóm — Hạn: 19/12
- [x] **F3** Xuất PDF (✅ 21/12: `bao_cao/Nhom30_Bao_cao.pdf` xuất từ bản Word đã thêm link dataset [2] và code [3]) — Ai: Trí Đào — Hạn: 21/12 — Bằng chứng: `bao_cao/*_Bao_cao.pdf`
- [ ] **G** Slide (khoảng 15 slide, 10 phút) (16/12: **bản demo Beamer** `slides/Nhom30_Slide_demo.pdf` – 17 slide + 2 dự phòng, ghi người trình bày từng slide; Huy, Trí Phan góp ý slide phần mình; Huy gộp, chốt bản cuối) — Ai: mỗi người làm slide phần mình; Huy Lê gộp và thống nhất giao diện — Hạn: 20/12 — Bằng chứng: `bao_cao/*_Slide.pptx`
- [x] **GTD** Nội dung slide dashboard (slide 14) + lời nói — Ai: Trí Đào — Hạn: 19/12 — Bằng chứng: `docs/slide_va_demo_tri_dao.md`
- [ ] **H** File hỏi–đáp vấn đáp (mỗi người khoảng 10 câu, có câu về dashboard và workbook) — Ai: mỗi người 10 câu về phần mình; **Trí Đào làm thay Trí Phan** (gộp + 10 câu phần kiểm định, mô hình; quyết định 15/12; ✅ 15/12 đã có file gộp + 12 câu phần kiểm định, mô hình; **còn chờ 10 câu của Huy**) — Hạn: 20/12 — Bằng chứng: `docs/hoi_dap_van_dap.md`
- [x] **HTD** 11 câu hỏi–đáp phần dashboard, workbook — Ai: Trí Đào — Hạn: 20/12 — Bằng chứng: `docs/hoi_dap/hoi_dap_tri_dao.md`

## Trước ngày nộp
- [x] **N1** Chạy lại toàn bộ notebook, `python tools/kiem_tra_tien_do.py` báo "không có vấn đề" (✅ 15/12: chạy lại 01–06 trên bản chép, 0 ô lỗi, 15 file dữ liệu/bảng khớp bản commit; **chạy lại lần nữa nếu notebook đổi trước 21/12**) — Ai: Claude + Trí Đào — Hạn: 21/12
- [x] **N2** Cập nhật README (số liệu, cấu trúc thư mục có `dashboard/`, `bao_cao/`) (✅ 15/12: rà mọi số theo 1498 dòng, cấu trúc thư mục, cách chạy 5 bước, họ tên + MSSV; còn thiếu số nhóm, ngành) — Ai: Claude — Hạn: 21/12
- [ ] **N3** Merge nhánh lên `main` — Ai: Trí Đào — Hạn: 21/12
- [ ] **N4** Tên file bắt đầu bằng tên nhóm, không nén, data > 50 MB thì để link Drive — Ai: Huy Lê — Hạn: 21/12
- [x] **N5a** Kịch bản demo 5 phút: chuẩn bị, bảng thời gian, xử lý sự cố — Ai: Trí Đào — Hạn: 20/12 — Bằng chứng: `docs/slide_va_demo_tri_dao.md`
- [ ] **N5** Tập demo 5 phút trên 1 laptop: mở sẵn báo cáo, slide, code (chế độ sáng), dashboard — Ai: cả nhóm; Trí Đào viết kịch bản demo — Hạn: 23/12

## Tùy chọn (chỉ làm nếu còn thời gian)
- [x] **I1** (✅ 15/12: notebook 07, `bao_cao/bang/nb07_sai_so_theo_nhom.csv`) Sai số trung vị % theo nhóm giá và nhóm thương hiệu trên test — Ai: **Trí Đào làm thay Trí Phan** (giao lại 15/12) — Hạn: 19/12
- [x] **I2** (✅ 15/12: notebook 07, Bonferroni + Holm không đổi kết luận nào; khoảng tin cậy 13 cặp tương quan) Hiệu chỉnh Bonferroni cho 10 ANOVA, khoảng tin cậy cho các hệ số tương quan chính — Ai: **Trí Đào làm thay Trí Phan** (giao lại 15/12) — Hạn: 19/12
