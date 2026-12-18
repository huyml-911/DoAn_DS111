# Slide thuyết trình (Beamer, bản demo – phong cách slide UIT, cập nhật 18/12/2026)

- File nguồn: `Nhom30_Slide_demo.tex`; file xem: `Nhom30_Slide_demo.pdf` (26 slide: bìa, nội dung, 7 slide chuyển mục, 14 slide nội dung, cảm ơn, 2 dự phòng; 16:9).
- Phong cách theo slide UIT của Trí Đào ở môn CS114: viền xanh trên, tên trường + logo góc phải, nhãn cam (mục · người trình bày) trên tiêu đề xanh in hoa, chân trang 3 khối xanh đậm | xanh | cam (số trang), slide chuyển mục nền xanh. Màu `#1755A6`, `#F26828`, `#0E2F63`; font Calibri (máy không có thì dùng Carlito trong TeX Live), công thức Cambria Math (không có thì Latin Modern Math). Logo UIT ở `logo/`. Hình lấy thẳng từ `../bao_cao/hinh/`, không chép.
- Mọi số lấy từ bản gọn báo cáo `bao_cao/noi_dung_gon/` (đã rà với output notebook). Sửa số trên slide thì phải khớp báo cáo.
- Nhãn cam phía trên tiêu đề ghi **mục · người trình bày**: Huy (giới thiệu, dữ liệu, quy trình, thăm dò), Trí Phan (khung mô hình, kiểm định, mô hình, kết luận), Trí Đào (dashboard, demo).

## Biên dịch

```
cd slides
xelatex Nhom30_Slide_demo.tex
xelatex Nhom30_Slide_demo.tex
```

Chạy 2 lần (khung slide vẽ bằng TikZ overlay). `latexmk` lỗi nếu đường dẫn thư mục có dấu tiếng Việt (ví dụ `Đồ án`), khi đó gọi thẳng `xelatex` như trên. Overleaf: tải lên thư mục `slides/` và `bao_cao/hinh/` giữ nguyên cấu trúc, chọn trình biên dịch XeLaTeX.

## Cần nhóm góp ý trước 20/12

- Mỗi người đọc slide của mình (nhãn góc phải), sửa câu chữ cho dễ nói; không thêm số mới nếu chưa kiểm trong notebook.
- Bấm giờ: khoảng 10 phút cho 14 slide nội dung (Huy ~4 phút, Trí Phan ~4,5 phút, Trí Đào ~1 phút + demo 5 phút).
