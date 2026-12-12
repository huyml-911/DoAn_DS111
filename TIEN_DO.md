# Tiến độ công việc – Đồ án DS111 (tai nghe Bluetooth trên Lazada)

Nhật ký theo ngày, mục mới ở **trên cùng**. Mỗi mục: việc đã làm, kết quả có số liệu (lấy từ output notebook), việc còn lại.
Trạng thái tổng: `PHAN_CONG_CONG_VIEC.md` mục 1 và `PIPELINE_DO_AN.md` mục 6. Kiểm tra tự động: `python tools/kiem_tra_tien_do.py`.

---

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
