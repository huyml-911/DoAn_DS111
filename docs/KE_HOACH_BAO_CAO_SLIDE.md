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
| 5. KẾT QUẢ PHÂN TÍCH | 2,5 | 5.1 Tương quan và ANOVA (hình 07, 08, 09). 5.2 Mô hình dự đoán giá: hệ số OLS đọc theo %, test, so 3 mô hình (hình 10, 11, 12 + bảng). 5.3 Ứng dụng và **khuyến nghị cho người mua** (177 / 155 tin đáng xem lại; điểm sao khi ít đánh giá…) | notebook 03, 05, 06; **mục khuyến nghị chưa có** |
| 6. KẾT LUẬN | 0,5 | Khoảng 10 dòng: mục tiêu, phương pháp, kết quả nổi bật, hạn chế chính (liên hệ không phải nhân quả; R² ≈ 0,55; ít mẫu tai nghe chụp tai) | các phần Tổng kết |
| TÀI LIỆU THAM KHẢO | – | Lazada.vn (ngày truy cập), slide Bài 01–05 của môn, tài liệu chính thức scipy / statsmodels / scikit-learn / pandas | |
| PHỤ LỤC PHÂN CÔNG | – | bảng thành viên – nhiệm vụ chi tiết (từ `PHAN_CONG_CONG_VIEC.md`) | **cần họ tên** |
| Phụ lục khác | – | từ điển 80 cột; link GitHub; danh sách notebook 01–06 | |

Giới hạn 10 trang nên chỉ dùng khoảng **8–9 hình** trong 12 hình đã xuất.

## 4. Dàn ý slide (khoảng 14 slide cho 10 phút)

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
14. Kết quả, khuyến nghị cho người mua, hạn chế.
15. Demo (5 phút). 16. Q&A.

Phân slide theo người phụ trách, để mỗi người tự nói phần của mình.

## 5. Demo 5 phút (đề xuất)

1. Mở `notebooks/05_mo_hinh.ipynb` mục 7: tải lại mô hình từ `Model/ols_M2c_gon_chan_ship_v1.json` và cho thấy dự đoán khớp với mô hình gốc.
2. Dự đoán giá cho 1–2 tin đăng thật, rồi đọc tỉ số giá thật / giá dự đoán (mục 8).
3. Cho thấy `models/kho_cong_thuc.json` và `models/bang_thi_nghiem.csv`, để trả lời yêu cầu "quản lý công thức, lưu công thức".
4. (Nếu có dashboard) mở dashboard.

Có thể thêm một script nhỏ `src/du_doan_mot_tin.py` (nhập thông số một tai nghe, in ra giá dự đoán) để demo nhanh, khỏi cuộn notebook.

## 6. Danh sách việc còn lại

| # | Việc | Ai | Ước lượng | Phụ thuộc |
|---|---|---|---|---|
| A | Nhóm gửi: **số nhóm, họ tên, MSSV, ngành** từng người, **hạn nộp**, có làm dashboard không, giữ hay bỏ tin Kinera 77,2 triệu | cả nhóm | – | chặn bìa, phụ lục |
| B | Mục tổng hợp và **khuyến nghị cho người mua** (việc #4 bản so sánh), có số từ output | TV1 + Claude | 2 giờ | – |
| C | ✅ 12/12: bảng 16 cột cốt lõi, phạm vi và % khuyết **tính bằng code** (`tools/bang_mo_ta_du_lieu.py` → `bao_cao/so_lieu/bang_mo_ta_du_lieu.md`) | Claude | xong | – |
| D | Hình quy trình tự vẽ | TV3 + Claude | 1 giờ | – |
| E | Viết nội dung 6 mục (bản Markdown trước, mọi số lấy từ README/notebook) | chia theo mục ở bảng 3 | 4–6 giờ | B, C, D |
| F | Đổ nội dung vào **đúng file template** (giữ style), xuất PDF | Claude (python-docx) | 1–2 giờ | E, A |
| G | Slide theo dàn ý mục 4 | TV3 | 3–4 giờ | E |
| H | File hỏi–đáp vấn đáp (mỗi người khoảng 10 câu) | cả nhóm | 2 giờ | E |
| I | (Tùy chọn) sai số theo nhóm giá/thương hiệu (#7), Bonferroni + khoảng tin cậy (#8) | TV1, TV2 | 2–3 giờ | – |
| J | (Tùy chọn) dashboard Power BI (GĐ7) | TV3 | 6–10 giờ | A |

Thứ tự đề xuất: **C → B → D → E → F**, song song **A** (hỏi nhóm), sau đó **G → H**. I và J chỉ làm nếu còn thời gian trước hạn nộp.

## 7. Câu hỏi cần nhóm chốt

1. Cam kết dùng AI: ghi ở mức nào (ví dụ: "dùng Claude hỗ trợ viết code, rà soát số liệu và trình bày; mọi kết quả do nhóm chạy và kiểm tra")?
2. Có ghi việc **tham khảo cách tổ chức repo** của nhóm khác (`Vie-is-mee/Data-Analysis_DS111`) vào phần cam kết không? Nhóm chỉ học ý tưởng tổ chức tài liệu, không dùng code hay dữ liệu của họ. Template có dòng "có sử dụng/tham khảo dự án mẫu… [1]", nên ghi ra là an toàn nhất.
3. Làm dashboard hay bỏ (template không bắt buộc)?
