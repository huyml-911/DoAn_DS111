# Tiến độ công việc – Đồ án DS111 (tai nghe Bluetooth trên Lazada)

Nhật ký theo ngày, mục mới ở **trên cùng**. Mỗi mục: việc đã làm, kết quả có số liệu (lấy từ output notebook), việc còn lại.
Trạng thái tổng: `PHAN_CONG_CONG_VIEC.md` mục 1 và `PIPELINE_DO_AN.md` mục 6. Kiểm tra tự động: `python tools/kiem_tra_tien_do.py`.

---

## 29/12/2026 – Bổ sung theo góp ý của thầy: diagram, chuẩn màu, R² + tuning, giải thích biến (Trí Đào + Claude)
- Phân công ba người: `paper/KE_HOACH_PHAN_CONG_PAPER.md`. Bản tổng hợp để gửi thầy: `paper/BAO_CAO_NANG_CAP_PAPER.md` (nháp, chờ người duyệt).
- Vẽ lại fig_00–02 ở khổ in thật; bỏ hai số "tuned" gõ cứng chưa từng chạy trong bản nháp 28/12.
- Nested CV theo shop (25 fold, 30 cấu hình): Extra Trees 0,617, OLS 0,561 với 21 biến; 0,593 và 0,518 khi bỏ phí ship. Có mô hình vượt ngưỡng 0,03 so với OLS nhưng chưa có ý nghĩa sau hiệu chỉnh Holm.
- Phát hiện phí ship làm lộ giá ở shop lớn nhất (278 tin): bỏ biến này, CV theo shop của OLS 0,573 → 0,532.
- Sai trong báo cáo đã nộp: lấy lại 117 trang (không phải 116); đợt 2 dừng 4 lần vì CAPTCHA mà báo cáo chưa nêu.
- Rủi ro: điều khoản hiện hành của Lazada cấm cào tự động và huấn luyện mô hình khi chưa có phép; repo đang công khai dữ liệu thô. Chờ hỏi thầy, không cào thêm.
- Chốt bộ biến chính của paper: **20 biến** (bỏ phí ship), 21 biến để đối chiếu. Vẽ lại hình 5, 6 và bảng giải thích biến cho 20 biến (hậu tố `_bo_phi_ship`); bản 21 biến không đổi. Kết quả 20 biến: 16/28 hệ số có p cụm < 0,05; bốn liên hệ chính giữ dấu; thương hiệu nhỏ không chắc (p cụm 0,019, wild 0,059); sai số trung vị hàng > 455k là 74,9%.
- Hạn của thầy: **12/01/2027**. Lịch từng người ở `paper/KE_HOACH_PHAN_CONG_PAPER.md` mục 2–3 (khóa nội dung 10/01, gửi tối 11/01).
- Khung bản thảo: `paper/BAN_THAO_PAPER.md`. Hình 4 và bảng tuning đã có bản 20 biến.
- Ba phân tích bổ sung (`paper/PHAN_TICH_BO_SUNG.md`): R² ngẫu nhiên cao hơn R² theo shop 0,042 ở OLS và 0,119 ở XGBoost, KTC 95% trên 0 ở cả bảy mô hình, giữ hướng khi bỏ shop lớn nhất.
- Notebook 09 kiểm lại số: 0 ô lỗi. Chưa làm: người trong nhóm duyệt. Chưa commit.

## 28/12/2026 – Cập nhật sau bảo vệ đồ án (24/12) & khởi động giai đoạn phát triển Paper học thuật
- **Tổng kết đồ án môn học DS111 (22–24/12/2026):**
  - Ngày 22/12/2026: Nhóm 30 hoàn tất nộp toàn bộ sản phẩm đồ án lên Moodle và nhánh `FINAL` / `NỘP` (báo cáo Word + PDF 10 trang thân bài, slide trình bày `Nhom30_Slide.pdf`, bộ code + dữ liệu, dashboard Power BI đối chiếu 72/72, workbook Excel mở rộng lên 18 sheet).
  - Ngày 24/12/2026: Nhóm đã trình bày và bảo vệ đồ án môn DS111 trước giảng viên. Trong buổi vấn đáp trực tiếp, nhóm đã bổ sung kiểm chứng nhanh bảng ma trận thiết kế đưa vào mô hình M2c (1.498 dòng × 21 biến gốc → điền 1.318 ô khuyết trong Pipeline → mã hóa one-hot thành 30 cột gồm hệ số chặn).
- **Định hướng mới từ giảng viên – Phát triển thành bài báo khoa học (Paper):**
  - Sau buổi bảo vệ, thầy đánh giá đề tài có tiềm năng phát triển thành **paper khoa học**, nhưng yêu cầu nhóm hoàn thiện 5 hạng mục nâng cấp đạt chuẩn học thuật trước khi viết bản thảo paper chính thức:
    1. **Diagram quy trình thu thập dữ liệu học thuật:** Mô tả lại toàn bộ quy trình thu thập 2 đợt, kiểm soát chống bot/captcha có đạo đức, đối chiếu/cào bù JSON–DOM và phễu sàng lọc dữ liệu (PRISMA-style screening funnel: 1.550 × 80 → 1.498 × 66 → ABT 1.498 × 42) bằng sơ đồ học thuật chuẩn mực.
    2. **Thiết kế Diagram theo phong cách học thuật:** Nghiên cứu và áp dụng chuẩn trình bày hình vẽ của các ấn phẩm khoa học (IEEE / Springer / Elsevier: xuất vector PDF/SVG kèm PNG ≥ 300 DPI, phân vùng giai đoạn rõ ràng, ký hiệu toán học chuẩn, không dùng trang trí tùy hứng).
    3. **Chuẩn hóa hệ màu đăng paper:** Rà soát và chuyển đổi sang bảng màu chuẩn công bố khoa học — thân thiện với người mù màu (Colorblind-safe: Okabe–Ito / Paul Tol / Viridis) và giữ nguyên khả năng phân biệt khi in đen trắng (Grayscale-safe bằng độ sáng, nét đứt/ký hiệu/hatch).
    4. **Thống nhất thang đánh giá $R^2$ & bổ sung Hyperparameter Tuning:** Đưa toàn bộ các họ mô hình (M0 mốc, OLS M2c, Ridge $L_2$, Lasso $L_1$, ElasticNet, Decision Tree, Random Forest, Extra Trees, Gradient Boosting, HistGradientBoosting, SVR) lên chung thang đo $R^2$ (CV ngẫu nhiên, CV theo shop, Test `tap`, Test shop mới `tap_shop`); bổ sung quy trình tinh chỉnh siêu tham số (hyperparameter tuning) bài bản, tách biệt nghiêm ngặt bên trong từng tập train để triệt tiêu hoàn toàn rò rỉ siêu tham số sang `tap_shop`.
    5. **Minh bạch kết quả & giải thích đầy đủ biến đầu vào:** Lập bảng truy xuất dòng chảy biến từ 80 cột thô → 66 cột sạch → 28 biến ứng viên (kèm bằng chứng thống kê loại 16 biến) → 21 biến M2c → 30 tham số thiết kế; giải thích rõ bản chất từng biến, cơ chế điền khuyết + cờ `has_*`, VIF, đối chiếu minh bạch hệ số trên `tap_train` ($n=1.198$), `tap_shop_train` ($n=1.191$) và toàn mẫu ($n=1.498$), cùng phân rã sai số theo phân khúc giá/đợt thu thập.
- **Tổ chức triển khai:** Tạo nhánh phát triển riêng `phat-trien-paper` (giữ nguyên các nhánh nộp môn học `main`, `NỘP`, `FINAL`), theo dõi chi tiết tại `CHECKLIST_PAPER.md` và thư mục `paper/`.

## 21/12/2026 (tối) – Sửa tiêu đề hình "19 biến", đưa notebook 08 về main (Trí Đào + Claude)
- Notebook 06 (ô vẽ hình so sánh 3 mô hình): tiêu đề gõ cứng "cùng 19 biến" (còn sót từ bản 19 biến cũ) → "cùng 21 biến". Chạy lại notebook 06 trên main: 0 ô lỗi, mọi output chữ giống hệt (chỉ khác thời gian thử tham số 49 → 60 giây), CV 0,624/0,573, 0,603/0,430, 0,714/0,597 không đổi. Xuất lại `bao_cao/hinh/hinh_12_so_sanh_3_mo_hinh_cv.png`.
- Báo cáo: thay ảnh Hình 11 trong `bao_cao/Nhom30_Bao_cao.docx` bằng hình mới (cùng kích thước, chỉ thay ảnh nhúng), xuất lại PDF; thân bài vẫn 10 trang.
- Nhánh `NỘP`: sửa cùng dòng trong `Nhom30_DS111/CODE/notebooks/06_so_sanh_mo_hinh.ipynb`, chạy lại bước 1, 4, 6 của `chay_toan_bo.py` (156 giây, không lỗi, số không đổi), xuất lại hình 12 (worktree `DoAn_DS111_NOP`, nhánh local `NOP-local`).
- Notebook 08 (demo dự đoán giá tin mới, của Huy trên nhánh `Huy`): thử trên bản tách từ main – chạy không cần sửa, 0 ô lỗi, `data/tin_moi/ket_qua_tin_moi.csv` ra giống hệt bản của Huy (10/10 tin, sai số trung vị 46,3%). Mang sang main 4 file: notebook 08, `tools/du_doan_tin_moi.py`, `data/tin_moi/tin_moi_raw.json`, `data/tin_moi/ket_qua_tin_moi.csv`. README thêm bước 6 (notebook 07) và 7 (notebook 08).
- Còn lại: Huy public repo + đặt nhánh mặc định `NỘP`; slide (để sau).

## 21/12/2026 – Thêm link dataset và code vào báo cáo, xuất PDF (Trí Đào + Claude)
- Lý do: nhóm khác thuyết trình trước bị thầy trừ điểm vì báo cáo không gắn link dataset và gắn link không truy cập được. Template ghi: không làm rõ thông tin bộ dữ liệu thì bị trừ điểm.
- Báo cáo (`bao_cao/Nhom30_Bao_cao.docx`, sửa trên bản Huy đã thêm trích dẫn): đoạn cam kết ở Giới thiệu ghi bộ dữ liệu chia sẻ công khai tại [2], code tại [3]; câu đầu Mô tả bộ dữ liệu thêm "(tải về tại [2])"; TLTK thêm [2] link Google Drive bộ dữ liệu, [3] link GitHub, các mục pandas, scikit-learn, slide môn học, SciPy, statsmodels dời thành [4]–[8]; ba link trong TLTK bấm được. Thân bài vẫn đúng 10 trang (Trang 1–10), tổng 14 trang.
- Kiểm link: Drive mở được khi không đăng nhập (HTTP 200), tải ẩn danh 3 file csv đúng kích thước (2.564.446 / 9.968 / 855.736 byte). GitHub: lúc kiểm repo còn riêng tư (404) – **Huy phải chuyển repo sang Public** rồi mở lại bằng tab ẩn danh.
- Nhánh `NỘP` của Huy (1 commit, 20/12 23:28): chạy lại `chay_toan_bo.py` từ dữ liệu thô trên bản chép, 8 bước, 299 giây, không lỗi; mọi bảng kết quả giống hệt bản commit và `main`.
- Xuất `bao_cao/Nhom30_Bao_cao.pdf` từ bản Word (F3).
- Còn lại: Huy public repo (nên đặt nhánh mặc định là `NỘP` để thầy bấm link thấy đúng gói nộp); tiêu đề hình "19 biến" (đúng là 21) ở notebook 06; slide 12 tiêu đề đè tên trường; câu cam kết AI ở slide 4.

## 18/12/2026 (tối) – Làm lại slide theo phong cách slide UIT (Trí Đào + Claude)
- Theo bộ slide mẫu của Trí Đào (môn CS114, PDF xuất từ PowerPoint): lấy logo UIT (bìa 20 năm, logo xanh góc phải, logo trắng cho slide chuyển mục) và mã màu từ chính file mẫu (#1755A6, #F26828, #0E2F63) → `slides/logo/`.
- Viết lại `slides/Nhom30_Slide_demo.tex` không dùng metropolis: bìa (nhãn cam "BÁO CÁO ĐỒ ÁN · NHÓM 30", tên đề tài xanh in hoa, 3 sinh viên, dải xanh "TP. Hồ Chí Minh, 12/2026 | DS111 · DS111.R11"), slide nội dung (viền xanh trên, tên trường + logo góc phải, nhãn cam mục · người trình bày, tiêu đề xanh in hoa + gạch cam, chân trang 3 khối có số trang), 7 slide chuyển mục nền xanh "01–07", ô nhấn nền xanh nhạt, con số lớn kiểu thẻ, slide "CẢM ƠN THẦY VÀ CÁC BẠN ĐÃ LẮNG NGHE!", 2 slide dự phòng. Font Calibri/Carlito, công thức Cambria Math. Nội dung giữ nguyên số đã kiểm.
- 26 trang; xem từng slide, sửa: danh sách sinh viên chạm vạch cam, tiêu đề đè tên trường (thu hẹp vùng tiêu đề, rút gọn tiêu đề), số lớn dùng font toán. Rà số: mọi số đều có trong output.

## 18/12/2026 (sau) – Rà lại bản Word theo đúng mẫu của thầy (Trí Đào + Claude)
- Trích toàn bộ chữ trong template, so từng yêu cầu. Đã đúng: bìa, header/footer (tên viết tắt như mẫu gợi ý), Heading 1/2 đúng tên mục, style BT/- G1/TLTK, thân bài 5–10 trang (10), không cảm ơn/tóm tắt/mục lục/code, tên file `Nhom30_Bao_cao.docx`, cam kết dữ liệu + AI ở đoạn 2 Giới thiệu, mô tả cột + các bước thu thập, hình quy trình tự vẽ, phụ lục phân công.
- Sửa 6 chỗ lệch mẫu: (1) chú thích hình → style BT, căn giữa, nghiêng như "Hình 1. Quy trình PTDL" của mẫu; (2) chú thích bảng chuyển xuống **dưới bảng**, BT căn giữa nghiêng như "Bảng 1. Mô tả bộ dữ liệu…" của mẫu; (3) bỏ style tự tạo "Bang", chữ trong bảng dùng BT (cỡ 11, giãn đơn, căn trái) → file không còn style nào ngoài template; (4) bảng phụ lục phân công về đúng 3 cột STT | Thành viên | Nhiệm vụ; (5) TLTK [1] theo mẫu "Tên tiêu đề. Link: … (Ngày truy cập)", [6] thêm nơi ban hành và năm; (6) rút đoạn Giới thiệu cho gần "10 dòng/nửa trang".
- Tạo lại `bao_cao/Nhom30_Bao_cao.docx`: thân bài vẫn 10 trang (Trang 1–10), 13 trang tổng. Rà số bản gọn: mọi số có trong output; không còn chữ mẫu của template.

## 18/12/2026 – Bản Word chính thức (F1) (Trí Đào + Claude)
- `tools/tao_bao_cao_word.py` (mới): gộp bản gọn → tách 4 phần (thân bài, TLTK, phụ lục phân công, phụ lục bảng) → pandoc (reference-doc = template, chép ra `_template.docx` vì pandoc không đọc được đường dẫn có dấu) → `tools/ghep_bao_cao_word.ps1` (mới, Word COM): chép đúng file template, điền bìa (tên đề tài in hoa 3 dòng, Nhóm 30 – Lớp DS111.R11, bảng 3 thành viên KHMT, "TP. HỒ CHÍ MINH – 12/2026"), xóa dòng "Chú ý: mẫu rút gọn", đổi header IE313 → DS111, footer "Đào X.M. Trí – Phan M. Trí – Lê M. Huy" + số trang, thay nội dung section 2 (thân bài, bắt đầu trang mới, đánh số từ 1) và section 3 (TLTK, phụ lục phân công, phụ lục bảng), định dạng bảng, giữ tiêu đề/chú thích bảng đi cùng bảng.
- Kết quả `bao_cao/Nhom30_Bao_cao.docx`: 13 trang = bìa + **thân bài 10 trang** (Trang 1–10, Kết luận ở trang 10) + TLTK và 2 phụ lục (3 trang). Xem từng trang bằng PDF: sửa 2 lỗi lần đầu (thay nhầm dòng "ĐẠI HỌC QUỐC GIA TP. HỒ CHÍ MINH"; thân bài chạy lên trang bìa vì section 2 không bắt đầu trang mới). Rà số trên văn bản Word: mọi số đều có trong output; không còn chữ mẫu của template.
- Huy, Trí Phan chưa push góp ý bản gọn (hạn 17/12). Sửa bản gọn thì chạy lại script để ra bản Word mới.

## 16/12/2026 (khuya) – Slide bản demo bằng LaTeX Beamer (Trí Đào + Claude)
- `slides/Nhom30_Slide_demo.tex` → `.pdf`: 17 slide chính + 2 dự phòng, 16:9, theme metropolis, font TeX Gyre Heros; theo dàn ý `docs/KE_HOACH_BAO_CAO_SLIDE.md` mục 4 (bìa, nội dung, giới thiệu + cam kết, 2 slide dữ liệu, quy trình, 2 slide thăm dò, tương quan, ANOVA 1 và 2 yếu tố, khung OOP + chống rò rỉ, hệ số OLS, so sánh mô hình, dashboard, kết luận – khuyến nghị – hạn chế, DEMO, hỏi – đáp; dự phòng: bảng 10 ANOVA, sai số theo nhóm giá). Nhãn người trình bày ở góc phải mỗi slide.
- Biên dịch bằng `xelatex` 2 lần (latexmk lỗi vì đường dẫn có "Đồ án"); xem từng slide ở 80 dpi, sửa tràn khung cam kết, sơ đồ OOP chồng chữ, tiêu đề dài. Rà số tự động: mọi số trên slide đều có trong output.
- `.gitignore`: thêm ngoại lệ `!slides/*.pdf` (repo đang bỏ qua `*.pdf`) và bỏ file phụ LaTeX.
- Còn lại cho G: Huy, Trí Phan góp ý slide phần mình (trước 19/12); Huy gộp, chốt; 20/12 tập lần 1.

## 16/12/2026 (sau) – Nâng bản gọn lên sát 10 trang (Trí Đào + Claude)
- Trí Đào muốn dùng tối đa 10 trang. Xem repo tham khảo: không có commit mới từ 12/12, vẫn chỉ có bản nháp Markdown theo chương, chưa có Word – không có mẫu để so; bám template của thầy.
- Bổ sung vào bản gọn: bảng đủ 16 cột đưa lại vào mục 2 (template cho phép 1–2 trang mô tả cột; bỏ Bảng PL1, bảng ANOVA thành Bảng PL1), thêm bước lấy lại danh sách đợt 2 và ghi chú khuyết; mục 4 thêm hình 02 (tập trung doanh số), hình 03 (giá – lượt bán) và đoạn độ vững + hạn chế; mục 5 thêm hình 09 (tương tác ANOVA hai yếu tố), kiểm tra độ nhạy + Nested CV, hình 11 (giá thật – dự đoán, kéo giá về giữa, mốc 93,5%), hình 12 (CV ngẫu nhiên vs theo shop), khuyến nghị dạng 5 gạch đầu dòng.
- Word đếm: **thân bài kết thúc trang 10, cách mép trên 24,4 cm** (3.4xx chữ, 12 hình, 2 bảng); TLTK bắt đầu trang 10, tổng 11 trang. Đã thử thêm hình 11 cỡ 13 cm thì tràn sang trang 11, nên dùng 10,5 cm. Rà số tự động 7 file: mọi số đều có trong output.
- Lưu ý: thân bài đã sát giới hạn; nếu ai thêm chữ thì bỏ hình 11 (giá thật – dự đoán) để lấy chỗ.

## 16/12/2026 – Rút gọn báo cáo xuống 7 trang (Trí Đào + Claude)
- Trí Đào chọn: Claude rút gọn toàn bộ. Bản gọn ở `bao_cao/noi_dung_gon/` (7 file: mục 1–6 + `phu_luc_bang.md`); bản dài `bao_cao/noi_dung/` giữ nguyên để ôn vấn đáp.
- Thân bài 7.156 → 2.701 chữ; 13 → 7 hình (giữ quy trình, thương hiệu, điểm sao, heatmap 3 hệ số, 10 ANOVA, hệ số OLS, dashboard; bỏ hình 01, 02, 03, 09, 11, 12, số liệu các hình bỏ vẫn giữ trong lời); bảng 16 cột và bảng 10 ANOVA chuyển xuống phụ lục (Bảng PL1, PL2), thân bài giữ bảng 8 cột chính và bảng so sánh 4 mô hình.
- Word đếm (bản đổ thử `bao_cao/nhap/bao_cao_gon_nhap.docx`): **thân bài trang 1–7** (Kết luận ở trang 7), TLTK và phụ lục trang 8–10. Rà số tự động 7 file: mọi số đều có trong output.
- Công cụ: `tools/gop_bao_cao.py --gon` (độ rộng cột bảng theo nội dung, giữ độ rộng hình đặt trong nguồn), `tools/style_template.lua` (bỏ số [n] gõ tay ở TLTK vì style TLTK tự đánh số; chữ trong bảng dùng style riêng), `tools/dinh_dang_docx.ps1` (Word: chữ bảng cỡ 11 giãn đơn, bảng rộng hết khổ có kẻ, ảnh căn giữa).
- Còn lại cho F1: Huy, Trí Phan đọc bản gọn (17/12); ghép trang bìa của template (Nhóm 30, DS111.R11, 3 thành viên KHMT); ra `bao_cao/Nhom30_Bao_cao.docx` ngày 18/12.

## 15/12/2026 (khuya) – Chốt thông tin nhóm, gộp thử báo cáo (Trí Đào + Claude)
- A1 xong: **Nhóm 30**, lớp **DS111.R11**, ngành **KHMT**; điền vào `docs/hop_nhom_14_12.md`, README, phụ lục mục 6. M xong: Huy rà đủ 13 sheet workbook (Trí Đào xác nhận).
- `tools/gop_bao_cao.py` (mới): gộp 8 file `bao_cao/noi_dung/` theo thứ tự template → `bao_cao/nhap/bao_cao_gop.md` (bỏ ghi chú biên tập, bỏ số heading để Word tự đánh, đánh số lại 13 hình và 3 bảng liên tục). `tools/style_template.lua` (mới): lọc pandoc gán style BT, - G1, + G2, TLTK của template. Đổ thử bằng pandoc với `--reference-doc` là template → `bao_cao/nhap/bao_cao_gop_nhap.docx` (không cần cài python-docx).
- Word đếm trang: **thân bài khoảng 24 trang** (Giới thiệu + Mô tả dữ liệu trang 1–5, Phương pháp 6, Thăm dò 7–10, Kết quả 11–23, Kết luận 24), trong khi template chỉ cho **5–10 trang**. Thân bài 7.156 chữ, 13 hình rộng 15 cm, 3 bảng. Cần rút gọn khoảng 60% trước khi làm bản Word chính thức (F1).

## 15/12/2026 (20:15 trở đi) – Trí Phan đẩy mục 3, mục 6 lên main (Trí Phan + Claude)
- Commit `ca154d3` (Trí Phan, tải lên qua web): thay file `docs/tri_phan_zip_15_12/Trich_xuat_ANOVA_MoHinh_KhuyenNghi.md`, thêm Phương pháp, Kết luận, tài liệu tham khảo, phụ lục phân công. Toàn bộ số vẫn theo dữ liệu cũ 1499 dòng (19 biến, R² 0,551 / 0,523, sai số 37,5%; 6 tiêu chí: Đầy đủ 84,4%, Chính xác 94,2%); phần 5.1–5.3 giữ số cũ (bản đã sửa ở `muc5_ket_qua.md` vẫn là bản dùng).
- Claude tạo `bao_cao/noi_dung/muc3_phuong_phap.md` và `muc6_ket_luan.md`: thay số theo 1498 dòng (6 tiêu chí: Đầy đủ 82,6 → 85,6%, Chính xác 93,8 → 95,8%, Kịp thời 60,7%; ABT 1498 × 42; M2c 21 biến; `tap` 1198/300, KS p = 0,82; `tap_shop` 1191/307, KS p = 0,65; shop lớn 18,6%; ρ giá gốc 0,944), kiểm từng ý với code (`src/mo_hinh_gia.py`: 4 lớp + `MoHinhGia` trừu tượng + `KiemChungHopDen`; nhật ký 17 dòng; nạp lại lệch 0 đồng). Mục 6: sửa câu "OLS cân bằng tốt nhất" theo kết quả mới; phụ lục phân công thay các ô "[Thành viên 1–3]" (ghi sai việc) bằng phân công thật; thêm tham khảo pandas và slide môn học.
- Rà tự động đủ 6 mục: mọi số đều có trong output. Tick E3, E6, E7. Còn thiếu số nhóm, ngành.

## 15/12/2026 (tối) – Chạy nhiều agent: N1, N2, H, I1, I2; điền A1; rà số E7 (Trí Đào + Claude)
- **A1:** điền họ tên + MSSV vào `docs/hop_nhom_14_12.md`: Đào Xuân Minh Trí 24521826, Phan Minh Trí 24521843, Lê Minh Huy 24520667. **Còn thiếu số nhóm và ngành.**
- **Giao lại:** H, I1, I2 chuyển từ Trí Phan sang **Trí Đào làm thay Trí Phan** (ghi trong `CHECKLIST.md`). E3, E6: kiểm tra mọi nhánh và bản zip, **Trí Phan chưa làm**.
- **N1:** chạy lại notebook 01–06 trên bản chép (Python 3.13.5, pandas 2.3.2, scikit-learn 1.7.2): 0 ô lỗi; 15 file dữ liệu/bảng khớp bản commit (sai số 1e-9); text output 02–06 không đổi, kể cả Gradient Boosting.
- **N2:** README rà mọi số theo 1498 dòng (không số nào sai), cấu trúc thư mục theo thực tế, cách chạy 5 bước, họ tên + MSSV; bỏ link so sánh repo nhóm khác (A6). `requirements.txt` chưa có `openpyxl` (cần cho `tools/tao_workbook.py`).
- **H:** `docs/hoi_dap/hoi_dap_kiem_dinh_mo_hinh.md` (12 câu kiểm định + mô hình) và file gộp `docs/hoi_dap_van_dap.md` (Phần I 5 câu chung, Phần II chờ Huy, Phần III, Phần IV của Trí Đào). Rà số tự động: mọi số đều có nguồn.
- **I1, I2:** `notebooks/07_bo_sung_sai_so_va_bonferroni.ipynb` (0 ô lỗi; chạy lại M2c ra đúng R² 0,562 / 0,478). I1: sai số trung vị cao nhất ở hai đầu giá (> 455 nghìn: 68,2%; ≤ 124 nghìn: 52,8%; 124–223 nghìn: 30,3%, trên `tap`). I2: Bonferroni và Holm không đổi kết luận nào trong 10 ANOVA; trong 13 khoảng tin cậy tương quan chỉ cặp tổng bán shop – lượt bán chứa 0. Bản nháp `bao_cao/noi_dung/bo_sung_i1_i2.md`.
- **E7:** rà tự động mục 1, 2, 4, 5.1–5.4: mọi số đều có trong output. Còn mục 3, 6.
- **N4:** chưa có file nộp nào (docx, pdf, pptx) nên Huy chưa thể làm; đã ghi vào `docs/nhac_viec_huy_tri_phan.md`.
- Còn lại: Trí Phan – E3 (quá hạn), E6, M sheet 08–11, đọc lại 5.1–5.3 và hỏi–đáp; Huy – đọc lại mục 1, 2, 4, 10 câu hỏi–đáp, slide; cả nhóm – số nhóm, ngành; Claude – F1 ngày 18/12.

## 15/12/2026 – Loại tin Kinera, chạy lại notebook 01–06 (Trí Đào + Claude)
- Quyết định nhóm (CHECKLIST A4–A6): **bỏ** tin Kinera Verdandi 77,2 triệu; **giữ** câu cam kết dùng AI ghi cụ thể (bản Huy viết); **không ghi** việc tham khảo repo nhóm khác.
- Notebook 01 mục B.5: thêm bước `B5-loại tin` (theo `item_id`, có assert). Tập sạch 1498 dòng (đợt 1: 441, đợt 2: 1057), 333 shop, 1382 dòng có lượt bán. Skew giá 8,22 (trước 31,2: một mình tin Kinera gây phần lớn độ lệch); giá trung vị vẫn 223.439 đ.
- Chạy lại 01 → 06: 0 ô lỗi. Cách chia train/test đổi nên số mô hình đổi: M2c 21 biến (giữ thêm `rating_score`, `has_rating`); CV theo shop 0,573; test `tap` R² 0,562, shop mới 0,478 (sai số trung vị 45,7% / 61,3%). Random Forest ngang OLS với shop mới (0,474) → giữ OLS vì dễ giải thích. Gradient Boosting hơn OLS 0,025 ở CV theo shop (< 0,03) → giữ OLS; với shop mới GB kém OLS (0,425). 181 tin "đắt hơn hẳn", 155 "rẻ hơn hẳn".
- Sửa phần chữ cả 6 notebook cho khớp output mới (rà tự động: không còn số cũ ngoài ghi chú lịch sử); README, bảng mô tả 16 cột, dữ liệu dashboard, 3 tiêu đề dashboard, workbook, các bản nháp của Trí Đào, hướng dẫn Trí Phan.
- Chiều 15/12 (đã lên `main`, commit `a23ab8f`):
  - Dashboard Power BI: Refresh trên 1498 dòng, đối chiếu lại **72/72 khớp** (K4); chụp lại 3 ảnh trang, lưu lại `.pbix` (K5).
  - Merge nhánh `huy-muc2-quy-trinh` (mục 1, 2, 4 + hình quy trình của Huy); thay số theo dữ liệu 1498 dòng, bỏ câu tham khảo [2] theo A6. Huy cần pull và đọc lại.
  - `CHECKLIST.md`: ghi E7 đã rà số mục 5.4; nhắc A1 cần trước 18/12.
- Tình trạng cuối ngày (`tools/kiem_tra_tien_do.py`): **25/44 việc xong**, 1 việc quá hạn (**A1** thông tin bìa: số nhóm, họ tên, MSSV, ngành – điền `docs/hop_nhom_14_12.md` mục 1, cần trước 18/12); hạn hôm nay chưa xong: **B** khuyến nghị, **E3** mục 3 (Trí Phan, chưa có commit nào từ 11/12).
- Tối 15/12: Trí Phan gửi qua Zalo bản nháp kiểm định + mô hình + khuyến nghị (1 file md + 6 hình, giữ bản gốc ở `docs/tri_phan_zip_15_12/`). Rà tự động: 35 số chỉ khớp dữ liệu cũ 1499 dòng (η² 0,342; M2c 19 biến; test 0,551 / 0,523; 177 tin đắt), dòng Gradient Boosting không khớp cả notebook cũ. Claude thay toàn bộ số theo 1498 dòng, tách thành `bao_cao/noi_dung/muc5_ket_qua.md` (5.1–5.2) và `muc5_3_khuyen_nghi.md` (5.3), dùng hình mới trong `bao_cao/hinh/`. Sửa hai kết luận đã đổi: (1) lý do giữ OLS không còn là "sai số trung vị % thấp nhất" (shop mới: OLS 61,3%, GB 55,7%, RF 47,5%) mà là GB chỉ hơn 0,025 ở CV theo shop (< 0,03) và OLS có R² shop mới cao nhất (0,478); (2) C.2: ảnh hưởng chính LazMall nay có ý nghĩa (p = 0,020), thương hiệu lớn p = 0,39. Rà lại: mọi số trong 2 file đều có trong output. Tick B, E5 (Trí Phan cần đọc lại).
- Còn lại: Trí Phan – đọc lại 5.1–5.3, E3 mục 3 (quá hạn 15/12), E6 + sheet 08–11 workbook (16/12), 10 câu hỏi–đáp và gộp (H); cả nhóm – A1 trước 18/12, E7 rà số; Claude – đổ nội dung vào template Word 18/12 (F1).

## 13/12/2026 – Phân công GĐ7–GĐ8, chuẩn bị dữ liệu dashboard Power BI (Trí Đào + Claude)
- Phân công 3 người (Trí Đào: dashboard; Huy Lê: báo cáo mục 1, 2, 4 + gộp slide; Trí Phan: mục 3, 5, 6 + khuyến nghị + hỏi–đáp), mỗi người khoảng 10–11 giờ. Ghi ở `CHECKLIST.md` (39 việc, có ô tick) và `PHAN_CONG_CONG_VIEC.md` mục 1b.
- `tools/kiem_tra_tien_do.py` mục 4 đọc `CHECKLIST.md`: đếm việc xong, cảnh báo `!!` khi đã tick mà thiếu file bằng chứng.
- Notebook 01, 03: thêm `luu_bang` ghi 7 bảng ra `bao_cao/bang/` (nhật ký làm sạch, điểm chất lượng, từ điển tập sạch, tương quan 3 hệ số, 10 ANOVA, độ vững). Chạy lại 01 → 06: 0 ô lỗi, tập sạch và ABT không đổi; output 02–06 không đổi. Notebook 01 giữ output cũ, chỉ thêm code, vì bản commit được chạy bằng pandas 3 còn `requirements.txt` ghim 2.3.2 (khác kiểu cột `str`/`object`, thứ tự vài dòng bằng nhau; dữ liệu ra giống hệt).
- `src/xuat_power_bi.py`: Star Schema (Fact 1499 dòng, 8 Dim, 4 bảng Ref), tự kiểm tra khóa, theme màu trùng hình Python, bảng đối chiếu 72 số (`dashboard/doi_chieu_so_lieu.csv`; ví dụ toàn bộ: giá trung vị 223.439, 177 tin đắt hơn hẳn, 155 rẻ hơn hẳn, 44,1% đạt 5 sao).
- `dashboard/THIET_KE_DASHBOARD.md`: hướng dẫn dựng 3 trang từng bước, DAX, cách đối chiếu, câu trả lời "thiết kế theo kỹ thuật nào".
- Còn lại: Trí Đào dựng `.pbix` (K1–K5); workbook (L2); nội dung báo cáo theo phân công.
- Hạn nộp 22/12, thuyết trình 24/12: lịch theo ngày với 3 mốc (17/12 bản nháp đủ + dashboard xong; 20/12 tập thuyết trình lần 1; 22/12 nộp buổi sáng) trong `CHECKLIST.md`. Mỗi việc có `Hạn: dd/mm`; `tools/kiem_tra_tien_do.py` báo "QUÁ HẠN" / "HẠN HÔM NAY".

## 11/12/2026 – README, xuất hình cho báo cáo, sửa mô tả scraper (Trí)
- Làm các việc #1, #2, #3, #5 trong kế hoạch ở `docs/so_sanh_voi_repo_tham_khao.md` (bản so sánh với repo tham khảo cùng môn, chép vào `docs/`).
- `README.md` (mới): đề tài theo góc nhìn người mua, dữ liệu (raw 1550 × 80, sạch 1499 × 66), bảng **câu hỏi Q1–Q9 → chỉ số → notebook/mục → câu trả lời có số**, bảng kết quả chính (η² thương hiệu với giá 0,342; OLS M2c R² test 0,551 / shop mới 0,523), cách chạy, cấu trúc thư mục, phân công (để trống họ tên cho nhóm điền).
- `notebooks/02_eda.ipynb` ô 0: thêm cột "Trả lời ở mục" vào bảng Q1–Q8.
- Xuất 12 hình chính ra `bao_cao/hinh/` (PNG, 200 dpi) bằng hàm `luu_hinh` trong notebook 02 (6 hình), 03 (3), 05 (2), 06 (1). Chạy lại 4 notebook bằng Python 3.13: 0 ô lỗi; output giống hệt bản commit `75feedb` (chỉ khác địa chỉ bộ nhớ, id bảng HTML, ngày tạo công thức, thời gian chạy), nên mọi số trong phần nhận xét giữ nguyên.
- `scraper/README.md`: bảng đầu mô tả file dùng cho phân tích `lazada_tai_nghe_1500.csv` (1550 × 80, 1513 dòng có chi tiết; đợt 1 13/11 444 dòng, đợt 2 19/11 1106 dòng; số dòng theo từ khóa), giữ ghi chú bản đầu 444 × 72.
- `tools/kiem_tra_tien_do.py`: GĐ8 chỉ tính file ở gốc `bao_cao/` (trước đây thư mục `hinh/` làm GĐ8 hiện "xong").
- Còn lại: #4 mục tổng hợp, khuyến nghị cho người mua; báo cáo + slide (GĐ8); dashboard (GĐ7).

## 09/12/2026 – So sánh 3 kiểu mô hình (Trí)
- `notebooks/06_so_sanh_mo_hinh.ipynb`: cùng bảng ABT, cùng 19 biến của M2c, tham số chọn bằng CV theo shop trên train, test chạm một lần.
  - Hồi quy tuyến tính: CV theo shop 0,575; test `tap` 0,551; test shop mới 0,523.
  - Cây quyết định (độ sâu 5): 0,410; 0,570; 0,376 → học thuộc shop.
  - Gradient Boosting (100 cây, tốc độ học 0,05, sâu 3): 0,587; 0,654; 0,576.
  - Boosting hơn hồi quy 0,011 ở CV theo shop, chưa tới ngưỡng 0,03 đặt trước → **giữ hồi quy làm mô hình chính**. Ba mô hình cùng xếp thương hiệu, % shop tích cực, phí ship lên đầu.
- `src/dac_trung.py`: `tao_bo_tien_xu_ly(..., chuan_hoa=False)` cho mô hình cây.
- Còn lại: dashboard (GĐ7), báo cáo + slide (GĐ8), đặt vấn đề (GĐ0).

## 06/12/2026 – Bổ sung notebook 04, script ABT, notebook 05 (Trí)
- Notebook 04: kiểm tra giá trị đáng nghi (A.2), bảng chọn đặc trưng chỉ trên train, `has_rating` thay `has_reviews` (20 dòng có đánh giá nhưng không có điểm sao), cột `tap_shop` (D.2), CV theo shop lặp 10 lần (R² 0,561), thêm `requirements.txt`. Góp ý gửi Huy: `GOP_Y_NOTEBOOK_04.md`.
- `src/tao_abt.py`: tạo bảng ABT bằng một lệnh, có kiểm tra tự động; ra file giống hệt notebook 04.
- Notebook 05 viết lại trên bảng ABT: chọn **M2c** (OLS, 19 biến, phí ship chặn 100 nghìn) bằng CV trên train (R² 0,618, theo shop 0,575); test 0,551 (`tap`), 0,523 (`tap_shop`); sai số trung vị 46,2% / 37,5% giá. Random Forest không hơn OLS với shop mới. Bàn giao ④: `data/clean/ket_qua_du_doan.csv` (177 tin "đắt hơn hẳn", 155 tin "rẻ hơn hẳn").
- Lưu ý: M2c được thêm sau một lần chạy đã có điểm test của M2b (0,550 → 0,551), ghi trong hạn chế của notebook 05.

## 05/12/2026 – Chạy lại notebook 01–03 trên dữ liệu sửa 29/11, notebook 04 (Huy)
- Tập sạch 1499 dòng; lượt bán 0 là thật (407 dòng bán 0, 116 dòng trống); góc nhìn người mua: dùng cả lượt bán, đánh giá, % giảm, chỉ bỏ giá gốc.
- Notebook 04 (chuẩn bị đặc trưng) + `src/dac_trung.py`: 28 đặc trưng, chia train/test 80/20, bảng `data/data_model/lazada_tai_nghe_abt.csv`.

## 27/11/2026 – Làm sạch, EDA, công cụ kiểm tra tiến độ (Trí)
- Chốt bộ mở rộng 1550 dòng (2 đợt 13/11 và 19/11); notebook 01, 02 viết lại; `tools/kiem_tra_tien_do.py`.

## 22–23/11/2026 – Đổi đề tài, đưa dữ liệu Lazada lên repo (cả nhóm)
- Chuyển từ dữ liệu GPU sang tai nghe Bluetooth Lazada; scraper, dữ liệu, notebook 01–03 bản đầu.
