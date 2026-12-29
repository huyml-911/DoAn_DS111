# Checklist Phát Triển Paper Khoa Học – Từ Đồ Án DS111 (Nhóm 30)

Khởi tạo: **28/12/2026** (sau buổi bảo vệ đồ án môn DS111 ngày 24/12/2026).
Nhánh làm việc: **`phat-trien-paper`** (tách từ `origin/main` `6b5fd65`, bảo toàn nguyên vẹn các nhánh nộp bài `main`, `NỘP`, `FINAL`).

## Bối cảnh & Yêu cầu của Giảng viên
Nhóm đã hoàn thành báo cáo đồ án môn học DS111 và được thầy đề xuất phát triển thành bài báo khoa học (paper). Để đủ điều kiện triển khai bản thảo paper, nhóm cần hoàn thiện **5 hạng mục nâng cấp cốt lõi** dưới đây, tuân thủ tuyệt đối quy tắc **không bịa số** (mọi số liệu lấy từ code chạy thực tế trên bộ dữ liệu chuẩn).

**Cập nhật 29/12/2026:** dấu `[x]` nghĩa là **máy đã làm xong bản nháp và chạy kiểm tra**, chưa phải người trong nhóm đã duyệt. Việc duyệt theo người ở mục "Hạng mục P6" cuối file và `paper/KE_HOACH_PHAN_CONG_PAPER.md`.

---

## Hạng mục P1. Chuẩn thiết kế Diagram & Chuẩn màu đăng Paper
- [x] **P1.1** Tổng hợp tài liệu quy chuẩn thiết kế Diagram học thuật (IEEE / Springer / Elsevier / Nature Methods: bố cục phân tầng swimlane, quy ước hình khối dữ liệu vs xử lý, typography, xuất vector PDF/SVG + PNG ≥ 300 DPI) — Bằng chứng: `paper/CHUAN_DIAGRAM_VA_MAU_PAPER.md`
- [x] **P1.2** Xây dựng module Python dùng chung cho chuẩn màu công bố khoa học (bảng màu **Okabe–Ito** colorblind-safe, **Viridis/Cividis** & **ColorBrewer RdBu_r**, hỗ trợ in đen trắng grayscale-safe với hatch/marker/linestyle) — Bằng chứng: `src/academic_style.py`
- [x] **P1.3** Sinh hình kiểm chứng bảng màu gốc đối chiếu bản mô phỏng mù màu (Deuteranopia/Protanopia) và bản in đen trắng (Grayscale luminance proof) — Bằng chứng: `paper/hinh/fig_00_color_palette_grayscale_check.pdf`, `paper/hinh/fig_00_color_palette_grayscale_check.png`

## Hạng mục P2. Mô tả lại Quy trình Thu thập Dữ liệu & Phương pháp theo Diagram Học thuật
- [x] **P2.1** Thiết kế và lập trình **Diagram học thuật về Quy trình Thu thập, Đối chiếu & Phễu Sàng lọc Dữ liệu** (2 đợt cào Lazada, cơ chế chống bot có đạo đức 8–20s + dừng khi gặp CAPTCHA, cào bù timeout & đối chiếu JSON–DOM 788/1106, sơ đồ dòng kiểu PRISMA $1550 \times 80 \to 1498 \times 66 \to 1498 \times 42$; bản tiếng Việt + tiếng Anh) — Bằng chứng: `tools/ve_diagram_thu_thap_hoc_thuat.py`, `paper/hinh/fig_01_data_collection_pipeline_vi.pdf`, `paper/hinh/fig_01_data_collection_pipeline_en.pdf`
- [x] **P2.2** Thiết kế lại **Diagram Khung Phương pháp Nghiên cứu & Đánh giá Chống rò rỉ** theo phong cách học thuật thay cho `hinh_00_quy_trinh.png` cũ (bản tiếng Việt + tiếng Anh) — Bằng chứng: `tools/ve_diagram_phuong_phap_hoc_thuat.py`, `paper/hinh/fig_02_methodology_framework_vi.pdf`, `paper/hinh/fig_02_methodology_framework_en.pdf`
- [x] **P2.3** Viết lại mục Mô tả Quy trình Thu thập & Tiền xử lý Dữ liệu theo văn phong bài báo khoa học, khớp từng con số trên Diagram — Bằng chứng: `paper/MUC_THU_THAP_DU_LIEU_HOC_THUAT.md`

## Hạng mục P3. Trình bày các Mô hình trên Thang $R^2$ Thống nhất & Bổ sung Hyperparameter Tuning
- [x] **P3.1** Xây dựng pipeline thực nghiệm mở rộng và tinh chỉnh siêu tham số (**Hyperparameter Tuning**) không rò rỉ cho đầy đủ các họ mô hình trên cùng 21 biến M2c (so cùng M0, M1, M2 28 biến):
  - Mô hình tuyến tính & điều chuẩn: **OLS M2c**, **Ridge ($L_2$)**, **Lasso ($L_1$)**, **ElasticNet ($L_1+L_2$)**
  - Mô hình cây & tổ hợp: **Decision Tree (tuned)**, **Random Forest (tuned)**, **Extra Trees (tuned)**, **Gradient Boosting (tuned)**, **HistGradientBoosting (tuned)**
  - Mô hình phi tuyến hạt nhân: **SVR (RBF tuned)**
  - *Yêu cầu chống rò rỉ cấp độ paper:* Tách biệt hoàn toàn việc chọn siêu tham số bên trong `tap == 'train'` ($n=1198$) và bên trong `tap_shop == 'train'` ($n=1191$, 0 shop trùng với test) — khắc phục triệt để hạn chế chọn tham số chung đã ghi chú ở notebook 06.
  — Bằng chứng: `tools/tuning_va_so_sanh_r2_paper.py`, `paper/bang/bang_tuning_sieu_tham_so.csv`, `paper/bang/bang_so_sanh_mo_hinh_r2.csv`
- [x] **P3.2** Biểu đồ so sánh toàn bộ mô hình trên **thang $R^2$ thống nhất** (Random CV, Group-by-Shop CV kèm thanh sai số SD, Test `tap`, Test shop mới `tap_shop`) theo chuẩn màu Okabe–Ito & grayscale-safe — Bằng chứng: `paper/hinh/fig_03_unified_r2_comparison_bo_phi_ship_vi.pdf` (20 biến, chính), `paper/hinh/fig_03_unified_r2_comparison_vi.pdf`
- [x] **P3.3** Biểu đồ đường cong nhạy siêu tham số (Hyperparameter Tuning Curves: ảnh hưởng của hệ số điều chuẩn $\alpha$, độ sâu cây, tốc độ học, số cây lên $R^2$ train vs Group-CV) — Bằng chứng: `paper/hinh/fig_04_hyperparameter_tuning_curves_bo_phi_ship_vi.pdf` (20 biến, chính), `paper/hinh/fig_04_hyperparameter_tuning_curves_vi.pdf`

## Hạng mục P4. Minh bạch hóa Kết quả & Giải thích Tường minh Biến Đưa vào Mô hình
- [x] **P4.1** Xuất bảng truy xuất nguồn gốc & sàng lọc biến đầy đủ ($80\text{ cột thô} \to 66\text{ cột sạch} \to 28\text{ biến ABT} + 16\text{ biến loại có kiểm chứng} \to 21\text{ biến M2c} \to 30\text{ cột ma trận thiết kế}$) — Bằng chứng: `tools/minh_bach_bien_va_ket_qua_paper.py`, `paper/bang/bang_dong_chay_bien_80_66_28_21.csv`
- [x] **P4.2** Xuất bảng giải thích học thuật chi tiết cho 21 biến đưa vào mô hình (đơn vị, biến đổi toán học, tỉ lệ khuyết, giá trị trung vị học từ train, vai trò cờ khuyết `has_*`, nhóm tham chiếu one-hot, VIF, đối chiếu minh bạch hệ số $\beta$ & % thay đổi giá HC3 trên `tap_train` $n=1198$, `tap_shop_train` $n=1191$ và toàn bộ $n=1498$, thứ hạng quan trọng đồng thuận giữa các mô hình) — Bằng chứng: `paper/bang/bang_giai_thich_20_bien_bo_phi_ship.csv` (chính), `paper/bang/bang_giai_thich_21_bien_m2c.csv` (đối chiếu)
- [x] **P4.3** Xuất bảng minh bạch sai số & kiểm tra độ vững theo phân khúc giá (4 tứ phân vị), nhóm thương hiệu, đợt thu thập (Đợt 1 vs Đợt 2) và phép thử loại ngoại lai / shop lớn — Bằng chứng: `paper/bang/bang_minh_bach_sai_so_phan_khuc_bo_phi_ship.csv` (chính), `paper/bang/bang_minh_bach_sai_so_phan_khuc.csv`
- [x] **P4.4** Vẽ lại Forest Plot hệ số OLS M2c (HC3 95% CI + VIF) và Biểu đồ đồng thuận độ quan trọng biến + phân rã sai số theo chuẩn màu bài báo — Bằng chứng: `paper/hinh/fig_05_ols_hc3_forest_plot_academic_bo_phi_ship_vi.pdf`, `paper/hinh/fig_06_feature_importance_and_error_audit_bo_phi_ship_vi.pdf`
- [x] **P4.5** Tài liệu giải thích minh bạch biến & kết quả mô hình (văn phong học thuật) — Bằng chứng: `paper/MINH_BACH_BIEN_VA_KET_QUA.md`

## Hạng mục P5. Notebook Tái lập & Báo cáo Tổng hợp Nâng cấp Paper
- [x] **P5.1** Notebook thực thi trọn gói `notebooks/09_paper_tuning_r2_minh_bach.ipynb` chạy bằng Python 3.13 từ đầu đến cuối với 0 ô lỗi — Bằng chứng: `notebooks/09_paper_tuning_r2_minh_bach.ipynb`
- [x] **P5.2** Tài liệu tổng hợp toàn bộ kết quả nâng cấp để nhóm báo cáo lại với thầy xin duyệt viết paper — Bằng chứng: `paper/BAO_CAO_NANG_CAP_PAPER.md`
- [x] **P5.3** Tổng quan nghiên cứu, đề cương, nơi nộp — Bằng chứng: `paper/TONG_QUAN_VA_NOI_NOP.md`, `paper/DE_CUONG_PAPER.md`, `paper/references.bib`

## Hạng mục P6. Người duyệt và quyết định (chưa làm)
- [ ] **P6.1** Lê Minh Huy: H1–H5
- [ ] **P6.2** Trí Phan: P1–P5
- [ ] **P6.3** Trí Đào: D1–D6
- [ ] **P6.4** Thầy trả lời về quyền dùng dữ liệu Lazada
- [x] **P6.5** Chốt bộ biến chính: 20 biến (bỏ phí ship), 21 biến để đối chiếu. Trưởng nhóm quyết định 29/12/2026; còn phải báo Huy và Trí Phan
- [x] **P6.6** Ba phân tích bổ sung: khoảng tin cậy của khoảng chênh, phép thử cơ chế, bỏ shop lớn nhất (máy làm, chờ Trí Phan duyệt) — Bằng chứng: `paper/PHAN_TICH_BO_SUNG.md`, `tools/phan_tich_bo_sung_paper.py`, `paper/hinh/fig_07_seller_leakage_gap_vi.pdf`
- [x] **P6.7** Khung bản thảo paper (máy viết, từng người phải viết lại phần mình) — Bằng chứng: `paper/BAN_THAO_PAPER.md`
- [ ] **P6.8** Khóa nội dung 10/01, gửi thầy tối 11/01 (hạn của thầy: 12/01/2027)
