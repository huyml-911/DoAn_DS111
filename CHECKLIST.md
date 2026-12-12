# Checklist nộp đồ án DS111 (GĐ7 dashboard, GĐ8 báo cáo – slide – vấn đáp)

Cách dùng:
- Xong việc nào thì đổi `- [ ]` thành `- [x]`. Trên GitHub và trong VS Code (Ctrl+Shift+V) ô sẽ hiện thành dấu tick.
- Việc có ghi **Bằng chứng** là file mà việc đó phải tạo ra. Chạy `python tools/kiem_tra_tien_do.py`, mục 4 sẽ tự so ô đã tick với file thật:
  - `!!` = đã tick nhưng **chưa có file**;
  - `??` = đã có file nhưng **chưa tick**.
- Việc không có bằng chứng (ví dụ hỏi nhóm, rà soát) thì tự tick bằng tay.
- Chi tiết từng việc (vì sao, làm thế nào): `docs/KE_HOACH_BAO_CAO_SLIDE.md`, mục 6–8. Chữ cái A–M trùng với bảng ở mục 6.

## Phân công (chốt 13/12/2026)

Nhóm 3 người: **Trí Đào**, **Trí Phan**, **Huy Lê**. Mỗi người khoảng **10–11 giờ** việc còn lại, chia theo phần đã làm trước đó, để ai viết phần nào cũng là người hiểu phần đó nhất khi bị thầy vấn đáp.

| Người | Đã làm trước đó (git) | Việc còn lại | Giờ ước lượng |
|---|---|---|---|
| **Trí Đào** | làm sạch, EDA (27/11); notebook 04 bổ sung, 05, 06 bản đầu; README, công cụ kiểm tra | **Dashboard Power BI** (K1–K5, khoảng 7 giờ); báo cáo mục 5.4; slide dashboard; kịch bản demo (N5); gom thông tin nhóm (A1, A2); xuất PDF, merge lên `main` | khoảng 11 |
| **Huy Lê** | cào dữ liệu (scraper), chạy lại notebook 01–03, notebook 04 | Báo cáo **mục 1, 2, 4** (giới thiệu, mô tả dữ liệu + cách thu thập, thăm dò); hình quy trình (D); rà workbook sheet dữ liệu (M); slide phần dữ liệu + EDA và **gộp slide** (G); kiểm tra tên file nộp (N4) | khoảng 10,5 |
| **Trí Phan** | ANOVA (notebook 03), cải tiến mô hình (notebook 05, 06) | Báo cáo **mục 3, 5.1–5.3, 6** (phương pháp, kiểm định, mô hình, kết luận); **khuyến nghị cho người mua** (B); rà workbook sheet mô hình (M); slide kiểm định + mô hình; **gộp bộ hỏi–đáp** (H); tùy chọn I1, I2 | khoảng 10,5 |
| Claude | – | chuẩn bị dữ liệu và hướng dẫn dashboard (J), workbook (L), bảng mô tả (C), đổ nội dung vào template (F1), README (N2), hỗ trợ từng người khi được gọi | – |

Ai cũng phải: viết 10 câu hỏi–đáp về phần mình (H), rà số trong mục mình viết (E7), đọc toàn bộ báo cáo trước buổi vấn đáp.

## A. Thông tin cần nhóm chốt
- [ ] **A1** Số nhóm, họ tên, MSSV, ngành từng người (cho bìa và phụ lục phân công) — Ai: Trí Đào (gom thông tin)
- [ ] **A2** Hạn nộp và ngày thuyết trình — Ai: Trí Đào (gom thông tin)
- [x] **A3** Ai dựng file Power BI — Ai: ✅ Trí Đào
- [ ] **A4** Giữ hay bỏ tin Kinera 77,2 triệu — Ai: cả nhóm (họp)
- [ ] **A5** Câu cam kết dùng AI (ghi ở mục Giới thiệu và slide 3) — Ai: cả nhóm (họp)
- [ ] **A6** Có ghi đã tham khảo cách tổ chức repo của nhóm khác không — Ai: cả nhóm (họp)

## B–E. Nội dung báo cáo (bản nháp Markdown, chưa đổ vào template)
- [x] **C** Bảng mô tả 16 cột cốt lõi, tính bằng code — Ai: Claude — Bằng chứng: `bao_cao/so_lieu/bang_mo_ta_du_lieu.md`
- [ ] **B** Tổng hợp và khuyến nghị cho người mua (mục 5.3) — Ai: Trí Phan + Claude — Bằng chứng: `bao_cao/noi_dung/muc5_3_khuyen_nghi.md`
- [ ] **D** Hình quy trình tự vẽ — Ai: Huy Lê + Claude — Bằng chứng: `bao_cao/hinh/hinh_00_quy_trinh.png`
- [ ] **E1** Mục 1 Giới thiệu (2 đoạn, có cam kết) — Ai: Huy Lê — Bằng chứng: `bao_cao/noi_dung/muc1_gioi_thieu.md`
- [ ] **E2** Mục 2 Mô tả bộ dữ liệu (cách thu thập + bảng 16 cột) — Ai: Huy Lê — Bằng chứng: `bao_cao/noi_dung/muc2_mo_ta_du_lieu.md`
- [ ] **E3** Mục 3 Phương pháp phân tích (hình quy trình, khung mô hình) — Ai: Trí Phan — Bằng chứng: `bao_cao/noi_dung/muc3_phuong_phap.md`
- [ ] **E4** Mục 4 Phân tích thăm dò — Ai: Huy Lê — Bằng chứng: `bao_cao/noi_dung/muc4_tham_do.md`
- [ ] **E5** Mục 5 Kết quả phân tích (kiểm định, mô hình, dashboard) — Ai: Trí Phan (5.1–5.3), Trí Đào (5.4 dashboard) — Bằng chứng: `bao_cao/noi_dung/muc5_ket_qua.md`
- [ ] **E6** Mục 6 Kết luận + tài liệu tham khảo + phụ lục phân công — Ai: Trí Phan — Bằng chứng: `bao_cao/noi_dung/muc6_ket_luan.md`
- [ ] **E7** Rà số: mọi con số trong bản nháp đều có trong output notebook — Ai: cả nhóm (mỗi người rà mục mình viết)

## J–K. Dashboard Power BI
- [x] **J1** Script xuất dữ liệu Star Schema + kiểm tra khóa — Ai: Claude — Bằng chứng: `src/xuat_power_bi.py`, `dashboard/du_lieu/Fact_SanPham.csv`
- [x] **J2** Bảng số đúng để đối chiếu với Power BI — Ai: Claude — Bằng chứng: `dashboard/doi_chieu_so_lieu.csv`
- [x] **J3** File thiết kế: mục tiêu từng trang, bố cục, màu, công thức DAX, hướng dẫn dựng — Ai: Claude — Bằng chứng: `dashboard/THIET_KE_DASHBOARD.md`
- [ ] **K1** Dựng trang 1 "Thị trường" — Ai: Trí Đào
- [ ] **K2** Dựng trang 2 "Yếu tố đi cùng giá và lượt bán" — Ai: Trí Đào
- [ ] **K3** Dựng trang 3 "Giá này có hợp lý không?" — Ai: Trí Đào — Bằng chứng: `dashboard/*.pbix`
- [ ] **K4** Ghi kết quả đối chiếu số Power BI so với Python — Ai: Trí Đào — Bằng chứng: `dashboard/ket_qua_doi_chieu.csv`
- [ ] **K5** Chụp ảnh 3 trang cho báo cáo và slide — Ai: Trí Đào — Bằng chứng: `bao_cao/hinh/dashboard_trang*.png`

## L–M. Workbook Excel
- [x] **L1** Thêm `luu_bang` vào notebook 01, 03 (bảng mô hình đã có sẵn trong `Model/`, `models/`) và chạy lại — Ai: Claude — Bằng chứng: `bao_cao/bang/*.csv`
- [ ] **L2** Script ghép 13 sheet — Ai: Claude — Bằng chứng: `tools/tao_workbook.py`, `bao_cao/Workbook_DS111_Lazada.xlsx`
- [ ] **M** Rà nội dung từng sheet, viết sheet 00 mục lục — Ai: Huy Lê (sheet 00–07, 12), Trí Phan (sheet 08–11)

## F–H. Sản phẩm nộp
- [ ] **F1** Đổ nội dung vào đúng file template của thầy (giữ style) — Ai: Claude, Trí Đào kiểm tra — Bằng chứng: `bao_cao/*_Bao_cao.docx`
- [ ] **F2** Kiểm tra 5–10 trang, không có code trong thân bài, tài liệu tham khảo đúng style — Ai: cả nhóm
- [ ] **F3** Xuất PDF — Ai: Trí Đào — Bằng chứng: `bao_cao/*_Bao_cao.pdf`
- [ ] **G** Slide (khoảng 15 slide, 10 phút) — Ai: mỗi người làm slide phần mình; Huy Lê gộp và thống nhất giao diện — Bằng chứng: `bao_cao/*_Slide.pptx`
- [ ] **H** File hỏi–đáp vấn đáp (mỗi người khoảng 10 câu, có câu về dashboard và workbook) — Ai: mỗi người 10 câu về phần mình; Trí Phan gộp — Bằng chứng: `docs/hoi_dap_van_dap.md`

## Trước ngày nộp
- [ ] **N1** Chạy lại toàn bộ notebook, `python tools/kiem_tra_tien_do.py` báo "không có vấn đề" — Ai: Claude + Trí Đào
- [ ] **N2** Cập nhật README (số liệu, cấu trúc thư mục có `dashboard/`, `bao_cao/`) — Ai: Claude
- [ ] **N3** Merge nhánh lên `main` — Ai: Trí Đào
- [ ] **N4** Tên file bắt đầu bằng tên nhóm, không nén, data > 50 MB thì để link Drive — Ai: Huy Lê
- [ ] **N5** Tập demo 5 phút trên 1 laptop: mở sẵn báo cáo, slide, code (chế độ sáng), dashboard — Ai: cả nhóm; Trí Đào viết kịch bản demo

## Tùy chọn (chỉ làm nếu còn thời gian)
- [ ] **I1** Sai số trung vị % theo nhóm giá và nhóm thương hiệu trên test — Ai: Trí Phan
- [ ] **I2** Hiệu chỉnh Bonferroni cho 10 ANOVA, khoảng tin cậy cho các hệ số tương quan chính — Ai: Trí Phan
