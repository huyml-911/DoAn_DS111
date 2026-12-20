# Kế hoạch làm báo cáo, slide và demo theo template của thầy (GĐ8)

Lập ngày 12/12/2026, lưu ở `docs/KE_HOACH_BAO_CAO_SLIDE.md`. Đầu vào: `Template của thầy/Template_DS111.docx`, `Template của thầy/Slides.pptx`, `NOTE DATASET.txt`, bản so sánh `docs/so_sanh_voi_repo_tham_khao.md` (11/12) và repo tham khảo cập nhật tới commit `a5efc4f` (12/12).

## 1. Repo tham khảo làm thêm gì từ 09/12 đến 12/12

Repo tham khảo có 5 commit mới (`6236d1b..a5efc4f`). Không có sản phẩm mới nào, chỉ:
- sửa số trong các file Markdown (trung vị, tỉ lệ đại lý, đếm `odometer == 1`);
- thêm ảnh Power BI ngày 09/12 và bảng đo tốc độ (Performance Analyzer < 0,24 s);
- chỉnh `src/analysis/figures.py` để hình EDA chạy lại ra giống nhau;
- thêm worklog 09–12/12.

Họ **vẫn chưa có** file DOCX/PDF, PPTX hay `.pbix` trong repo. Báo cáo của họ vẫn là Markdown chia theo người (chương 2, 3, 4). Chương 1 (giới thiệu) và chương kết luận vẫn chưa có.

## 2. Yêu cầu cứng của template (làm sai là bị trừ điểm)

| Yêu cầu | Nguồn | Hậu quả nếu sai |
|---|---|---|
| Dùng đúng file template: style `Heading 1`, `Heading 2`, `BT` (đoạn văn), `G1`, `G2` (gạch đầu dòng), `TLTK` (tài liệu tham khảo) | template, mục "ĐỌC KỸ" | −2 điểm |
| **5 đến 10 trang** cho Giới thiệu + các phần nội dung + Kết luận (không tính bìa, tài liệu tham khảo, phụ lục) | như trên | |
| Không có lời cảm ơn, tóm tắt, mục lục; **không đưa code** vào thân bài (code để phụ lục) | như trên | −0,5 điểm/lần |
| Mục Giới thiệu: khoảng 10 dòng, **2 đoạn văn, không gạch đầu dòng**. Đoạn 2 là **cam kết minh bạch**: dữ liệu tự thu thập ở đâu, có dùng dự án mẫu không, **có dùng AI hỗ trợ không** | mục GIỚI THIỆU | điểm trừ nếu không rõ |
| Mục Mô tả bộ dữ liệu là **bắt buộc**: bảng cột (STT, tên cột, kiểu, phạm vi, giải thích), số dòng/cột, số biến phân loại/số, số khuyết; dữ liệu tự thu thập thì **trình bày các bước thu thập** | mục MÔ TẢ BỘ DỮ LIỆU | |
| Hình quy trình **tự vẽ**, đúng các bước nhóm đã làm (không dùng lại hình mẫu) | mục PHƯƠNG PHÁP | |
| Tài liệu tham khảo đúng style `TLTK`; hạn chế blog, Wikipedia, YouTube | mục TÀI LIỆU THAM KHẢO | −1 điểm |
| Phụ lục phân công: ghi rõ từng nhiệm vụ của mỗi người | mục PHỤ LỤC | |
| Nộp: báo cáo **.docx và .pdf**, code + data, slide; tên file bắt đầu bằng tên nhóm (ví dụ `NhomXX_Bao_cao.docx`); **không nén** | mục "Đồ án môn học gồm" | |
| Thuyết trình **10 phút + demo 5 phút**, một laptop, mở sẵn báo cáo, slide, code (màn hình code để **chế độ sáng**), chạy sẵn sản phẩm | slide 8 + mục cuối template | |
| Slide (không bắt buộc theo mẫu): Giới thiệu 1 slide (viết ý, có cam kết ngắn), Mô tả dữ liệu ≤ 2 slide, Nội dung ≤ 10 slide, Kết quả 1–2 slide (kết quả + hạn chế), Demo, Q&A | `Slides.pptx` | |

Yêu cầu riêng của thầy (`NOTE DATASET.txt`), báo cáo phải chỉ ra được là đã làm:
- 3 hệ số tương quan trên heatmap: **đã có** (notebook 03, hình 07).
- ANOVA một yếu tố tự tách nhóm vào `stats.f_oneway`, cùng ANOVA hai yếu tố: **đã có** (notebook 03, hình 08, 09).
- Mô hình truyền thống giải thích được + hộp đen kiểm chứng: **đã có** (OLS M2c; Random Forest, Gradient Boosting).
- Quản lý công thức/biến, số biến linh hoạt, lưu công thức, lập trình hướng đối tượng: **đã có** (`src/mo_hinh_gia.py`: `BienSo`, `MauCongThuc`, `KhoCongThuc`, lưu JSON).
- Phát hiện khi thăm dò: **đã có** (9 phát hiện, notebook 02 mục 6).
- Dashboard: thầy chỉ hỏi "thiết kế theo kỹ thuật nào" **nếu có**. Template **không bắt buộc** dashboard.

## 3. Dàn ý báo cáo (map đúng heading của template, khoảng 9,5 trang)

| Mục (Heading 1) | Trang | Nội dung | Nguồn số liệu / hình |
|---|---|---|---|
| Bìa | – | tên đề tài (in hoa, ≤ 3 dòng), số nhóm, bảng STT – họ tên – MSSV – ngành, "TP. HỒ CHÍ MINH – 12/2026" | **cần nhóm cung cấp** |
| 1. GIỚI THIỆU | 0,5 | Đoạn 1: đề tài (góc nhìn người mua), cách làm (tự cào → làm sạch → EDA → kiểm định → OLS + hộp đen), kết quả chính (η² thương hiệu 0,342; R² test 0,551 / shop mới 0,523). Đoạn 2: cam kết (tự thu thập tại lazada.vn [1]; nhóm tự phân tích; mức độ dùng AI) | README mục 1, 4 |
| 2. MÔ TẢ BỘ DỮ LIỆU | 2 | 2.1 Thu thập (5 từ khóa, 2 đợt 13/11 và 19/11/2026, Chrome thật, nghỉ 8–20 s, dừng khi gặp captcha, JSON thô làm minh chứng). 2.2 Quy mô (raw 1550 × 80, 1513 dòng có chi tiết → tập sạch 1499 × 66). 2.3 **Bảng khoảng 15 cột cốt lõi** (kiểu, phạm vi tính từ dữ liệu, % khuyết, giải thích). Đủ 80 cột đưa vào phụ lục | `scraper/README.md`, `data/raw/data_dictionary_lazada.csv`, notebook 01 |
| 3. PHƯƠNG PHÁP PHÂN TÍCH | 1,5 | **Hình quy trình tự vẽ** (thu thập → làm sạch, 6 tiêu chí chất lượng → EDA ∥ kiểm định → chốt biến → ABT → OLS chọn bằng CV theo shop → hộp đen kiểm chứng → test một lần → ứng dụng). Khung mô hình hướng đối tượng (4 lớp, lưu JSON). Quy tắc chống rò rỉ (điền khuyết trong Pipeline học từ train; chia theo shop) | `PIPELINE_DO_AN.md`, `src/mo_hinh_gia.py` |
| 4. PHÂN TÍCH THĂM DÒ | 2 | Chọn 4–5 phát hiện mạnh nhất trong Q1–Q8, mỗi phát hiện 1 câu có số. Mỗi hình có số thứ tự và nhận xét | hình 01, 02, 03, 05 (chọn 3–4 hình) |
| 5. KẾT QUẢ PHÂN TÍCH | 2,5 | 5.1 Tương quan và ANOVA (hình 07, 08, 09). 5.2 Mô hình dự đoán giá: hệ số OLS đọc theo %, test, so 3 mô hình (hình 10, 11, 12 + bảng). 5.3 Ứng dụng và **khuyến nghị cho người mua** (177 / 155 tin đáng xem lại; điểm sao khi ít đánh giá…). 5.4 Dashboard Power BI và workbook (nửa trang + 1 ảnh chụp, mục 7–8) | notebook 03, 05, 06; **mục khuyến nghị chưa có** |
| 6. KẾT LUẬN | 0,5 | Khoảng 10 dòng: mục tiêu, phương pháp, kết quả nổi bật, hạn chế chính (liên hệ không phải nhân quả; R² ≈ 0,55; ít mẫu tai nghe chụp tai) | các phần Tổng kết |
| TÀI LIỆU THAM KHẢO | – | Lazada.vn (ngày truy cập), slide Bài 01–05 của môn, tài liệu chính thức scipy / statsmodels / scikit-learn / pandas | |
| PHỤ LỤC PHÂN CÔNG | – | bảng thành viên – nhiệm vụ chi tiết (từ `PHAN_CONG_CONG_VIEC.md`) | **cần họ tên** |
| Phụ lục khác | – | từ điển 80 cột; link GitHub; danh sách notebook 01–06 | |

Giới hạn 10 trang nên chỉ dùng khoảng **8–9 hình** trong 12 hình đã xuất.

## 4. Dàn ý slide (khoảng 15 slide cho 10 phút)

1. Bìa (trường, khoa, số nhóm, tên đề tài, thành viên).
2. Nội dung.
3. Giới thiệu: viết thành ý, có 1 dòng cam kết (tự cào Lazada, có dùng AI hỗ trợ ở mức…).
4. Dữ liệu (1): cách thu thập, 2 đợt, captcha, minh chứng.
5. Dữ liệu (2): quy mô và các cột chính, 1550 → 1499 dòng.
6. Quy trình phân tích (hình tự vẽ).
7. Làm sạch và chất lượng dữ liệu.
8. EDA: giá và lượt bán, doanh số tập trung (hình 01–03).
9. EDA: điểm sao khi ít đánh giá, từ khóa trong tên (hình 05).
10. Tương quan Pearson/Spearman/Kendall (hình 07).
11. ANOVA một và hai yếu tố (hình 08, 09).
12. Mô hình OLS M2c: khung hướng đối tượng, hệ số (hình 10).
13. Đánh giá và so 3 mô hình, hộp đen kiểm chứng (hình 11, 12).
14. Dashboard Power BI: 3 trang, kỹ thuật thiết kế, đối chiếu số (mục 8).
15. Kết quả, khuyến nghị cho người mua, hạn chế.
16. Demo (5 phút). 17. Q&A.

Phân slide theo người phụ trách, để mỗi người tự nói phần của mình.

## 5. Demo 5 phút (đề xuất)

1. Mở `notebooks/05_mo_hinh.ipynb` mục 7: tải lại mô hình từ `Model/ols_M2c_gon_chan_ship_v1.json` và cho thấy dự đoán khớp với mô hình gốc.
2. Dự đoán giá cho 1–2 tin đăng thật, rồi đọc tỉ số giá thật / giá dự đoán (mục 8).
3. Cho thấy `models/kho_cong_thuc.json` và `models/bang_thi_nghiem.csv`, để trả lời yêu cầu "quản lý công thức, lưu công thức".
4. (Nếu có dashboard) mở dashboard.

Có thể thêm một script nhỏ `src/du_doan_mot_tin.py` (nhập thông số một tai nghe, in ra giá dự đoán) để demo nhanh, khỏi cuộn notebook.

## 6. Danh sách việc còn lại

> **Hạn:** nộp tất cả sản phẩm **22/12/2026**, thuyết trình **24/12/2026**. Lịch theo ngày, người làm và hạn từng việc: `CHECKLIST.md` (mục "Lịch đến hạn nộp"); thứ tự trong bảng dưới đã được thay bằng lịch đó.
>
> **Theo dõi tiến độ:** tick từng việc ở `CHECKLIST.md` (thư mục gốc repo). Chạy `python tools/kiem_tra_tien_do.py`, mục 4 sẽ in số việc đã xong và cảnh báo khi ô đã tick mà chưa có file.

| # | Việc | Ai | Ước lượng | Phụ thuộc |
|---|---|---|---|---|
| A | Nhóm gửi: **số nhóm, họ tên, MSSV, ngành** từng người, **hạn nộp**, ai dựng file Power BI, giữ hay bỏ tin Kinera 77,2 triệu | cả nhóm | – | chặn bìa, phụ lục |
| B | Mục tổng hợp và **khuyến nghị cho người mua** (việc #4 bản so sánh), có số từ output | TV1 + Claude | 2 giờ | – |
| C | ✅ 12/12: bảng 16 cột cốt lõi, phạm vi và % khuyết **tính bằng code** (`tools/bang_mo_ta_du_lieu.py` → `bao_cao/so_lieu/bang_mo_ta_du_lieu.md`) | Claude | xong | – |
| D | Hình quy trình tự vẽ | TV3 + Claude | 1 giờ | – |
| E | Viết nội dung 6 mục (bản Markdown trước, mọi số lấy từ README/notebook) | chia theo mục ở bảng 3 | 4–6 giờ | B, C, D |
| F | Đổ nội dung vào **đúng file template** (giữ style), xuất PDF | Claude (python-docx) | 1–2 giờ | E, A |
| G | Slide theo dàn ý mục 4 | TV3 | 3–4 giờ | E |
| H | File hỏi–đáp vấn đáp (mỗi người khoảng 10 câu) | cả nhóm | 2 giờ | E |
| I | (Tùy chọn) sai số theo nhóm giá/thương hiệu (#7), Bonferroni + khoảng tin cậy (#8) | TV1, TV2 | 2–3 giờ | – |
| J | Dashboard: script xuất Star Schema + kiểm tra khóa (`src/xuat_power_bi.py`), bảng đối chiếu số, file thiết kế + DAX (mục 8) | Claude | 2–3 giờ | – |
| K | Dựng `.pbix` 3 trang trong Power BI Desktop, ghi kết quả đối chiếu số, chụp ảnh cho báo cáo/slide | TV3 | 6–8 giờ | J |
| L | Workbook: thêm `luu_bang` vào notebook 01, 03, 05; script `tools/tao_workbook.py` ghép 13 sheet (mục 7) | Claude | 2–3 giờ | – |
| M | Workbook: rà nội dung từng sheet, viết sheet 00 (mục lục, cách đọc) | TV1, TV2 | 1–2 giờ | L |

Thứ tự đề xuất (cập nhật 12/12, có thêm dashboard và workbook):
1. **Song song ngay:** A (hỏi nhóm), **J** (Claude chuẩn bị dữ liệu dashboard, để TV3 bắt đầu dựng **K** sớm, vì đây là việc tốn giờ người nhất), **L** (workbook).
2. B → D → E (nội dung báo cáo) trong lúc TV3 dựng dashboard.
3. F (đổ vào template, có ảnh chụp dashboard) → G (slide) → H (vấn đáp, thêm câu hỏi về dashboard và workbook).
4. M rà workbook; I chỉ làm nếu còn thời gian.

## 7. Workbook Excel (học cách làm của repo tham khảo)

**Nhóm kia làm gì:** một file Excel 12 sheet (`Project_Workbook_V1_0_FINAL.xlsx`), Python ghi sẵn mọi số (không có ô công thức, nên mở ở máy nào cũng ra giống nhau). Sheet đi theo CRISP-DM: nhật ký làm sạch → hồ sơ cột gốc → xử lý thiếu → định dạng → đặc trưng → mã hóa → chọn biến → mẫu đối chiếu gốc/sạch → theo dõi thí nghiệm mô hình. Mục đích: thầy mở một file là thấy được toàn bộ dữ liệu đã đi qua những bước nào, không cần chạy code.

**Bản của nhóm mình:** `bao_cao/Workbook_DS111_Lazada.xlsx`. Số lấy từ chính các bảng mà notebook đã tính, **không tính lại một bản thứ hai**:
- thêm hàm `luu_bang(df, ten)` (giống `luu_hinh`) vào notebook 01, 03, 05 để ghi bảng ra `bao_cao/bang/*.csv`;
- script `tools/tao_workbook.py` ghép các CSV thành file Excel bằng `openpyxl` (đã có trên máy, bản 3.1.5): tô màu tiêu đề, cố định dòng đầu, có sheet mục lục.

| Sheet | Nội dung | Nguồn (đã có sẵn) | Người phụ trách |
|---|---|---|---|
| 00_Muc_luc | Đề tài, nguồn dữ liệu, ngày cào, cách đọc từng sheet, link GitHub | viết tay | TV1 |
| 01_Tu_dien_raw | 80 cột gốc: mô tả, nguồn, kiểu, % thiếu theo đợt, có dùng để phân tích không | `data/raw/data_dictionary_lazada.csv` | TV1 |
| 02_Chat_luong | 6 tiêu chí chất lượng, trước và sau làm sạch | notebook 01 A.3, B.14 (`bang_diem`, `tong_quan`) | TV1 |
| 03_Nhat_ky_lam_sach | Từng bước: hành động, lý do, số dòng trước/sau | notebook 01 B.15 | TV1 |
| 04_Tu_dien_sach | 66 cột của tập sạch, % khuyết, lý do giữ ô trống | notebook 01 B.13 (`tu_dien`) | TV1 |
| 05_Mo_ta_16_cot | Bảng mô tả 16 cột cốt lõi (dùng luôn cho báo cáo mục 2) | `bao_cao/so_lieu/bang_mo_ta_du_lieu.csv` | – (đã xong) |
| 06_Tuong_quan | Các cặp quan trọng: Pearson, Spearman, Kendall kèm p-value | notebook 03 A.3 (`kq`) | TV1 |
| 07_ANOVA | 10 phép ANOVA: F, p, η², Levene, Kruskal–Wallis; độ vững theo đợt | notebook 03 B, D (`bang_anova`, `vung`) | TV1 |
| 08_Dac_trung_ABT | 28 đặc trưng: vai trò, cách xử lý trong Pipeline | `data/data_model/tu_dien_dac_trung.csv` | TV2 |
| 09_Thi_nghiem | Nhật ký thí nghiệm mô hình (mỗi lần chạy 1 dòng) | `models/bang_thi_nghiem.csv` | TV2 |
| 10_He_so_OLS | Hệ số M2c, p-value HC3, % thay đổi giá, khoảng tin cậy | `Model/trong_so_ols_M2c_v1.csv` | TV2 |
| 11_So_sanh_mo_hinh | Hồi quy / cây quyết định / Gradient Boosting | `Model/so_sanh_3_mo_hinh.csv` | TV2 |
| 12_Mau_doi_chieu | 100 dòng chọn ngẫu nhiên (seed 42): giá trị thô bên cạnh giá trị sạch | `data/raw` + `data/clean`, ghép theo `item_id` | TV1 |

Kiểm tra trước khi nộp: script tự đếm số dòng mỗi sheet so với CSV nguồn, không có ô trống ở cột khóa, mở được bằng Excel.

## 8. Dashboard Power BI (GĐ7)

Đúng, "dashboard" ở đây là **file Power BI** (`.pbix`). Máy đã có Power BI Desktop (`C:\Program Files\Microsoft Power BI Desktop`).

**Nhóm kia làm gì:**
- Dashboard 2 trang (+1 trang tùy chọn). Mỗi visual trả lời một câu hỏi Q1–Q3, tiêu đề là câu hỏi, luôn hiện n.
- Dữ liệu dạng **Star Schema**: 1 bảng Fact (mỗi dòng một tin) và 4 bảng Dim, quan hệ một chiều. Python xuất sẵn các bảng.
- **Đối chiếu số giữa DAX và Python** (30/30 khớp). Đây là câu trả lời của họ khi thầy hỏi "thiết kế theo kỹ thuật nào".
- Có tài liệu kiến trúc, công thức DAX, đo tốc độ lọc (< 0,24 s).

Trong repo họ chỉ có tài liệu và ảnh chụp, **không có file `.pbix`**. Nhóm mình sẽ nộp cả file `.pbix`.

**Bản của nhóm mình** (đúng góc nhìn người mua, dùng bàn giao ④):

| Trang | Câu hỏi | Visual | Bộ lọc |
|---|---|---|---|
| 1 · Thị trường tai nghe trên Lazada | Q1, Q2, Q6 | Thẻ KPI (số sản phẩm, số shop, giá trung vị, lượt bán trung vị, % LazMall); phân phối giá (thang log); giá trung vị theo nhóm thương hiệu × LazMall; tập trung doanh số theo shop; phễu làm sạch 1550 → 1499 | đợt thu thập, nhóm thương hiệu, loại tai nghe, nơi gửi |
| 2 · Yếu tố đi cùng giá và lượt bán | Q3, Q4, Q5, Q7, Q8 | Tỉ lệ 5,0 sao theo nhóm số đánh giá; % giảm theo nhóm giá; giá trung vị có/không từ khóa (ANC, AI dịch, LED, mượn tên hãng); bảng η² từ ANOVA (bảng tĩnh, ghi rõ "tính trên toàn bộ, không đổi theo bộ lọc") | như trang 1 |
| 3 · Giá này có hợp lý không? (cho người mua) | Q9 | Giá thật so với giá dự đoán ngoài mẫu; phân phối tỉ số giá thật / dự đoán; **bảng tin "đắt hơn hẳn" / "rẻ hơn hẳn"** có bộ lọc; hệ số OLS đọc theo %; so sánh 3 mô hình (bảng tĩnh) | nhóm thương hiệu, loại tai nghe, khoảng giá |

Mô hình dữ liệu (Python xuất bằng script `src/xuat_power_bi.py` ra `dashboard/du_lieu/*.csv`, kèm kiểm tra khóa tự động):
- `Fact_SanPham` (1499 dòng, khóa `item_id`): giá, log giá, lượt bán, điểm sao, số đánh giá, % giảm, từ khóa, giá dự đoán, tỉ số, nhãn "đắt/rẻ hơn hẳn" (từ `data/clean/ket_qua_du_doan.csv`).
- Dim: `Dim_ThuongHieu`, `Dim_LoaiTaiNghe`, `Dim_NoiGui`, `Dim_Dot`, `Dim_Shop` (có cột sắp xếp).
- Bảng tham chiếu không nối quan hệ: `Ref_PheuLamSach`, `Ref_ANOVA`, `Ref_HeSo_OLS`, `Ref_SoSanhMoHinh`.

**Kỹ thuật thiết kế** (để trả lời thầy, ghi thành `dashboard/THIET_KE_DASHBOARD.md` và 1 slide):
- Goal – Metric – Key Result cho từng trang.
- Bố cục chữ Z: KPI trên cùng → phân phối → so sánh nhóm → bảng chi tiết.
- Màu cố định theo nhóm thương hiệu, **trùng màu với hình Python** trong báo cáo; tối đa 5 màu mỗi trang; không dùng 3D.
- Star Schema, lọc một chiều.
- Measure DAX có tên tiếng Việt.
- **Đối chiếu số:** Python tính sẵn giá trị đúng của khoảng 10 measure ở vài ngữ cảnh lọc (`dashboard/doi_chieu_so_lieu.csv`). TV3 so với Power BI và ghi khớp/không khớp.
- Ghi rõ có dùng AI hỗ trợ ở phần nào.

Việc dựng file `.pbix` (kéo visual, viết DAX) phải làm **bằng tay trong Power BI Desktop**: Claude không mở được giao diện Power BI. Claude chuẩn bị dữ liệu, công thức DAX, bảng số để đối chiếu và hướng dẫn từng bước.

Trong báo cáo: dashboard vào mục 5 (khoảng nửa trang + 1 ảnh chụp) để không vượt 10 trang. Trong buổi trình bày: 1 slide + 1–2 phút trong phần demo 5 phút.

## 9. Câu hỏi cần nhóm chốt

1. Cam kết dùng AI: ghi ở mức nào (ví dụ: "dùng Claude hỗ trợ viết code, rà soát số liệu và trình bày; mọi kết quả do nhóm chạy và kiểm tra")?
2. Có ghi việc **tham khảo cách tổ chức repo** của nhóm khác (`Vie-is-mee/Data-Analysis_DS111`) vào phần cam kết không? Nhóm chỉ học ý tưởng tổ chức tài liệu, không dùng code hay dữ liệu của họ. Template có dòng "có sử dụng/tham khảo dự án mẫu… [1]", nên ghi ra là an toàn nhất.
3. ✅ 12/12: **làm dashboard Power BI và workbook Excel** (mục 7, 8). Còn cần chốt: ai dựng `.pbix` (theo phân công là TV3), và có nộp workbook như một sản phẩm riêng không (template chỉ yêu cầu "code và data", nên workbook có thể nộp cùng phần data).
