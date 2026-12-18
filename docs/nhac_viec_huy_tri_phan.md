# Nhắc việc cho Huy và Trí Phan (Trí Đào gửi, cập nhật tối 15/12/2026)

**MỚI 16/12 – bản gọn của báo cáo (đọc trước 17/12):** báo cáo gộp dài khoảng 24 trang, template chỉ cho 5–10 trang, nên Claude đã rút gọn toàn bộ thành bản gọn ở `bao_cao/noi_dung_gon/` (thân bài sát 10 trang, đúng giới hạn của thầy; bảng 10 ANOVA chuyển xuống phụ lục; 12 hình). **Bản gọn là bản sẽ đổ vào Word.** Bản dài trong `bao_cao/noi_dung/` giữ nguyên để ôn vấn đáp. Mỗi người đọc phần mình trong bản gọn: Huy – `muc1_gioi_thieu.md`, `muc2_mo_ta_du_lieu.md`, `muc4_tham_do.md`; Trí Phan – `muc3_phuong_phap.md`, `muc5_ket_qua.md` (hai mục đầu), `muc6_ket_luan.md`. Muốn sửa thì sửa thẳng vào file bản gọn, nhưng **không làm dài thêm** (thân bài đã sát 10 trang, thêm một câu cũng có thể tràn sang trang 11) và giữ đúng số.

**MỚI 16/12 – slide bản demo:** `slides/Nhom30_Slide_demo.pdf` (LaTeX Beamer, nguồn `slides/Nhom30_Slide_demo.tex`, hướng dẫn `slides/README.md`). **18/12 đã làm lại theo phong cách slide UIT** (26 slide có slide chuyển mục). Nhãn cam phía trên tiêu đề ghi tên người trình bày: Huy – giới thiệu, dữ liệu, quy trình, 2 slide thăm dò; Trí Phan – khung mô hình, 3 slide kiểm định, 2 slide mô hình, kết luận; Trí Đào – dashboard và demo. Mỗi người xem slide của mình, góp ý hoặc sửa thẳng file `.tex` trước **19/12**, để 20/12 tập thuyết trình lần 1.

**MỚI 18/12 – đã có bản Word chính thức** `bao_cao/Nhom30_Bao_cao.docx` (đúng template của thầy: bìa, header/footer, thân bài 10 trang). Bản Word được tạo tự động từ bản gọn `bao_cao/noi_dung_gon/`, nên **muốn sửa thì sửa file `.md` trong bản gọn** (không sửa trực tiếp file Word), push lên, rồi báo Trí Đào chạy lại `python -X utf8 tools/tao_bao_cao_word.py` (cần Pandoc và Word). Hạn góp ý báo cáo: **19/12** (F2 – cả nhóm kiểm tra).

**Hạn chung:** nộp sáng **T3 22/12**, thuyết trình **T5 24/12**. Bản nháp đủ 6 mục trước **T5 17/12**. Ngày 18/12 Claude đổ toàn bộ `bao_cao/noi_dung/*.md` vào template Word, nên **mục nào chưa có trong repo trước tối 17/12 thì sẽ không có trong bản Word**.

**Trước khi làm gì cũng phải lấy bản mới nhất** (trong thư mục repo của bạn):

```
git checkout main
git pull origin main
```

Quy tắc: **dữ liệu bây giờ là 1498 dòng** (đã bỏ tin Kinera từ 15/12). Mọi con số phải lấy từ output notebook **sau khi pull**. Số cũ (1499 dòng, η² 0,342, M2c 19 biến, R² 0,551 / 0,523, 177 tin đắt) đều đã sai.

Cả hai bạn: **gửi Trí Đào số nhóm, họ tên, MSSV, ngành** (việc A1, đang quá hạn). Bạn có thể tự điền vào `docs/hop_nhom_14_12.md` mục 1 hoặc nhắn Zalo. Cần trước 18/12 để làm bìa.

---

## Huy Lê

Phần đã xong: mục 1, 2, 4, hình quy trình, rà sheet 00–07 và 12 của workbook. Cảm ơn Huy!

| Hạn | Việc | Ghi chú |
|---|---|---|
| **Ngay (16/12)** | **Đọc lại mục 1, 2, 4** (`bao_cao/noi_dung/muc1_gioi_thieu.md`, `muc2_mo_ta_du_lieu.md`, `muc4_tham_do.md`) | Ngày 15/12 Claude đã thay số theo 1498 dòng và bỏ câu tham khảo [2] (nhóm chốt A6). Huy cần đọc để hiểu và trả lời được khi thầy hỏi. |
| **17/12** | **E7: rà số mục 5.1–5.3 của Trí Phan** (`muc5_ket_qua.md`, `muc5_3_khuyen_nghi.md`) | So từng số với output notebook 03, 05, 06. Thấy sai thì ghi lại và báo nhóm. |
| **18/12** | Slide phần dữ liệu + EDA | Dàn ý ở `docs/KE_HOACH_BAO_CAO_SLIDE.md` mục 4; hình `bao_cao/hinh/hinh_00`–`hinh_06`. |
| **20/12** | **10 câu hỏi–đáp phần mình** → `docs/hoi_dap/hoi_dap_huy.md` | Chủ đề: cào dữ liệu, captcha, làm sạch, thiếu dữ liệu / ngoại lai, EDA. Làm mẫu theo `docs/hoi_dap/hoi_dap_tri_dao.md` (mỗi câu trả lời 30–60 giây, có số, chỉ được chỗ kiểm chứng). |
| **20/12** | **G: gộp slide** của 3 người → `bao_cao/<tên nhóm>_Slide.pptx` | Khoảng 15 slide, 10 phút; thống nhất giao diện. Slide dashboard của Trí Đào ở `docs/slide_va_demo_tri_dao.md`. |
| **21/12** | **N4: kiểm tra tên file nộp** | Tên file bắt đầu bằng tên nhóm, không nén; data > 50 MB thì để link Drive. Kiểm tra 15/12: chưa có file nộp nào (báo cáo .docx/.pdf, slide .pptx đều chưa tạo), nên làm khi các file này xong (khoảng 21/12). Cần biết **số nhóm** để đặt tên. |
| 23/12 | Tập lần 2 + vấn đáp chéo | Đọc toàn bộ báo cáo trước buổi này. |

---

## Trí Phan

Bản bạn gửi qua Zalo 15/12 viết tốt, nhưng **dùng số liệu cũ (1499 dòng)**. Claude đã thay toàn bộ số theo 1498 dòng và tách thành 2 file. Bản gốc của bạn giữ nguyên ở `docs/tri_phan_zip_15_12/`.

### Việc 1 – Đọc lại phần đã sửa (ngay, 16/12)

File: `bao_cao/noi_dung/muc5_ket_qua.md` (5.1–5.2) và `bao_cao/noi_dung/muc5_3_khuyen_nghi.md` (5.3). Những chỗ **thay đổi ý**, không chỉ đổi số, bạn phải hiểu để trả lời thầy:

1. **Lý do giữ OLS đã đổi.** Câu cũ "OLS có sai số trung vị % thấp nhất (37,5%)" không còn đúng. Với shop mới (`tap_shop`), OLS sai 61,3%, Gradient Boosting 55,7%, Random Forest 47,5%. Lý do bây giờ:
   - Gradient Boosting chỉ hơn OLS **0,025** ở CV theo shop (0,597 so với 0,573), chưa tới ngưỡng 0,03 đặt trước;
   - OLS có R² trên shop mới cao nhất (0,478; RF 0,474; GB 0,425);
   - OLS đọc được bằng hệ số.
2. **Tham số mô hình cây:** cây quyết định chọn **độ sâu 7, 45 lá** (không phải sâu 5, 26 lá); Gradient Boosting chọn **300 cây, tốc độ học 0,05, sâu 3** (không phải 100 cây, 0,10). Dòng GB và RF trong bảng 2 cũ của bạn không khớp notebook nào trên `main` (có thể bạn lấy từ nhánh `Tri/Eda-anova`). Bảng mới lấy từ notebook 05, 06 và `Model/so_sanh_3_mo_hinh.csv`.
3. **ANOVA hai yếu tố C.2:** ảnh hưởng chính của LazMall **nay có ý nghĩa** (p = 0,020, trước là 0,051). Ở thương hiệu lớn LazMall và shop thường không khác (p = **0,39**, trước ghi 0,86). Tương tác chỉ có ý nghĩa ở đợt 1.
4. **Nested CV** theo shop là 0,528 (0,482 – 0,571); test `tap_shop` 0,478 nằm **dưới** mức này, không còn "khớp sát" như câu cũ.
5. Hệ số OLS đổi: thương hiệu lớn +131,4%, mượn tên +116,3%, bảo hành ≥ 12 tháng +57,3%, Bluetooth +20,0%, ANC +19,1%, % shop tích cực +8,8%/điểm. "+21,2% giao đúng hạn" cũ là sai biến: bây giờ là cờ "có khai % giao đúng hạn" +22,2%, còn mỗi điểm % giao đúng hạn thì −1,2%.
6. Khuyến nghị: bỏ câu "shop trong nước có độ tin cậy cao hơn" (notebook chỉ cho thấy **lượt bán** cao hơn, và đó là liên hệ). Thêm câu giới hạn mô hình (R² 0,562).
7. Hình: dùng hình mới trong `bao_cao/hinh/` (vẽ lại 15/12), **không dùng 6 hình trong zip** vì vẽ trên dữ liệu cũ.

Muốn sửa lời văn thì cứ sửa thẳng vào 2 file trên, nhưng **giữ số** (hoặc kiểm lại trong notebook nếu đổi).

### Việc 2 – Phần còn thiếu

| Hạn | Việc | File | Ghi chú |
|---|---|---|---|
| **16/12: đọc lại** (bạn đã đẩy lên 20:15 ngày 15/12; Claude thay số 1498 dòng vào `bao_cao/noi_dung/muc3_phuong_phap.md`) | **E3: Mục 3 Phương pháp** (khoảng 1,5 trang) | `bao_cao/noi_dung/muc3_phuong_phap.md` | Hình quy trình (Huy vẽ: `bao_cao/hinh/hinh_00_quy_trinh.png`), 6 tiêu chí chất lượng, kiểm định, khung mô hình, quy tắc chống rò rỉ. Dàn ý: `docs/KE_HOACH_BAO_CAO_SLIDE.md` mục 3. |
| **16/12: đọc lại** (đã có `bao_cao/noi_dung/muc6_ket_luan.md`; phụ lục phân công đã sửa theo việc thật của từng người, bạn kiểm tra lại phần của mình) | **E6: Mục 6 Kết luận** + tài liệu tham khảo + phụ lục phân công | `bao_cao/noi_dung/muc6_ket_luan.md` | Không ghi tham khảo repo nhóm khác (nhóm chốt A6). |
| **16/12** | **M: rà sheet 08–11** của workbook | `bao_cao/Workbook_DS111_Lazada.xlsx` | Sheet mô hình; Huy đã rà các sheet còn lại. |
| **17/12** | **E7: rà số mục 1, 2, 4 của Huy** | `muc1_…`, `muc2_…`, `muc4_…` | So với output notebook 01, 02. |
| **18–19/12** | Slide phần kiểm định + mô hình, gửi Huy gộp | – | Dàn ý slide 10–13 ở kế hoạch mục 4; hình `hinh_07`–`hinh_12`. |
| **20/12** | **Ôn bộ hỏi–đáp phần kiểm định + mô hình** | `docs/hoi_dap/hoi_dap_kiem_dinh_mo_hinh.md`, `docs/hoi_dap_van_dap.md` | Từ 15/12 **Trí Đào làm thay** việc H (soạn 10 câu phần kiểm định, mô hình và gộp cả nhóm). Trí Phan đọc kỹ để tự trả lời được khi thầy hỏi. |
| – | I1, I2 (tùy chọn) | `notebooks/07_…` | Từ 15/12 **Trí Đào làm thay**. Trí Phan đọc kết quả để biết. |

**Cách gửi bài:** tốt nhất là push lên `main` (`git add …`, `git commit -m "…"`, `git push origin main`; bị từ chối thì `git pull --rebase origin main` rồi push lại). Nếu không push được thì gửi Trí Đào file `.md` qua Zalo như lần trước, nhưng **phải viết trên bản đã pull** để số đúng 1498 dòng.

Hướng dẫn đầy đủ (có câu nhắn mẫu để dán cho Claude): `docs/huong_dan_tri_phan.md`.
