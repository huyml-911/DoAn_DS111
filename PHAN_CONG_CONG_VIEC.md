# Phân công công việc – Đồ án DS111 (3 thành viên)

Cập nhật: 26/11/2026 (phân công); bảng trạng thái cập nhật **09/12/2026**. Đi kèm `PIPELINE_DO_AN.md` (giai đoạn GĐ0 → GĐ8), `KICH_BAN_PHAN_TICH.md` (kịch bản có mã) và `TIEN_DO.md` (nhật ký theo ngày).

## 1. Trạng thái hiện tại (09/12/2026)

| GĐ | Nội dung | Trạng thái |
|---|---|---|
| 0 | Đặt vấn đề | ⬜ chưa làm (đã chốt góc nhìn người mua 05/12, chưa viết thành mục báo cáo) |
| 1 | Thu thập dữ liệu | ✅ `data/raw/lazada_tai_nghe_1500.csv` (1550 dòng), code cào + minh chứng trong `scraper/` |
| 2 | Hiểu dữ liệu, đánh giá chất lượng | ✅ notebook 01 (05/12) |
| 3 | Làm sạch, tạo đặc trưng | ✅ notebook 01 → tập sạch 1499 dòng (05/12); notebook 04 + `src/tao_abt.py` → bảng ABT (05–06/12) |
| 4 | EDA | ✅ notebook 02 (05/12) |
| 5 | Tương quan + ANOVA | ✅ notebook 03 (05/12) |
| 6 | Mô hình dự đoán giá | ✅ notebook 05: OLS M2c, bàn giao ④ (06/12); notebook 06: so sánh hồi quy / cây quyết định / Gradient Boosting (09/12) |
| 7 | Dashboard | ⬜ chưa làm (đầu vào sẵn: `data/clean/ket_qua_du_doan.csv`) |
| 8 | Báo cáo, slide, vấn đáp | ⬜ chưa làm |

Việc chờ nhóm quyết: tin Kinera 77,2 triệu (giữ / bỏ) và 18 nhãn loại tai nghe nghi nhầm (notebook 04 mục A.2).

Yêu cầu của thầy cho phần mô hình (`NOTE DATASET.txt`): thuật toán truyền thống **giải thích được**; **hộp đen để kiểm chứng**; mô hình **dựa trên biến**, quản lý được công thức/mẫu/biến; **linh hoạt theo số biến**; **lưu công thức** (serialize); **lập trình hướng đối tượng**; có **kịch bản** EDA, mô hình… để thấy rõ nhóm đã làm gì.

## 1b. Phân công GĐ7–GĐ8 (chốt 13/12/2026)

Nhóm: **Trí Đào**, **Trí Phan**, **Huy Lê**. Bảng chi tiết từng việc, người làm và ô tick: **`CHECKLIST.md`**. Tiến độ tự động: `python tools/kiem_tra_tien_do.py` (mục 4).

| Người | Việc chính còn lại |
|---|---|
| Trí Đào | Dashboard Power BI 3 trang (hướng dẫn: `dashboard/THIET_KE_DASHBOARD.md`), báo cáo mục 5.4, kịch bản demo, gom thông tin nhóm, xuất PDF, merge |
| Huy Lê | Báo cáo mục 1, 2, 4; hình quy trình; rà workbook phần dữ liệu; gộp slide; kiểm tra tên file nộp |
| Trí Phan | Báo cáo mục 3, 5.1–5.3, 6; khuyến nghị cho người mua; rà workbook phần mô hình; gộp bộ hỏi–đáp |

Bảng TV1/TV2/TV3 bên dưới là phân công giai đoạn đầu (26/11), giữ lại để tham khảo.

## 2. Phân công

Nguyên tắc: mỗi người **sở hữu riêng** notebook/file của mình (tránh xung đột git), nhưng **ai cũng phải hiểu toàn bộ** vì thầy vấn đáp từng người. Mỗi người tự ghi kịch bản mình làm (mã KB-…, trạng thái) vào bảng "Danh mục kịch bản" trong `KICH_BAN_PHAN_TICH.md`.

### TV1 – Đặt vấn đề, hiểu dữ liệu, làm sạch, kiểm định (GĐ0, GĐ2, GĐ3, GĐ5) + ghép báo cáo
| Việc | Kịch bản | Đầu ra |
|---|---|---|
| Đặt vấn đề: câu hỏi kinh doanh, 4 loại phân tích (mô tả, chẩn đoán, dự đoán, đề xuất), lý do dùng 1550 dòng (vượt mức 200–500 thầy gợi ý) | – | báo cáo mục 1 |
| Hiểu dữ liệu thô: kiểu dữ liệu, phân loại biến, tỉ lệ thiếu, giá trị bất thường; đánh giá 6 tiêu chí chất lượng; từ điển dữ liệu bộ 1550 | KB-L1 | mục 0 notebook 01, `data/raw/data_dictionary_lazada.csv` |
| Làm sạch: lọc hàng không phải tai nghe, chuẩn hóa NaN, cờ khuyết, ngoại lai (IQR + hiểu domain), chuẩn hóa biến phân loại, tạo nhóm thương hiệu / nơi gửi / loại tai nghe, log giá – lượt bán – số đánh giá; đánh giá lại chất lượng sau làm sạch | KB-L2 → L7 | `notebooks/01_lam_sach_du_lieu.ipynb`, `data/clean/lazada_tai_nghe_clean.csv` = **bàn giao ①** |
| Kiểm định: tương quan Pearson/Spearman/Kendall (3 heatmap, bảng hệ số + p-value, giải thích khi khác nhau); ANOVA 1 yếu tố tự tách nhóm `stats.f_oneway` + η² + Tukey; ANOVA 2 yếu tố | KB-K1 → K5 | `notebooks/03_tuong_quan_anova.ipynb`, mục "Tổng hợp cho mô hình" = **bàn giao ③** |
| Báo cáo mục 1, 2 (thu thập), 3 (mô tả dữ liệu), 4 (làm sạch), 6 (kiểm định); **ghép báo cáo cuối** | – | file báo cáo |
| Ôn vấn đáp: cách cào dữ liệu và captcha, xử lý thiếu/ngoại lai, 3 hệ số tương quan, p-value/F, Tukey | | |

### TV2 – Mô hình dự đoán giá (GĐ6)
| Việc | Kịch bản | Đầu ra |
|---|---|---|
| Đọc Bài 05; **tự xây khung mô hình hướng đối tượng**: `BienSo` (khai báo biến: loại, biến đổi, nhóm tham chiếu, xử lý thiếu), `MauCongThuc` (công thức với số biến tùy ý, lưu/tải JSON, có phiên bản), `KhoCongThuc` (quản lý các công thức), lớp cơ sở `MoHinhGia` → OLS (mô hình chính, giải thích được) và Random Forest (hộp đen kiểm chứng); mỗi lần chạy tự ghi 1 dòng vào bảng thí nghiệm; thử trên dữ liệu giả | – | `src/mo_hinh_gia.py` |
| EDA phần "giá phụ thuộc vào gì" (log giá theo từng đặc điểm) để chuẩn bị biến cho mô hình | KB-E8 | 1 mục trong notebook 02, góp vào **bàn giao ②** |
| ✅ 05/12: bảng đặc trưng theo góc nhìn người mua (chỉ loại giá gốc), chia train/test cố định (cột `tap`) | – | `notebooks/04_chuan_bi_dac_trung.ipynb`, `src/dac_trung.py` |
| Khai báo công thức trên bảng đặc trưng, huấn luyện, đánh giá | KB-M0 → M3 | `notebooks/05_mo_hinh.ipynb` |
| OLS: mốc → cơ sở → đầy đủ → tương tác; bảng hệ số, p-value, % thay đổi giá (e^b − 1), VIF, kiểm tra phần dư; R², MAPE, cross-validation | KB-M0 → M3 | notebook 04 |
| Hộp đen kiểm chứng (Random Forest cùng biến): so chỉ số và thứ hạng biến; nếu hộp đen hơn rõ → thử biến đổi/tương tác, lưu phiên bản công thức mới | KB-M4 | notebook 04 |
| Chọn công thức cuối, huấn luyện lại toàn bộ, lưu JSON, dự đoán thử; xuất kết quả cho dashboard | KB-M5 | `models/` (kho công thức, bảng thí nghiệm, mô hình), `data/clean/ket_qua_du_doan.csv` = **bàn giao ④** |
| Báo cáo mục 7 (mô hình) | – | |
| Ôn vấn đáp: vì sao OLS + hộp đen, đọc hệ số, rò rỉ dữ liệu, overfitting, cách lưu công thức, giải thích từng lớp | | |

### TV3 – EDA, dashboard, slide (GĐ4, GĐ7)
| Việc | Kịch bản | Đầu ra |
|---|---|---|
| Đặt câu hỏi EDA cùng nhóm; chốt Goal – Metric – Key Result cho dashboard (làm trong lúc chờ dữ liệu sạch) | – | đầu notebook 02 |
| **Sau bàn giao ①:** EDA đơn biến → hai biến → nhiều biến; mỗi câu hỏi kết thúc bằng **phát hiện có số liệu**; mục "Tổng hợp cho mô hình" (biến nên dùng/bỏ, ngoại lai, biến cần log) | KB-E1 → E7 | `notebooks/02_eda.ipynb` = **bàn giao ②** (cùng KB-E8 của TV2) |
| Dashboard Power BI trang 1 "Tổng quan thị trường" (sau EDA) | KB-D1 | `dashboard/lazada_tai_nghe.pbix` |
| Dashboard trang 2 "Yếu tố ảnh hưởng và dự đoán" (**sau bàn giao ④**) | KB-D2 | file .pbix |
| Báo cáo mục 5 (EDA), 8 (dashboard + kỹ thuật thiết kế); **làm slide trình bày** | – | `bao_cao/slide.pptx` |
| Ôn vấn đáp: đọc biểu đồ, các phát hiện, "dashboard thiết kế theo kỹ thuật nào" | | |

### Cả nhóm
- Mục 9 **Khuyến nghị** (người bán / người mua) và mục 10 **Hạn chế**: mỗi người góp từ phần mình, TV1 gộp.
- Rà soát chéo báo cáo; **tập vấn đáp chéo** (mỗi người hỏi 2 người kia về phần không phải của họ).

## 3. Thứ tự và phụ thuộc

Nguyên tắc: **hiểu dữ liệu → làm sạch → EDA ∥ kiểm định → chốt biến → mô hình → dashboard dự đoán → báo cáo**. Không huấn luyện mô hình trên dữ liệu chính thức trước khi có kết quả EDA và kiểm định.

### Điểm bàn giao
| # | Từ → Đến | Nội dung | Mở khóa việc |
|---|---|---|---|
| ① | TV1 → TV2, TV3 | `data/clean/lazada_tai_nghe_clean.csv` | EDA (TV3, TV2) và kiểm định (TV1) |
| ② | TV3 + TV2 → nhóm | Phát hiện EDA: biến nên dùng/bỏ, ngoại lai, biến cần log | cùng ③ → họp chốt biến |
| ③ | TV1 → nhóm | Biến có tương quan / khác biệt có ý nghĩa với giá | cùng ② → họp chốt biến |
| ★ | Cả nhóm | Họp ngắn **chốt danh sách biến** cho mô hình | TV2 huấn luyện mô hình |
| ④ | TV2 → TV3 | `ket_qua_du_doan.csv` + công thức mô hình | dashboard trang 2 |

### Lịch (ngày tương đối, khoảng 3 tuần; đổi sang ngày cụ thể khi có hạn nộp)

Làm từ đầu nên lịch dài hơn kế hoạch 10 ngày trước đây: tổng khoảng **21 ngày** (cộng 2–3 ngày dự phòng nếu có thể).

| Giai đoạn | Ngày | TV1 | TV2 | TV3 | Mốc |
|---|---|---|---|---|---|
| A. Hiểu dữ liệu, làm sạch | 1–5 | đặt vấn đề, hiểu dữ liệu, làm sạch | đọc Bài 05, xây khung mô hình OOP, thử dữ liệu giả | câu hỏi EDA, Goal–Metric–KR, phác bố cục dashboard | ① cuối ngày 5 |
| B. EDA ∥ kiểm định | 6–11 | tương quan + ANOVA | EDA "giá phụ thuộc vào gì"; hoàn thiện khung | EDA đơn – hai – nhiều biến | ②, ③; ★ họp chốt biến ngày 11 |
| C. Mô hình, dashboard trang 1 | 12–16 | viết báo cáo mục 1–4, 6 | mô hình KB-M0 → M5 | dashboard trang 1 | ④ cuối ngày 16 |
| D. Hoàn thiện | 17–20 | ghép báo cáo, khuyến nghị, hạn chế | báo cáo mục 7, hỗ trợ dashboard trang 2 | dashboard trang 2, báo cáo mục 5, 8, slide | bản báo cáo đủ ngày 20 |
| E. Tập trình bày | 21 | tập Google Meet, vấn đáp chéo | như TV1 | như TV1 | sẵn sàng báo cáo |

## 4. Quy ước làm việc chung (repo GitHub `huyml-911/DoAn_DS111`)
- Mỗi người làm trên nhánh riêng (`tv1-du-lieu`, `tv2-mo-hinh`, `tv3-eda-dashboard`), mở pull request vào `main`; không sửa notebook của người khác.
- File dữ liệu dùng chung chỉ một nguồn: `data/clean/lazada_tai_nghe_clean.csv` (TV1 phụ trách). Ai cần thêm cột thì nhắn TV1.
- Mỗi notebook có ô Markdown đầu ghi: mục tiêu, dữ liệu vào, đầu ra, người phụ trách, mã kịch bản; cuối notebook có mục "Tổng hợp" + "Bàn giao".
- Không đẩy `scraper/chrome_profile/` (chứa cookie đăng nhập).
