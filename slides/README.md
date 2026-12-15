# Slide thuyết trình (Beamer, bản demo 16/12/2026)

- File nguồn: `Nhom30_Slide_demo.tex`; file xem: `Nhom30_Slide_demo.pdf` (17 slide chính + 2 slide dự phòng, 16:9).
- Theme `metropolis`, font TeX Gyre Heros (có sẵn trong TeX Live/MiKTeX, đủ dấu tiếng Việt). Hình lấy thẳng từ `../bao_cao/hinh/`, không chép.
- Mọi số lấy từ bản gọn báo cáo `bao_cao/noi_dung_gon/` (đã rà với output notebook). Sửa số trên slide thì phải khớp báo cáo.
- Góc phải trên mỗi slide ghi **người trình bày**: Huy (giới thiệu, dữ liệu, quy trình, thăm dò), Trí Phan (kiểm định, mô hình, kết luận), Trí Đào (dashboard, demo).

## Biên dịch

```
cd slides
xelatex Nhom30_Slide_demo.tex
xelatex Nhom30_Slide_demo.tex
```

Chạy 2 lần (nhãn người trình bày dùng TikZ overlay). `latexmk` lỗi nếu đường dẫn thư mục có dấu tiếng Việt (ví dụ `Đồ án`), khi đó gọi thẳng `xelatex` như trên. Overleaf: tải lên thư mục `slides/` và `bao_cao/hinh/` giữ nguyên cấu trúc, chọn trình biên dịch XeLaTeX.

## Cần nhóm góp ý trước 20/12

- Mỗi người đọc slide của mình (nhãn góc phải), sửa câu chữ cho dễ nói; không thêm số mới nếu chưa kiểm trong notebook.
- Bấm giờ: khoảng 10 phút cho 17 slide (Huy ~4 phút, Trí Phan ~4,5 phút, Trí Đào ~1 phút + demo 5 phút).
