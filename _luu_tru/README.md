# Lưu trữ

Các file chuyển ra khỏi thư mục chính ngày 19/12/2026 để repo gọn hơn. Code chính (notebook, `src/`, `tools/` còn lại, `scraper/` còn lại) không đọc file nào ở đây. Mỗi file giữ nguyên đường dẫn con như vị trí cũ (ví dụ `_luu_tru/docs/...` trước đây là `docs/...`).

| Nhóm | Nội dung |
|---|---|
| Ghi chú nội bộ nhóm | `GOP_Y_NOTEBOOK_04.md`; `docs/`: nhắc việc, họp nhóm 14/12, hướng dẫn Trí Phan, kế hoạch báo cáo/slide, so sánh repo tham khảo, bản zip Trí Phan 15/12 |
| Tiện ích lúc cào | `scraper/`: bản scraper v1 (requests), script theo dõi Downloads, mở Chrome thủ công, theo dõi tiến độ |
| Rác của đợt cào | `data/raw/details_dom/`: file trạng thái (`*STATUS*`), hàng chờ (`hang_cho_*`), CSV sao lưu trước khi ghép/sửa, từ điển cũ bộ 444 |
| Dữ liệu mẫu cũ | `data/raw/lazada_tai_nghe_sample.csv` (49 dòng chạy thử) |
| Script chạy một lần | `tools/dung_dashboard_pbip.py`, `tools/sua_dashboard_lan2.py` (đã dựng xong dashboard), `tools/dinh_dang_docx.ps1` (bản cũ) |
| Script tạo file cho báo cáo (chuyển 19/12) | `tools/bang_mo_ta_du_lieu.py` → `bao_cao/so_lieu/`; `tools/ve_hinh_quy_trinh.py` → `hinh_00_quy_trinh.png`; `tools/tao_workbook.py` → `Workbook_DS111_Lazada.xlsx`; `tools/gop_bao_cao.py`, `tao_bao_cao_word.py`, `style_template.lua`, `ghep_bao_cao_word.ps1` → `Nhom30_Bao_cao.docx`; `tools/kiem_tra_tien_do.py` (kiểm tra tiến độ nội bộ) |
| Bản nháp gộp | `bao_cao/nhap/` (bao_cao_gop.md, bao_cao_gon.md – đầu ra trung gian của gop_bao_cao.py) |

Muốn chạy lại một script ở đây thì chuyển nó về đúng vị trí cũ trước (đường dẫn bên trong script tính theo vị trí cũ).
