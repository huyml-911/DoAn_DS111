# Checklist nộp đồ án DS111 (GĐ7 dashboard, GĐ8 báo cáo – slide – vấn đáp)

Cách dùng:
- Xong việc nào thì đổi `- [ ]` thành `- [x]`. Trên GitHub và trong VS Code (Ctrl+Shift+V) ô sẽ hiện thành dấu tick.
- Việc có ghi **Bằng chứng** là file mà việc đó phải tạo ra. Chạy `python tools/kiem_tra_tien_do.py`, mục 4 sẽ tự so ô đã tick với file thật:
  - `!!` = đã tick nhưng **chưa có file**;
  - `??` = đã có file nhưng **chưa tick**.
- Việc không có bằng chứng (ví dụ hỏi nhóm, rà soát) thì tự tick bằng tay.
- Chi tiết từng việc (vì sao, làm thế nào): `docs/KE_HOACH_BAO_CAO_SLIDE.md`, mục 6–8. Chữ cái A–M trùng với bảng ở mục 6.

## A. Thông tin cần nhóm chốt
- [ ] **A1** Số nhóm, họ tên, MSSV, ngành từng người (cho bìa và phụ lục phân công) — Ai: cả nhóm
- [ ] **A2** Hạn nộp và ngày thuyết trình — Ai: cả nhóm
- [ ] **A3** Ai dựng file Power BI — Ai: cả nhóm
- [ ] **A4** Giữ hay bỏ tin Kinera 77,2 triệu — Ai: cả nhóm
- [ ] **A5** Câu cam kết dùng AI (ghi ở mục Giới thiệu và slide 3) — Ai: cả nhóm
- [ ] **A6** Có ghi đã tham khảo cách tổ chức repo của nhóm khác không — Ai: cả nhóm

## B–E. Nội dung báo cáo (bản nháp Markdown, chưa đổ vào template)
- [x] **C** Bảng mô tả 16 cột cốt lõi, tính bằng code — Ai: Claude — Bằng chứng: `bao_cao/so_lieu/bang_mo_ta_du_lieu.md`
- [ ] **B** Tổng hợp và khuyến nghị cho người mua (mục 5.3) — Ai: TV1 + Claude — Bằng chứng: `bao_cao/noi_dung/muc5_3_khuyen_nghi.md`
- [ ] **D** Hình quy trình tự vẽ — Ai: TV3 + Claude — Bằng chứng: `bao_cao/hinh/hinh_00_quy_trinh.png`
- [ ] **E1** Mục 1 Giới thiệu (2 đoạn, có cam kết) — Bằng chứng: `bao_cao/noi_dung/muc1_gioi_thieu.md`
- [ ] **E2** Mục 2 Mô tả bộ dữ liệu (cách thu thập + bảng 16 cột) — Bằng chứng: `bao_cao/noi_dung/muc2_mo_ta_du_lieu.md`
- [ ] **E3** Mục 3 Phương pháp phân tích (hình quy trình, khung mô hình) — Bằng chứng: `bao_cao/noi_dung/muc3_phuong_phap.md`
- [ ] **E4** Mục 4 Phân tích thăm dò — Bằng chứng: `bao_cao/noi_dung/muc4_tham_do.md`
- [ ] **E5** Mục 5 Kết quả phân tích (kiểm định, mô hình, dashboard) — Bằng chứng: `bao_cao/noi_dung/muc5_ket_qua.md`
- [ ] **E6** Mục 6 Kết luận + tài liệu tham khảo + phụ lục phân công — Bằng chứng: `bao_cao/noi_dung/muc6_ket_luan.md`
- [ ] **E7** Rà số: mọi con số trong bản nháp đều có trong output notebook — Ai: cả nhóm

## J–K. Dashboard Power BI
- [ ] **J1** Script xuất dữ liệu Star Schema + kiểm tra khóa — Ai: Claude — Bằng chứng: `src/xuat_power_bi.py`, `dashboard/du_lieu/Fact_SanPham.csv`
- [ ] **J2** Bảng số đúng để đối chiếu với Power BI — Ai: Claude — Bằng chứng: `dashboard/doi_chieu_so_lieu.csv`
- [ ] **J3** File thiết kế: mục tiêu từng trang, bố cục, màu, công thức DAX, hướng dẫn dựng — Ai: Claude — Bằng chứng: `dashboard/THIET_KE_DASHBOARD.md`
- [ ] **K1** Dựng trang 1 "Thị trường" — Ai: TV3
- [ ] **K2** Dựng trang 2 "Yếu tố đi cùng giá và lượt bán" — Ai: TV3
- [ ] **K3** Dựng trang 3 "Giá này có hợp lý không?" — Ai: TV3 — Bằng chứng: `dashboard/*.pbix`
- [ ] **K4** Ghi kết quả đối chiếu số Power BI so với Python — Ai: TV3 — Bằng chứng: `dashboard/ket_qua_doi_chieu.csv`
- [ ] **K5** Chụp ảnh 3 trang cho báo cáo và slide — Ai: TV3 — Bằng chứng: `bao_cao/hinh/dashboard_trang*.png`

## L–M. Workbook Excel
- [ ] **L1** Thêm `luu_bang` vào notebook 01, 03, 05 và chạy lại — Ai: Claude — Bằng chứng: `bao_cao/bang/*.csv`
- [ ] **L2** Script ghép 13 sheet — Ai: Claude — Bằng chứng: `tools/tao_workbook.py`, `bao_cao/Workbook_DS111_Lazada.xlsx`
- [ ] **M** Rà nội dung từng sheet, viết sheet 00 mục lục — Ai: TV1, TV2

## F–H. Sản phẩm nộp
- [ ] **F1** Đổ nội dung vào đúng file template của thầy (giữ style) — Ai: Claude — Bằng chứng: `bao_cao/*_Bao_cao.docx`
- [ ] **F2** Kiểm tra 5–10 trang, không có code trong thân bài, tài liệu tham khảo đúng style — Ai: cả nhóm
- [ ] **F3** Xuất PDF — Bằng chứng: `bao_cao/*_Bao_cao.pdf`
- [ ] **G** Slide (khoảng 15 slide, 10 phút) — Ai: TV3 — Bằng chứng: `bao_cao/*_Slide.pptx`
- [ ] **H** File hỏi–đáp vấn đáp (mỗi người khoảng 10 câu, có câu về dashboard và workbook) — Ai: cả nhóm — Bằng chứng: `docs/hoi_dap_van_dap.md`

## Trước ngày nộp
- [ ] **N1** Chạy lại toàn bộ notebook, `python tools/kiem_tra_tien_do.py` báo "không có vấn đề" — Ai: cả nhóm
- [ ] **N2** Cập nhật README (số liệu, cấu trúc thư mục có `dashboard/`, `bao_cao/`) — Ai: Claude
- [ ] **N3** Merge nhánh lên `main` — Ai: cả nhóm
- [ ] **N4** Tên file bắt đầu bằng tên nhóm, không nén, data > 50 MB thì để link Drive — Ai: cả nhóm
- [ ] **N5** Tập demo 5 phút trên 1 laptop: mở sẵn báo cáo, slide, code (chế độ sáng), dashboard — Ai: cả nhóm

## Tùy chọn (chỉ làm nếu còn thời gian)
- [ ] **I1** Sai số trung vị % theo nhóm giá và nhóm thương hiệu trên test — Ai: TV2
- [ ] **I2** Hiệu chỉnh Bonferroni cho 10 ANOVA, khoảng tin cậy cho các hệ số tương quan chính — Ai: TV1
