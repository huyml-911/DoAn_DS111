# So sánh đồ án DS111 của nhóm với repo tham khảo

Ngày lập: 11/12/2026. Đích lưu: `DoAn_DS111/docs/so_sanh_voi_repo_tham_khao.md`.

| | Repo nhóm mình | Repo tham khảo |
|---|---|---|
| Đường dẫn | `DoAn_DS111/` (nhánh `main`, commit `75feedb`, 09/12) | https://github.com/Vie-is-mee/Data-Analysis_DS111 (commit `6236d1b`), bản clone chỉ để đọc tại `D:\MINHTRIHOCCODE\HOCKI5\DS111\ref_DS111` |

Phạm vi: chỉ đọc file. Mình **không chạy** script hay test nào của repo tham khảo. Mọi nhận định đều ghi file hoặc vị trí. Chỗ nào không có thông tin thì ghi "không tìm thấy".

Liêm chính học thuật: tài liệu này chỉ **mô tả ý tưởng** của repo tham khảo bằng lời của nhóm mình. Không chép code, đoạn văn hay biểu đồ của họ. Hai đồ án khác hẳn nhau về dữ liệu (tai nghe Lazada tự cào, so với xe cũ Craigslist), nên các đề xuất ở mục 4 đều được làm lại cho dữ liệu của nhóm mình.

---

## 1. Kiểm kê (Bước 1)

### 1.1 Repo nhóm mình: `DoAn_DS111/`

| Hạng mục | Nội dung |
|---|---|
| Cấu trúc | `data/{raw, clean, data_model}`, `notebooks/` (01–06), `src/`, `models/`, `scraper/`, `tools/`, cùng các file kế hoạch ở thư mục gốc |
| Notebook | `01_lam_sach_du_lieu` (73 ô, 4 hình), `02_eda` (55 ô, 15 hình), `03_tuong_quan_anova` (41 ô, 6 hình), `04_chuan_bi_dac_trung` (33 ô, 1 hình), `05_mo_hinh` (42 ô, 4 hình), `06_so_sanh_mo_hinh` (25 ô, 6 hình). Cả 6 notebook **đã chạy hết, 0 ô lỗi** (theo `tools/kiem_tra_tien_do.py`, chạy ngày 11/12). |
| Script | `src/dac_trung.py` (306 dòng: tiền xử lý, chia tập, CV theo shop), `src/mo_hinh_gia.py` (646 dòng: các lớp `BienSo`, `MauCongThuc`, `KhoCongThuc`, mô hình OLS/RF), `src/tao_abt.py` (tạo bảng ABT bằng một lệnh, có kiểm tra tự động), `tools/kiem_tra_tien_do.py` (kiểm tra notebook lỗi hoặc cũ), `scraper/*.py`/`.js` (cào dữ liệu) |
| Dữ liệu | **Có trong repo.** Raw: `data/raw/lazada_tai_nghe_1500.csv` (1550 × 80) cùng JSON thô `data/raw/details_dom/`. Clean: `data/clean/lazada_tai_nghe_clean.csv` (1499 × 66). ABT: `data/data_model/lazada_tai_nghe_abt.csv`. Kết quả: `data/clean/ket_qua_du_doan.csv` |
| Từ điển dữ liệu | `data/raw/data_dictionary_lazada.csv` (80 cột: mô tả, nguồn, kiểu, % thiếu theo từng đợt, có dùng để phân tích không), `data/data_model/tu_dien_dac_trung.csv`, `data/raw/LUU_Y_PHAN_TICH.md` |
| Mô hình đã lưu | `models/kho_cong_thuc.json`, `models/ols_M2c_gon_chan_ship_v1.json`, `models/bang_thi_nghiem.csv` |
| Kế hoạch, tiến độ | `PIPELINE_DO_AN.md`, `PHAN_CONG_CONG_VIEC.md`, `KICH_BAN_PHAN_TICH.md`, `TIEN_DO.md`, `GOP_Y_NOTEBOOK_04.md`, `NOTE DATASET.txt` (ghi chú yêu cầu của thầy) |
| README | **Không tìm thấy** ở thư mục gốc `DoAn_DS111/`. Chỉ có `scraper/README.md`. |
| Báo cáo, slide, dashboard | **Không tìm thấy.** GĐ7 và GĐ8 đang ⬜ (`PHAN_CONG_CONG_VIEC.md` mục 1) |
| Môi trường | `requirements.txt`: 10 gói, **ghi đúng phiên bản** (ví dụ `pandas==2.3.2`), Python 3.13 |
| Test tự động | Không có thư mục `tests/`. Kiểm tra nằm trong `src/tao_abt.py`, ô "kiểm tra tự động" của notebook 01 (B.12) và `tools/kiem_tra_tien_do.py` |

### 1.2 Repo tham khảo: `ref_DS111`

| Hạng mục | Nội dung |
|---|---|
| Cấu trúc | `configs/`, `src/{core, data, analysis, models}/`, `scripts/`, `tests/`, `dashboard/`, `docs/`, `workbook/`. Tổng 117 file, 76 commit, 4 người commit |
| Notebook | **Không có notebook.** Toàn bộ là module `.py` chạy bằng dòng lệnh (`main_pipeline.py`, `src/analysis/run_m2.py`, `scripts/run_m3_baseline.py`) |
| Dữ liệu | **Không có trong repo.** `data/raw`, `data/processed`, `outputs/` chỉ có `.gitkeep`. `.gitignore` chặn `/data/*`. Dữ liệu được nói là để trên "Drive riêng của nhóm" (`workbook/M1_REPORT_V1.md:9`) |
| Từ điển, hợp đồng dữ liệu | `docs/DATA_CONTRACT.md` (22 cột bắt buộc, kèm kiểu và miền giá trị), `workbook/01_Raw_Profile.csv` (hồ sơ 41 cột gốc) |
| Báo cáo | Chỉ có Markdown, mỗi người một chương: `workbook/M1_REPORT_V1.md` (chương 2), `docs/M2_REPORT_V1.md` (chương 3), `docs/M3_REPORT_DRAFT_V1.md` (chương 4, bản nháp). Chương 1 và chương kết luận: **không tìm thấy** |
| Slide | Chỉ có kịch bản Markdown (`docs/TEAM_SLIDE_BLUEPRINT_V1.md`, `docs/M2_SLIDES_5_9_V1.md`, `workbook/M1_SLIDES_2_4_V1.md`). PPTX/PDF: **không tìm thấy** |
| Dashboard | Không có `.pbix`. Có tài liệu kiến trúc, công thức DAX, biên bản đối chiếu DAX với Python (`dashboard/*.md`, `*.dax`, `*.csv`) và 2 ảnh chụp dashboard (`docs/assets/m2_v1/anh_trang*.png`) |
| Hình | 8 PNG (`docs/assets/m2_v1/`, `workbook/slides_m1/`). Các hình của chương 4 chỉ được nhắc tên, không có trong repo |
| Môi trường | `requirements.txt`: 11 gói, **chỉ ghi khoảng phiên bản** (ví dụ `pandas>=2.2,<3.0`). Dòng 1 ghi sẽ chốt phiên bản sau, nhưng chưa làm |
| Test | `tests/`: 16 file, 95 hàm `test_`. Có chế độ dữ liệu giả để chạy test khi không có dữ liệu thật (`README.md:42-47`) |
| README | Có (`README.md`): kết quả chính, vai trò TV1/TV2/TV3, lệnh chạy, mã băm MD5 của bảng ABT |

### 1.3 Tóm tắt hai đồ án

| | Nhóm mình | Repo tham khảo |
|---|---|---|
| Đề tài | Tai nghe Bluetooth trên Lazada Việt Nam: giá, lượt bán và yếu tố liên quan. Góc nhìn người mua (`PIPELINE_DO_AN.md` GĐ0) | Phân tích và định giá xe cũ Craigslist 2026 (`README.md:1`) |
| Nguồn dữ liệu | **Tự cào** từ lazada.vn, 2 đợt (13/11 và 19/11/2026), có log và JSON thô làm minh chứng (`scraper/README.md`) | File `vehicles.csv` (295.451 × 41) (`workbook/M1_REPORT_V1.md:7`). URL hoặc nhà cung cấp gốc: **không tìm thấy** |
| Kích thước | Raw 1550 × 80, tập sạch 1499 × 66, ABT 28 đặc trưng | Raw 295.451 × 41, ABT 193.399 × 29 (`README.md:7`) |
| Câu hỏi | Q1–Q8 (`notebooks/02_eda.ipynb` ô 0), giả thuyết H1–H10 (notebook 03 ô 16), dự đoán log giá (notebook 05) | Q1, Q1b, Q2–Q5 (`src/analysis/M2_ANALYSIS_PLAN.md:17-22`) |
| Phương pháp | Làm sạch theo 6 tiêu chí chất lượng. EDA đơn biến, hai biến, nhiều biến, có kiểm tra độ vững theo đợt. Tương quan Pearson/Spearman/Kendall, ANOVA 1 và 2 yếu tố, Tukey, Levene, Kruskal–Wallis. OLS với sai số HC3, VIF, Jarque–Bera, Breusch–Pagan. CV theo shop, Random Forest/cây quyết định/Gradient Boosting để kiểm chứng | Làm sạch 41 bước có nhật ký, gộp tin đăng lại theo VIN. Pearson/Spearman kèm khoảng tin cậy, η², Cramér's V, tương quan riêng phần, OLS HC3. 17 cấu hình mô hình (OLS → LightGBM), GroupKFold, ablation |
| Kết luận chính | Thương hiệu quyết định giá (η² = 0,342). Giá gần như không liên quan tới lượt bán khi xét trong từng đợt. Mô hình M2c: R² test 0,551, với shop mới 0,523. Gradient Boosting hơn OLS chưa tới ngưỡng 0,03 đặt trước, nên giữ OLS (`TIEN_DO.md` 09/12, notebook 05 phần Tổng kết) | Mỗi năm tuổi xe làm giá giảm khoảng 6,5–7,4%. Xe cổ đảo chiều. Đại lý bán cao hơn chính chủ 17,65%. LightGBM-Huber đạt R² test 0,8153, MdAPE 16,03% (`README.md:22`, `docs/M3_REPORT_DRAFT_V1.md:91,104-120`) |

---

## 2. Chấm điểm theo 10 tiêu chí (Bước 2)

Thang 1–5. Bằng chứng của repo tham khảo do một agent đọc repo thu thập. Mình đã kiểm lại các ý chính: requirements không ghi đúng phiên bản; không có Shapiro/Levene/Breusch–Pagan trong code; không có dữ liệu trong repo; có 95 hàm test; câu hỏi Q1–Q5.

| # | Tiêu chí | Nhóm mình | Bằng chứng (nhóm mình) | Tham khảo | Bằng chứng (tham khảo) |
|---|---|---|---|---|---|
| 1 | Đặt vấn đề & câu hỏi | **3** | Có Q1–Q8 (`02_eda.ipynb` ô 0) và H1–H10 có H₀/H₁ (`03` ô 15–16). Câu hỏi kinh doanh chỉ có trong `PIPELINE_DO_AN.md` GĐ0. **Chưa viết mục đặt vấn đề** (GĐ0 ⬜, `PHAN_CONG_CONG_VIEC.md` mục 1). Q1–Q8 chưa gắn với chỉ số đo hay hành động | **4** | Q1–Q5 đo được, mỗi câu gắn với file đầu ra (`M2_ANALYSIS_PLAN.md:17-22`). Chương 1 cũng chưa có |
| 2 | Mô tả dữ liệu | **5** | Từ điển 80 cột có % thiếu theo đợt (`data/raw/data_dictionary_lazada.csv`). Nguồn, thời gian và quy trình cào có log (`scraper/README.md` mục 2, 8, 9). Notebook 01 A.1–A.3, B.13. Hạn chế ghi ở `data/raw/LUU_Y_PHAN_TICH.md`. Điểm trừ nhỏ: bảng đầu `scraper/README.md` vẫn ghi "444 dòng × 72 cột" (cũ) | **4** | `DATA_CONTRACT.md:11-34`, `01_Raw_Profile.csv`. Không có URL nguồn và không có dữ liệu trong repo, nên người chấm không kiểm chứng được |
| 3 | Tiền xử lý | **5** | Notebook 01 B.1–B.15: mỗi bước có lý do và số dòng. Kiểm chứng LazMall ngoài mẫu (B.8). Thương hiệu không suy từ tên (B.10.2). Đánh giá 6 tiêu chí trước và sau làm sạch (A.3, B.14). Có nhật ký làm sạch (B.15). Quy tắc chỉ điền khuyết trong Pipeline, học từ train (`PIPELINE_DO_AN.md` mục 7) | **5** | Bảng phễu kèm lý do (`M1_REPORT_V1.md:15-33`), gộp VIN, công thức đặc trưng kèm độ lệch trước và sau (`:62-71`) |
| 4 | EDA | **5** | `02_eda.ipynb`: đơn biến (2.1–2.3), hai biến (3.1–3.6), nhiều biến (4.1–4.3), **kiểm tra độ vững theo đợt và khi bỏ ngoại lai** (mục 5), tổng hợp 9 phát hiện (mục 6) | **4** | Có khoảng tin cậy, η², tương quan riêng phần, phân tích độ nhạy (`M2_REPORT_V1.md:25-62`). Không có heatmap tương quan đầy đủ |
| 5 | Trực quan hoá | **4** | 36 hình qua 6 notebook. **Mọi hình đều có nhận xét** ngay sau hoặc cách 1–2 ô (đã quét tự động). Bảng màu thống nhất (`02` ô 1). Điểm trừ: không xuất hình ra file (`savefig`: 0 lần), nên chưa có hình để đưa vào báo cáo hay slide. Hình chưa đánh số "Hình x.y" | **4** | Tiêu đề ghi Q#, n và đơn vị, xuất 300 DPI (`src/analysis/figures.py`). Chỉ có 8 PNG trong repo |
| 6 | Kiểm định thống kê | **4** | 3 heatmap Pearson/Spearman/Kendall có p-value, có giải thích khi hai hệ số ngược dấu (`03` A.2–A.4). 10 phép ANOVA với η², Levene, Kruskal–Wallis, Tukey (`03` B). ANOVA 2 yếu tố (C). Jarque–Bera, Breusch–Pagan, HC3 (`05` 4.2). Thiếu: khoảng tin cậy cho hệ số tương quan và hiệu chỉnh khi làm nhiều phép kiểm định cùng lúc | **3** | Có khoảng tin cậy Fisher z, Kruskal, Cramér's V, HC3 (`association.py`, `group_analysis.py`). **Không kiểm tra giả định** chuẩn hay phương sai, không phát biểu H₀/H₁ |
| 7 | Mô hình hoá | **4** | Mốc M0 → M3, có mô hình đa thức (`05` 3.1–3.4). Chọn bằng CV trên train, gồm CV theo shop lặp 10 lần. Test chỉ dùng một lần (`05` mục 6). VIF, đọc hệ số theo % (e^b − 1). Hộp đen RF, cây quyết định, Gradient Boosting, với ngưỡng đặt trước (`06`). Lưu và tải lại mô hình JSON (`05` mục 7). Hạn chế đã tự ghi: R² ≈ 0,55; sai số trung vị 46%; test đã bị nhìn một lần trước M2c (`05` phần Tổng kết) | **5** | 17 cấu hình, chia 70/15/15 theo nhóm VIN cộng GroupKFold. Có ablation cho từng quyết định. Phần dư phân tích theo dải giá (`M3_REPORT_DRAFT_V1.md:51-120`). Siêu tham số không được tinh chỉnh có hệ thống |
| 8 | Insight & kết luận | **3** | Mỗi notebook có Tổng kết và Hạn chế (`02` mục 6, `05` phần Tổng kết). Có ứng dụng cho người mua: 177 tin đắt hơn hẳn, 155 tin rẻ hơn hẳn (`05` mục 8). **Chưa có mục khuyến nghị và kết luận chung** (GĐ8 ⬜). Chưa đối chiếu ngược về Q1–Q8 ở một chỗ | **4** | Tách rõ liên hệ với nhân quả, có diễn giải kinh tế, có hạn chế (`M2_REPORT_V1.md:130-134`, `M3_REPORT_DRAFT_V1.md:88-127`). Khuyến nghị chỉ có một dòng trên slide |
| 9 | Code & tái lập | **4** | **Dữ liệu ở mọi bước có trong repo**, requirements ghi đúng phiên bản, `random_state = 42`, `src/tao_abt.py` tự kiểm tra, `tools/kiem_tra_tien_do.py`, 6 notebook chạy hết không lỗi. Thiếu: test tự động (`tests/`), README hướng dẫn chạy, thứ tự chạy 01 → 06 chỉ ghi trong `../HANDOFF.md` (nằm ngoài repo) | **4** | Chia module, có CLI, seed tập trung (`configs/project_config.py:15`), 95 test, chế độ dữ liệu giả, MD5, đối chiếu chạy lại 18/18. Nhưng **không chạy lại được từ repo** vì thiếu dữ liệu |
| 10 | Tài liệu & trình bày | **2** | Tài liệu quá trình rất kỹ (`PIPELINE_DO_AN.md`, `PHAN_CONG_CONG_VIEC.md` có tên vai trò, `TIEN_DO.md`, `KICH_BAN_PHAN_TICH.md`). Nhưng **không có README, báo cáo, slide hay dashboard**, và chưa có danh mục tài liệu tham khảo | **3** | Có README và báo cáo Markdown theo chương, kịch bản slide, bộ câu hỏi vấn đáp 25 + 20 câu (`docs/Defense_QA_Playbook.md`). Không có PDF/DOCX/PPTX, không có tài liệu tham khảo |
| | **Tổng (/50)** | **39** | | **40** | |

### Kết luận

- **Tổng thể hai nhóm ngang nhau** (39 so với 40). Repo tham khảo nhỉnh hơn **vì đã có "bộ mặt" để nộp**: README, các chương báo cáo, kịch bản slide, bộ câu hỏi vấn đáp. Họ cũng có hệ thống mô hình rộng hơn (17 cấu hình, ablation) trên dữ liệu lớn gấp khoảng 130 lần.
- Repo tham khảo **tốt hơn ở**: tiêu chí 1 (câu hỏi gắn với đầu ra), 7 (ablation, phân tích sai số theo phân khúc), 8 (diễn giải kết luận) và 10 (README, báo cáo, kịch bản trình bày).
- Nhóm mình **tốt hơn ở** (cần giữ lại):
  - **Dữ liệu tự cào, có minh chứng đầy đủ và nằm trong repo.** Đây đúng là hướng điểm cao theo `NOTE DATASET.txt` ("tự thu thập… 8.5 – 10"). Repo tham khảo dùng một file có sẵn và không ghi nguồn.
  - **EDA có kiểm tra độ vững** theo đợt thu thập (`02` mục 5).
  - **Kiểm định đúng yêu cầu của thầy**: 3 hệ số tương quan, tự tách nhóm vào `f_oneway`, ANOVA 2 yếu tố. Có **kiểm tra giả định** (Levene, Jarque–Bera, Breusch–Pagan), là thứ repo tham khảo thiếu.
  - **Tái lập thật sự**: dữ liệu, phiên bản thư viện và mô hình đã lưu đều có trong repo.
  - **Trung thực về hạn chế của mô hình**, kể cả việc tập test đã bị nhìn một lần (`05` phần Tổng kết).

---

## 3. Phân tích khoảng trống (Bước 3)

### Tiêu chí 10 – Tài liệu & trình bày (2 so với 3): khoảng trống lớn nhất
- **Họ làm:** `README.md` ở gốc có kết quả chính, vai trò từng người và lệnh chạy. Báo cáo chia theo chương. `docs/Defense_QA_Playbook.md` liệt kê câu hỏi phản biện kèm câu trả lời.
- **Nhóm mình thiếu:** `DoAn_DS111/README.md` không có. Thư mục `bao_cao/` chưa có. Thứ tự chạy và lưu ý (Python 3.13) chỉ nằm ở `../HANDOFF.md` và `../CLAUDE.md`, mà hai file này **nằm ngoài repo GitHub** của nhóm.
- **Nên làm theo kiểu của nhóm mình:** viết README ngắn bằng tiếng Việt, gồm: đề tài và góc nhìn người mua, bảng số liệu chính lấy từ output đã chạy (1499 dòng, η² 0,342, R² 0,551/0,523), thứ tự chạy notebook 01 → 06 (hoặc `python src/tao_abt.py`), phân công TV1/TV2/TV3 kèm tên thật, và link tới `PIPELINE_DO_AN.md`. Bộ câu hỏi vấn đáp thì đã có sẵn ý trong cột "Ôn vấn đáp" của `PHAN_CONG_CONG_VIEC.md`, chỉ cần viết thành file hỏi–đáp.

### Tiêu chí 1 – Đặt vấn đề (3 so với 4)
- **Họ làm:** mỗi câu hỏi ghi rõ người phụ trách và file trả lời (`M2_ANALYSIS_PLAN.md:17-22`).
- **Nhóm mình thiếu:** Q1–Q8 (`02` ô 0) chưa ghi "trả lời bằng chỉ số nào, ở mục nào". Câu hỏi dự đoán giá (notebook 05) chưa nằm trong danh sách câu hỏi. Mục đặt vấn đề (GĐ0) chưa viết.
- **Nên làm:** một bảng "Câu hỏi → chỉ số → notebook/mục → câu trả lời ngắn". Dùng chính các con số đã có: Q1 → Spearman trong từng đợt (`02` mục 3.1, 5); câu hỏi dự đoán → R² test (`05` mục 6). Bảng này để ở README và ở mục 1 báo cáo. Kèm 1 đoạn lý do dùng 1499 dòng (vượt mức 200–500 thầy gợi ý), như đã nêu ở `PIPELINE_DO_AN.md` GĐ0.

### Tiêu chí 8 – Insight & kết luận (3 so với 4)
- **Họ làm:** tách liên hệ với nhân quả, diễn giải con số theo ngôn ngữ kinh tế (`M3_REPORT_DRAFT_V1.md:88-92`).
- **Nhóm mình thiếu:** phát hiện đang rải ở `02` mục 6, `03` phần Tổng kết, `05` phần Tổng kết. Chưa có mục khuyến nghị cho người mua và người bán.
- **Nên làm:** thêm notebook hoặc mục báo cáo "Tổng hợp và khuyến nghị". Trả lời từng Q1–Q8, mỗi câu 1–2 dòng có số. Viết khuyến nghị cho **người mua** (đúng góc nhìn đã chốt), ví dụ: điểm sao của sản phẩm có 1–9 đánh giá không đáng tin (`02` Q3); dùng tỉ số giá thật / giá dự đoán để lọc tin đáng xem lại (`05` mục 8). Mỗi khuyến nghị ghi rõ là liên hệ, không phải nhân quả.

### Tiêu chí 7 – Mô hình hoá (4 so với 5)
- **Họ làm:** ablation, tức bật/tắt từng bước tiền xử lý để đo ảnh hưởng tới điểm. Phân tích sai số theo dải giá và chỉ ra nhóm gây sai nhiều nhất (`M3_REPORT_DRAFT_V1.md:72-80, 104-120`).
- **Nhóm mình đang có một phần:** chuỗi M0 → M3 đã là kiểu "thêm dần biến". `GOP_Y_NOTEBOOK_04.md` có nhắc "sai số theo nhóm", nhưng notebook 05 chưa có bảng sai số theo phân khúc giá hay theo nhóm thương hiệu.
- **Nên làm (vừa sức, đúng mức Bài 05):**
  1. Bảng sai số trung vị % theo nhóm giá (ví dụ theo tứ phân vị giá) và theo nhóm thương hiệu, trên tập test. Mục đích là kiểm chứng câu "mô hình định giá thấp mẫu cao cấp" đang có ở phần Tổng kết của notebook 05.
  2. Bảng ablation nhỏ dùng CV theo shop trên train: bỏ cờ `has_*`, bỏ chặn phí ship, bỏ log. Mỗi dòng là một quyết định của nhóm. Không dùng tập test.

### Tiêu chí 5, 6 (bằng điểm nhưng có thể vượt)
- **Trực quan:** họ xuất hình 300 DPI và đánh số hình. Nhóm mình chưa xuất hình nào. Nên thêm một hàm `luu_hinh(ten)` gọi `savefig` vào `bao_cao/hinh/`, chỉ cho các hình sẽ đưa vào báo cáo.
- **Kiểm định:** hai bên đều chưa hiệu chỉnh khi làm nhiều phép kiểm định cùng lúc. Nhóm mình chạy 10 ANOVA ở notebook 03. Nên thêm cột p đã hiệu chỉnh Bonferroni (p × 10) và khoảng tin cậy 95% cho vài hệ số tương quan quan trọng (Fisher z, hoặc bootstrap có seed). Nếu làm được, nhóm mình **vượt** họ ở tiêu chí 6.

### Điểm repo tham khảo còn yếu, để nhóm mình vượt
| Điểm yếu của họ | Bằng chứng | Nhóm mình vượt bằng cách |
|---|---|---|
| Không có dữ liệu trong repo, không ghi nguồn gốc | `.gitignore`, `M1_REPORT_V1.md:7-9` | Đã có. Nên nêu rõ trong README và báo cáo: "toàn bộ số liệu kiểm chứng được từ repo" |
| Không kiểm tra giả định chuẩn và phương sai, không phát biểu H₀/H₁ | grep `shapiro`, `levene`, `breusch` trong `src/`: không tìm thấy | Đã có (`03` ô 15–18, `05` 4.2). Giữ lại và đưa vào báo cáo |
| Requirements không ghi đúng phiên bản | `requirements.txt:1-3` | Đã có |
| Không có báo cáo DOCX/PDF và slide PPTX | `docs/M2_DELIVERY_V1.md:15-16` | Nộp bản thật: DOCX/PDF và PPTX |
| Không có tài liệu tham khảo | – | Thêm danh mục ngắn: slide Bài 01–05, tài liệu scipy/statsmodels/scikit-learn đã dùng, trang Lazada |
| Siêu tham số cố định | `M3_REPORT_DRAFT_V1.md:63-67` | Đã có lưới 8 tổ hợp cho Gradient Boosting và chọn độ sâu cho cây (`06` mục 3–4) |
| Văn phong quảng bá ("vượt trội tuyệt đối") | `M3_REPORT_DRAFT_V1.md:22` | Giữ văn phong trung tính, mọi số lấy từ output |

---

## 4. Kế hoạch hành động (Bước 4)

Xếp theo mức ưu tiên. Trong cùng mức, việc ít công sức mà ảnh hưởng lớn đứng trước. Giờ công là ước lượng.

| # | Ưu tiên | Việc | File tạo/sửa | Giờ | Tiêu chí cải thiện |
|---|---|---|---|---|---|
| 1 | **Cao** | README cho repo: đề tài, câu hỏi, bảng số liệu chính (lấy từ output), thứ tự chạy, môi trường Python 3.13, phân công, cấu trúc thư mục | `README.md` (mới) | 1–1,5 | 10, 9, 1 |
| 2 | **Cao** | Bảng "Câu hỏi → chỉ số → mục → câu trả lời" cho Q1–Q8 và câu hỏi dự đoán giá | `README.md`, ô Markdown đầu `02_eda.ipynb` | 1 | 1, 8 |
| 3 | **Cao** | Sửa bảng đầu `scraper/README.md` (đang ghi 444 × 72, thực tế 1550 × 80) | `scraper/README.md` | 0,25 | 2 |
| 4 | **Cao** | Mục "Tổng hợp và khuyến nghị cho người mua", kèm phần hạn chế chung (liên hệ ≠ nhân quả, thiếu mẫu tai nghe chụp tai…) | `notebooks/07_tong_hop_khuyen_nghi.ipynb` hoặc mục báo cáo | 2–3 | 8 |
| 5 | **Cao** | Xuất các hình chính ra PNG (khoảng 10–12 hình), đánh số, dùng cho báo cáo và slide | thêm `savefig` trong `02`, `03`, `05`, `06`; thư mục `bao_cao/hinh/` | 1–1,5 | 5, 10 |
| 6 | **Cao** | Báo cáo 10 mục và slide (đã có kế hoạch ở GĐ8) | `bao_cao/` | 10–15 | 10, 1, 8 |
| 7 | Trung bình | Sai số trung vị % theo nhóm giá và nhóm thương hiệu trên test | `05_mo_hinh.ipynb` (sau mục 6) | 1–1,5 | 7 |
| 8 | Trung bình | Hiệu chỉnh Bonferroni cho 10 ANOVA, khoảng tin cậy 95% cho các hệ số tương quan chính | `03_tuong_quan_anova.ipynb` (B, A.3) | 1–1,5 | 6 |
| 9 | Trung bình | File hỏi–đáp vấn đáp, mỗi người khoảng 10 câu, lấy từ cột "Ôn vấn đáp" | `docs/hoi_dap_van_dap.md` | 2 | 10 |
| 10 | Trung bình | Bảng ablation nhỏ (bỏ cờ `has_*` / bỏ chặn phí ship / bỏ log), chỉ dùng CV theo shop trên train | `05_mo_hinh.ipynb` hoặc `06` | 2 | 7 |
| 11 | Thấp | Vài test tự động cho `src/dac_trung.py` (ví dụ: không có shop chung giữa train và test ở `tap_shop`, ABT không có NaN ở biến mục tiêu) | `tests/test_dac_trung.py` | 1,5–2 | 9 |
| 12 | Thấp | Danh mục tài liệu tham khảo | báo cáo, README | 0,5 | 10 |
| 13 | Thấp | Dashboard Power BI (GĐ7, đã có kế hoạch) | `dashboard/` | 6–10 | 5, 10 |

**Nên làm trước (ít công sức, ảnh hưởng lớn):** #1, #2, #3 và #5. Tổng khoảng 4 giờ, cải thiện tiêu chí 1, 2, 5, 9 và 10.
