# Slide dashboard và kịch bản demo 5 phút (phần của Trí Đào)

Soạn ngày 13/12/2026. Số liệu lấy từ `dashboard/ket_qua_doi_chieu.csv` (đối chiếu 72/72) và output notebook 05. Slide làm theo `Template của thầy/Slides.pptx`; Huy Lê gộp vào file slide chung (việc G).

---

## A. Slide 14 – Dashboard Power BI (khoảng 50 giây)

**Tiêu đề:** Dashboard: người mua tự kiểm tra giá

**Nội dung trên slide (viết thành ý, không viết đoạn):**
- 3 trang, mỗi trang trả lời một nhóm câu hỏi: **Thị trường** → **Yếu tố đi cùng giá** → **Giá có hợp lý không?**
- Mô hình dữ liệu hình sao: 1 bảng sự kiện (1498 sản phẩm) + 8 bảng phân loại; Python xuất sẵn và tự kiểm tra khóa
- Đối chiếu DAX ↔ Python: **72/72 số khớp** (9 chỉ số × 8 ngữ cảnh lọc)
- Trang 3 lọc ra **181** tin "đắt hơn hẳn", **155** tin "rẻ hơn hẳn" (giá thật ≥ 2 hoặc ≤ 0,5 lần giá dự đoán)

**Hình:** `bao_cao/hinh/dashboard_trang3.png` (chiếm khoảng 2/3 slide).

**Lời nói (gợi ý):**
> "Phần dashboard trả lời câu hỏi của người mua: giá này có hợp lý không. Trang ba so giá thật với giá mô hình dự đoán ngoài mẫu, tức mỗi sản phẩm được chấm bởi một mô hình không học sản phẩm đó. Có 181 tin cao hơn gấp đôi mức dự đoán và 155 tin thấp hơn một nửa. Đây là gợi ý để xem kỹ, không phải kết luận bán sai giá. Để chắc dashboard đúng, nhóm cho chính Power BI tính 9 chỉ số ở 8 bộ lọc khác nhau rồi so với Python: khớp cả 72 số."

**Nếu thầy hỏi "thiết kế theo kỹ thuật nào":** xem `dashboard/THIET_KE_DASHBOARD.md` mục 7 và `docs/hoi_dap/hoi_dap_tri_dao.md`.

---

## B. Slide 16 – DEMO (chỉ có chữ "DEMO – 5 phút" như template)

### Chuẩn bị trước buổi thuyết trình (làm từ tối 23/12, kiểm lại sáng 24/12)

| Mở sẵn | Ở đâu / trạng thái |
|---|---|
| Power BI | `dashboard/DS111_Lazada_TaiNghe.pbix`, đang ở trang 1, **không chọn bộ lọc nào** |
| VS Code / Jupyter | `notebooks/05_mo_hinh.ipynb` đã chạy sẵn, cuộn tới **mục 7** (ô 38) |
| Terminal | ở thư mục gốc repo, đã gõ sẵn `python tools/doi_chieu_power_bi.py` (chưa Enter) |
| Excel | `bao_cao/Workbook_DS111_Lazada.xlsx`, đang ở sheet `00_Muc_luc` |
| Trình duyệt | có mạng (để bấm link Lazada ở trang 3); nếu không có mạng thì bỏ bước bấm link |
| Màn hình code | **chế độ sáng** (template yêu cầu) |

### Kịch bản (5 phút)

| Thời gian | Làm gì | Nói gì (ý chính) |
|---|---|---|
| 0:00–0:45 | Mở notebook 05 mục 7 (ô đã chạy) | Mô hình OLS M2c được lưu ra JSON (công thức, hệ số, trung vị để điền thiếu). Tải lại từ file và dự đoán lại trên toàn bộ dữ liệu: **khác mô hình gốc 0 đồng**. Đây là yêu cầu "lưu công thức, mô hình linh hoạt theo biến" của thầy |
| 0:45–1:15 | Mở nhanh `models/kho_cong_thuc.json` và `models/bang_thi_nghiem.csv` | Mỗi công thức là một đối tượng `MauCongThuc` có phiên bản; mỗi lần chạy ghi một dòng nhật ký thí nghiệm (17 dòng) |
| 1:15–2:15 | Power BI trang **Thị trường**: bấm bộ lọc **Thương hiệu lớn** | Thẻ đổi: **483** sản phẩm, giá trung vị **476.000 đ** (toàn bộ là 223.439 đ). Bỏ chọn, bấm **Đợt 1**: **441** sản phẩm, giá trung vị **105.180 đ**. Hai đợt khác nhau nên phân tích luôn kiểm tra theo đợt |
| 2:15–2:45 | Trang **Yếu tố đi cùng giá** | Sản phẩm có 1–9 đánh giá: khoảng 76% đạt đúng 5,0 sao; từ 200 đánh giá: khoảng 10%. Người mua nên xem số đánh giá trước điểm sao |
| 2:45–3:45 | Trang **Giá có hợp lý không**: bấm **đắt hơn hẳn (≥ 2 lần)**, chỉ vào bảng, bấm 1 link | 181 tin đắt hơn hẳn; ví dụ dòng đầu bảng. Bấm link mở đúng trang sản phẩm trên Lazada |
| 3:45–4:30 | Terminal: Enter `python tools/doi_chieu_power_bi.py` | Script hỏi thẳng Power BI đang mở, tính 9 chỉ số ở 8 bộ lọc, so với Python: **Khớp 72/72** |
| 4:30–5:00 | Excel: sheet `12_Mau_doi_chieu`, rồi `03_Nhat_ky_lam_sach` | 100 sản phẩm: giá trị thô (ví dụ "63 Đã bán") cạnh giá trị sạch (63). Nhật ký 43 bước làm sạch |

### Nếu có sự cố

- Power BI chậm hoặc treo: mở 3 ảnh `bao_cao/hinh/dashboard_trang1–3.png` và nói tiếp theo kịch bản.
- Script đối chiếu báo "Không thấy Power BI đang mở": Power BI chưa mở xong; đọc kết quả đã lưu ở `dashboard/ket_qua_doi_chieu.csv` (72 dòng, cột `khop` toàn "Có").
- Không có mạng: bỏ bước bấm link, chỉ vào cột `url`.

### Tập thử

- Lần 1: CN 20/12 (bấm giờ, cả nhóm xem).
- Lần 2: T4 23/12 (trên đúng laptop sẽ dùng để thuyết trình).
