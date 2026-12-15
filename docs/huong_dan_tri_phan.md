# Hướng dẫn phần việc GĐ8 của Trí Phan (để đưa cho Claude)

Soạn 15/12/2026; số cập nhật 15/12 sau khi nhóm loại tin Kinera (tập sạch 1498 dòng, notebook 01–06 đã chạy lại). Hạn nộp đồ án: **sáng 22/12**, thuyết trình **24/12**. Mọi việc dưới đây nằm trong `CHECKLIST.md` (việc B, E3, E5, E6, H, M, I1, I2).

## 0. Lấy code mới nhất (làm trước tiên)

Nhánh `Tri/Eda-anova` dừng ở 11/12, **không có** `CHECKLIST.md`, `docs/`, `bao_cao/`, dashboard, workbook. Làm việc trên nhánh mới tạo từ `main`:

```
git fetch origin
git switch -c tri-phan-bao-cao origin/main
```

Xong việc thì `git push -u origin tri-phan-bao-cao`, mở Pull request vào `main`. Ba commit cũ của `Tri/Eda-anova` (sửa notebook 03, bảng 15/25 cột) **không** nằm trong `main`; nhóm đã chọn không lấy, nên đừng merge nhánh đó.

Đọc nhanh: `README.md` (mục 3: câu hỏi Q1–Q9 kèm số), `CHECKLIST.md`, `docs/KE_HOACH_BAO_CAO_SLIDE.md` (mục 2: yêu cầu template; mục 3: dàn ý báo cáo).

Quy tắc chung: **không bịa số**. Mọi con số phải có trong output notebook (ghi kèm notebook/mục). Báo cáo tổng 5–10 trang, nên mỗi mục ngắn. Viết bằng Markdown trong `bao_cao/noi_dung/`; Claude của Trí Đào sẽ đổ vào template Word ngày 18/12.

---

## 1. Việc B – Tổng hợp và khuyến nghị cho người mua (hạn 15/12)

**File:** `bao_cao/noi_dung/muc5_3_khuyen_nghi.md` (mục 5.3 báo cáo, khoảng **nửa trang**).

**Là gì:** đồ án đứng ở **góc nhìn người mua** (README mục 1). Mục này gom phát hiện của notebook 02, 03, 05 thành lời khuyên dùng được khi mua tai nghe trên Lazada. Đây là phần "phân tích đề xuất" trong 4 loại phân tích của Bài 01. Repo tham khảo chỉ có 1 dòng khuyến nghị; nhóm mình làm kỹ hơn để ăn điểm.

**Cấu trúc gợi ý:**
1. Một đoạn mở: khuyến nghị dựa trên liên hệ thống kê, **không phải nhân quả**; dữ liệu cắt ngang 2 đợt (13/11 và 19/11/2026).
2. **5–6 khuyến nghị**, mỗi cái 1–2 câu: lời khuyên + con số làm căn cứ + nguồn. Ứng viên (kiểm lại từng số trong notebook trước khi dùng):

| Khuyến nghị | Căn cứ (số trong README mục 3 – phải kiểm lại trong notebook) | Nguồn |
|---|---|---|
| Xem **số đánh giá** trước khi tin điểm sao | 76% sản phẩm có 1–9 đánh giá đạt đúng 5,0 sao, so với 10% khi có từ 200 đánh giá | 02 mục 3.3; 03 A.4 |
| **Thương hiệu** là yếu tố đi cùng giá mạnh nhất | η² = 0,344; thương hiệu lớn đắt khoảng 2,3 lần hàng không thương hiệu (hệ số +131,4% trên train) (khi các yếu tố khác giữ nguyên) | 03 B; 05 mục 4.1 |
| **LazMall không có nghĩa là đắt hơn** | tương tác thương hiệu × LazMall có ý nghĩa (p < 0,0001) | 03 C.2 |
| Tên có **ANC / AI dịch** thì đắt hơn nhưng không bán chạy hơn; hàng **"mượn tên hãng lớn"** đắt hơn hàng thường mà bán kém | ANC 350 so với 219 nghìn; AI dịch 395 so với 207 nghìn; mượn tên: 54 sản phẩm, khoảng 365 nghìn, lượt bán trung vị 9,5 so với 27 (n nhỏ, chỉ gợi ý) | 02 mục 3.5 |
| **Giảm giá sâu** chưa chắc là hàng bán chạy | η² = 0,137 nhưng chủ yếu do một shop giảm đồng loạt 23%; bỏ shop đó còn 0,051 | 02 mục 3.4; 03 B |
| Dùng **tỉ số giá thật / giá dự đoán** để lọc tin đáng xem lại | 181 tin "đắt hơn hẳn" (≥ 2 lần), 155 tin "rẻ hơn hẳn" (≤ 0,5 lần); ngưỡng 2 lần vì sai số trung vị của mô hình khoảng 40% | 05 mục 8; dashboard trang 3 |

3. Một câu giới hạn: mô hình chỉ giải thích khoảng 56% biến động log giá (R² test 0,562), không thấy chất lượng thật hay hàng nhái; tin "đắt/rẻ hơn hẳn" là gợi ý xem kỹ, không phải kết luận bán sai giá.

---

## 2. Việc H – Gộp bộ hỏi–đáp vấn đáp (hạn 20/12)

**File gộp:** `docs/hoi_dap_van_dap.md`. Mục đích: cả nhóm ôn, vì thầy hỏi thẳng từng người để kiểm tra có hiểu không (`NOTE DATASET.txt`).

**Mỗi người viết 10 câu về phần mình** vào `docs/hoi_dap/hoi_dap_<ten>.md`:
- Trí Đào: **đã có** `docs/hoi_dap/hoi_dap_tri_dao.md` (11 câu: dashboard, workbook). Xem làm mẫu: mỗi câu trả lời 30–60 giây, có số, chỉ được chỗ kiểm chứng.
- Huy Lê: cào dữ liệu, captcha, làm sạch, thiếu dữ liệu / ngoại lai, EDA.
- Trí Phan: kiểm định + mô hình (danh sách gợi ý ở dưới).

**Trí Phan gộp** thành file chung:
- **Phần I – 5 câu ai cũng phải thuộc** (Trí Phan soạn), ví dụ:
  1. R² nghĩa là gì; sao báo thêm sai số trung vị theo %?
  2. Pearson, Spearman, Kendall khác nhau thế nào; sao phải dùng cả ba (yêu cầu của thầy)?
  3. ANOVA một yếu tố làm thế nào (tự tách nhóm, `stats.f_oneway`, so p với 0,05)?
  4. Vì sao dùng OLS làm mô hình chính và hộp đen để kiểm chứng?
  5. Rò rỉ dữ liệu là gì; nhóm tránh bằng cách nào?
- **Phần II** Huy Lê · **Phần III** Trí Phan · **Phần IV** Trí Đào (dán nguyên các file `docs/hoi_dap/*`).

**Câu hỏi gợi ý cho phần Trí Phan** (câu trả lời lấy từ notebook 03, 05, 06):
- p-value và F trong ANOVA đọc thế nào; η² khác p-value ở đâu?
- Vì sao có cặp biến Pearson và Spearman ngược dấu (điểm sao – lượt bán)? (03 A.4)
- Tukey HSD dùng khi nào? ANOVA hai yếu tố cho biết gì về tương tác thương hiệu × LazMall? (03 B.2, C.2)
- Levene và Kruskal–Wallis kiểm tra gì, sao cần?
- Đọc hệ số OLS trên log10 giá thành "% thay đổi giá" thế nào ((10^b − 1)·100)? (05 mục 4.1)
- VIF, Jarque–Bera, Breusch–Pagan, sai số chuẩn HC3 là gì; kết quả của M2c? (05 mục 4.2)
- CV ngẫu nhiên và CV theo shop khác nhau thế nào; sao chọn mô hình theo CV theo shop? (05 mục 3, 06)
- Vì sao giữ OLS dù Gradient Boosting có R² cao hơn? (hơn 0,025 ở CV theo shop, chưa tới ngưỡng 0,03 đặt trước – 06 mục 5)
- Phí ship bị chặn ở 100 nghìn để làm gì? (05 mục 3.4)
- Khung `BienSo` / `MauCongThuc` / `KhoCongThuc` đáp ứng yêu cầu "quản lý công thức, lưu công thức, OOP" của thầy thế nào? (`src/mo_hinh_gia.py`, 05 mục 1–2, 7)

---

## 3. Các việc khác của Trí Phan (tóm tắt)

| Việc | File | Hạn | Ghi chú |
|---|---|---|---|
| E3 Mục 3 Phương pháp (khoảng 1,5 trang) | `bao_cao/noi_dung/muc3_phuong_phap.md` | 15/12 | hình quy trình (Huy vẽ), 6 tiêu chí chất lượng, kiểm định, khung mô hình OOP, quy tắc chống rò rỉ; dàn ý ở `docs/KE_HOACH_BAO_CAO_SLIDE.md` mục 3 |
| E6 Mục 6 Kết luận (khoảng 10 dòng) + tài liệu tham khảo + phụ lục phân công | `bao_cao/noi_dung/muc6_ket_luan.md` | 16/12 | tài liệu tham khảo đúng style TLTK của template (sai bị trừ 1 điểm) |
| M Rà workbook sheet 08–11 | `bao_cao/Workbook_DS111_Lazada.xlsx` | 16/12 | sửa nội dung thì sửa script `tools/tao_workbook.py` rồi chạy lại, không sửa tay file Excel |
| E5 Mục 5.1–5.3 (kiểm định, mô hình, khuyến nghị) | `bao_cao/noi_dung/muc5_ket_qua.md` | 17/12 | 5.3 = việc B; mục 5.4 dashboard Trí Đào đã viết ở `muc5_4_dashboard_workbook.md` |
| Slide phần kiểm định + mô hình | gửi Huy gộp | 18–19/12 | dàn ý slide 10–13 ở kế hoạch mục 4; hình `bao_cao/hinh/hinh_07`–`hinh_12` |
| I1, I2 (tùy chọn) | notebook 05, 03 | 19/12 | chỉ làm khi phần chính đã xong |

Xong việc nào thì đổi `- [ ]` thành `- [x]` trong `CHECKLIST.md` và chạy `python tools/kiem_tra_tien_do.py` (mục 4 sẽ báo `QUÁ HẠN` hoặc `!!` nếu đã tick mà thiếu file).

---

## 4. Câu nhắn mẫu để dán cho Claude

> Mình là Trí Phan, nhóm đồ án DS111 (tai nghe Bluetooth Lazada). Đọc `docs/huong_dan_tri_phan.md`, `README.md` và `CHECKLIST.md` trong repo này. Giúp mình làm việc B trước: soạn bản nháp `bao_cao/noi_dung/muc5_3_khuyen_nghi.md`. Mọi con số phải kiểm lại trong output notebook 02, 03, 05 (ghi kèm nguồn), không được bịa số. Sau đó tới việc H.
