# Quy ước diagram và màu cho bài báo

Áp dụng cho mọi hình trong `paper/`. Code: `src/academic_style.py`. Số đo màu: `tools/kiem_chung_chuan_mau_paper.py`, kết quả ở `paper/bang/bang_kiem_dinh_he_mau_paper.csv` và `fig_00`. Các nguồn web được mở ngày 29/12/2026.

## 1. Nguyên tắc diagram

1. **Vẽ đúng khổ in.** Hình hai cột rộng 7,16 inch, một cột 3,5 inch. Vẽ khổ 14 inch rồi thu về 7,16 inch thì chữ 8 pt chỉ còn khoảng 4 pt.
2. **Chữ cuối cùng từ 7 pt, nét từ 0,8 pt.** Đây là mức sàn của nhóm. Nơi nộp có thể đòi cao hơn (mục 2).
3. **Mỗi khối tối đa ba dòng ngắn.** Tên script, danh sách từ khóa, thời gian nghỉ để ở caption hoặc phần viết.
4. **Hình khối có nghĩa cố định:**

| Ý nghĩa | Hình khối | Tên trong `diagram_node` |
|---|---|---|
| Bước xử lý | chữ nhật | `process` |
| Dữ liệu vào, ra | bình hành | `data` |
| Tập dữ liệu được lưu | trụ | `store` |
| Quyết định | thoi, mọi nhánh ra đều có nhãn | `decision` |
| Bản ghi bị loại | chữ nhật nét đứt, đặt bên phải | `exclusion` |

   Tiêu chuẩn về ký hiệu lưu đồ là ISO 5807:1985 [1]. Nhóm chưa đọc toàn văn vì phải mua, nên không ghi trong bài là "tuân thủ ISO 5807".

5. **Mũi tên chỉ đi ngang hoặc dọc**, không cắt khối, không cắt chữ, không vòng ra lề. `diagram_arrow` báo lỗi nếu có đoạn chéo.
6. **Hình phương pháp không chứa kết quả.** R², tên mô hình được chọn thuộc phần Kết quả.
7. **Tên hình nằm ở caption.** Trong hình chỉ có nhãn khung (a), (b).
8. **Gọi đúng tên phương pháp.** PRISMA 2020 là hướng dẫn báo cáo cho tổng quan hệ thống [2]. Dữ liệu của nhóm là tin rao bán, nên caption chỉ ghi "sơ đồ dòng kiểu PRISMA".

`check_diagram(fig)` tự kiểm bốn lỗi: chữ tràn khối, chữ chồng nhau, chữ ra ngoài hình, chữ dưới 7 pt. Mũi tên cắt khối thì vẫn phải xem bằng mắt.

## 2. Quy định của nhà xuất bản

| | IEEE | Elsevier | Springer (tạp chí) |
|---|---|---|---|
| Một cột | 3,5 in (88,9 mm) [3] | 90 mm [6] | 84 mm [8]* |
| Hai cột | 7,16 in (182 mm) [3] | 190 mm [6] | 174 mm [8]* |
| Cao tối đa | 8,8 in (220 mm) [4] | không nêu ở trang đã đọc | 234 mm [8]* |
| Ảnh màu, xám | trên 300 dpi [3] | từ 300 dpi [7] | chưa xác minh |
| Nét đen trắng (raster) | trên 600 dpi [3] | từ 1000 dpi [7] | chưa xác minh |
| Cỡ chữ | khoảng 9–10 pt ở khổ thật [4][5] | 7 pt; chỉ số trên, dưới từ 6 pt [6] | thường 8–12 pt [8]* |
| Font | Helvetica, Times New Roman, Arial, Cambria, Symbol [5] | không nêu ở trang đã đọc | Helvetica hoặc Arial [8]* |
| Không gian màu | không nêu ở trang đã đọc | ưu tiên RGB cho hình màu [7] | chưa xác minh |
| Nhúng font | nhúng, hoặc chuyển chữ thành nét [5] | không nêu ở trang đã đọc | chưa xác minh |

\* Máy chủ Springer trả lỗi 503 khi nhóm mở trang, nên các ô này lấy từ đoạn trích của công cụ tìm kiếm. Phải mở lại bằng trình duyệt trước khi dựa vào. Quy định riêng của tạp chí luôn được ưu tiên hơn bảng này.

Hệ quả cho hình của nhóm:

- `fig_00`, `fig_01`, `fig_02` dùng Arial 7,5–9 pt, rộng 7,16 inch. Mức này đạt quy tắc 7 pt của Elsevier nhưng **thấp hơn mức 9–10 pt mà IEEE khuyến nghị**. Nếu nộp IEEE thì tăng cỡ chữ và chiều cao hình.
- Nếu nộp Springer (174 mm) thì hình bị thu còn 95,7%, chữ 7,5 pt còn khoảng 7,2 pt.
- IEEE khuyên không chỉ dựa vào màu, dùng thêm hình dạng, và xem thử bản in xám [4]. Đây là lý do của mục 3.
- PDF đặt `pdf.fonttype = 42` để nhúng font TrueType. Đã kiểm: ba hình trên không chứa font Type 3. Nhóm chưa tìm được trang chính thức của IEEE nói về Type 3, nên không viện dẫn quy định đó.

## 3. Màu

### 3.1. Bảng màu theo vai trò

Tám màu gốc của Okabe và Ito [9], được Wong giới thiệu lại trên Nature Methods [10], trong đó nhóm bỏ vàng `#F0E442` khỏi chuỗi mặc định vì quá sáng trên nền trắng. Xám `#7F7F7F` do nhóm thêm; `#222222` thay cho đen.

| Vai trò | Màu | L* | Tương phản nền trắng | Đi kèm bắt buộc |
|---|---|---|---|---|
| OLS, dữ liệu, viền khối dữ liệu | xanh lam `#0072B2` | 46,0 | 5,19 | nét liền, marker tròn |
| Nhấn mạnh, p < 0,05, CV theo shop | đỏ cam `#D55E00` | 54,2 | 3,87 | hatch `//` hoặc marker vuông |
| Tổ hợp cây | lục lam `#009E73` | 57,7 | 3,42 | marker tam giác |
| Cây quyết định | cam `#E69F00` | 70,6 | 2,25 | marker thoi, viền đậm |
| SVR | tím hồng `#CC79A7` | 61,0 | 3,06 | marker tam giác ngược |
| Ridge, Lasso | xanh da trời `#56B4E9` | 69,8 | 2,31 | nét đứt, viền đậm |
| Không có ý nghĩa, mốc so sánh | xám `#7F7F7F` | 53,2 | 4,00 | marker rỗng |
| Chữ, trục | đen than `#222222` | 13,2 | 15,91 | |

L* là độ sáng cảm nhận CIE (0 là đen, 100 là trắng), tính từ độ sáng tương đối theo hệ số BT.709: Y = 0,2126 R + 0,7152 G + 0,0722 B, với R, G, B đã tuyến tính hóa. Tỉ lệ tương phản là (Y₁ + 0,05) / (Y₂ + 0,05). WCAG 2.1 đòi 4,5:1 cho chữ thường và 3:1 cho phần đồ họa cần thiết để hiểu nội dung [11]. Vì vậy **chỉ dùng xanh lam và đen than cho chữ**, còn cam và xanh da trời khi tô mảng phải có viền đậm.

### 3.2. Okabe–Ito không tự an toàn khi in xám

Hệ này được chọn cho người mù màu, không phải cho máy in đen trắng. Các cặp sát nhau nhất khi in xám:

| Cặp | Chênh L* |
|---|---|
| cam – xanh da trời | 0,8 |
| đỏ cam – xám | 1,0 |
| lục lam – tím hồng | 3,3 |

Khung (b) của `fig_00` cho thấy hai chuỗi đỏ cam và xám in ra không phân biệt được. Khung (c) là cùng số liệu, thêm hatch thì đọc được.

Màu xám nhóm thêm vào cũng làm yếu hệ màu với người mù màu lục: trong mô phỏng, lục lam và xám là cặp gần nhau nhất (khoảng cách CIELAB ΔE*ab = 9,6; cặp gần nhất không có xám là lục lam – tím hồng, 18,1). Vì vậy **không đặt lục lam cạnh xám mà chỉ phân biệt bằng màu**.

Cách xử lý là **mã hóa kép**: mỗi chuỗi có màu và thêm marker, hatch, kiểu nét hoặc nhãn trực tiếp. Dùng `MARKER_STYLES`, `HATCH_PATTERNS`, `LINE_STYLES`.

### 3.3. Colormap và mô phỏng

- Đại lượng một chiều: `cividis`, được tối ưu cho cả người nhìn màu bình thường và người mù màu đỏ–lục [12].
- Tương quan từ −1 đến 1: `RdBu_r`, tâm tại 0. Khi in xám, hai đầu đều tối nên không đọc được dấu; phải ghi số trong ô.
- Mô phỏng mù màu dùng ma trận của Machado, Oliveira và Fernandes, mức 1,0 [13]. Nhóm đã đối chiếu từng hệ số trong code với bảng của tác giả. Trang của tác giả không nói rõ ma trận áp trên RGB tuyến tính hay RGB có gamma; code áp trên RGB tuyến tính.

## 4. Cách dùng trong code

```python
import academic_style as acs
acs.apply_academic_rcparams(base_fontsize=8, font="Arial")
fig, ax = plt.subplots(figsize=(acs.DOUBLE_COL_WIDTH, 3.0), layout="constrained")
...
acs.save_academic_figure(fig, "paper/hinh/fig_XX", dpi=600, tight=False)   # giữ đúng khổ
```

`save_academic_figure` mặc định `tight=True`, tức cắt sát nội dung. Khi đó khổ file khác `figsize` và cỡ chữ khi in cũng đổi. Hình cuối cho bài báo nên dùng `tight=False`.

## 5. Checklist trước khi nộp hình

- [ ] Bề rộng file đúng 3,5 hoặc 7,16 inch (hoặc khổ của nơi nộp)
- [ ] Chữ nhỏ nhất đạt mức của nơi nộp, không dưới 7 pt
- [ ] Có bản PDF vector; bản PNG từ 300 dpi, hình nét từ 600 dpi
- [ ] In thử đen trắng, vẫn phân biệt được mọi chuỗi
- [ ] Không cặp nào chỉ phân biệt bằng màu
- [ ] Trục có tên và đơn vị; thanh sai số được giải thích trong caption
- [ ] Không có tiêu đề trong hình; một hình chỉ dùng một ngôn ngữ
- [ ] Mọi con số đọc từ file dữ liệu, không gõ tay

## 6. Hình cũ của đồ án vi phạm gì

Nhận xét từ các file trong `bao_cao/hinh/` và code vẽ trong notebook 02, 03, 05, 06.

| Hình | Vấn đề | Cách sửa |
|---|---|---|
| Tất cả | PNG 200 dpi, thấp hơn mức 300 dpi; tiêu đề nằm trong hình | Xuất PDF; chuyển tiêu đề xuống caption |
| `hinh_00` quy trình | Mọi bước cùng một hình khối; mũi tên chéo, có một mũi tên vòng xuống hàng dưới; chứa kết quả (R² 0,562; 181 tin đắt); câu hỏi khẩu ngữ; ghi "chạm test một lần", không còn đúng cho bài báo | Thay bằng `fig_01` và `fig_02` |
| `hinh_01` | Rộng 14,8 inch, chú giải 8 pt còn khoảng 3,9 pt khi thu về 7,16 inch | Vẽ lại đúng khổ, bớt khung |
| `hinh_03`, `hinh_04` | Ba nhóm thương hiệu chỉ khác màu; cam và lục có L* 59,7 và 63,6 | Thêm marker; hộp đã có nhãn trục thì bỏ màu |
| `hinh_07` heatmap | Rộng 21,8 inch, số trong ô 8 pt còn khoảng 2,6 pt; ba khung không cùng cỡ | Tách ba hình hoặc chỉ giữ một hệ số trong bài, còn lại vào phụ lục |
| `hinh_08` ANOVA | Trục −log10(p) làm nổi p rất nhỏ, không cho biết độ lớn ảnh hưởng; nhãn H1–H10 phải tra | Vẽ η² kèm tên biến |
| `hinh_10` hệ số | Có ý nghĩa hay không chỉ phân biệt bằng cam và xám (L* 59,7 và 56,7); tên biến là tên cột code | Điểm đặc và rỗng; đổi sang tên đọc được |
| `hinh_11` | Lẫn tiếng Anh và tiếng Việt ("Density", "Distribution plot") | Dùng một ngôn ngữ |
| `hinh_12` | Nhãn số đè lên thanh sai số; hai chuỗi chỉ khác màu | Dời nhãn, thêm hatch |

`hinh_09` làm đúng một điểm: hai chuỗi khác cả màu lẫn marker.

## Nguồn

1. ISO 5807:1985, Information processing — Documentation symbols and conventions… https://www.iso.org/standard/11955.html
2. Page M. J. và cộng sự (2021). The PRISMA 2020 statement. *BMJ* 372:n71. https://doi.org/10.1136/bmj.n71
3. IEEE Author Center, Resolution and Size. https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/resolution-and-size/
4. IEEE Author Center (hội nghị), Improve Your Graphics. https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/improve-your-graphics/
5. IEEE Author Center, File Formatting. https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/file-formatting/
6. Elsevier, Artwork sizing. https://www.elsevier.com/about/policies-and-standards/author/artwork-and-media-instructions/artwork-sizing
7. Elsevier, Artwork types. https://www.elsevier.com/about/policies-and-standards/author/artwork-and-media-instructions/artwork-types
8. Springer, Submission guidelines (ví dụ một tạp chí). https://link.springer.com/journal/11789/submission-guidelines (chưa mở được trực tiếp)
9. Okabe M., Ito K. Color Universal Design (bản 2002, sửa 2008). https://jfly.uni-koeln.de/color/
10. Wong B. (2011). Points of view: Color blindness. *Nature Methods* 8, 441. https://doi.org/10.1038/nmeth.1618
11. W3C, WCAG 2.1, tiêu chí 1.4.3 và 1.4.11. https://www.w3.org/TR/WCAG21/
12. Nuñez J. R., Anderton C. R., Renslow R. S. (2018). Optimizing colormaps with consideration for color vision deficiency to enable accurate interpretation of scientific data. *PLoS ONE* 13(7): e0199239. https://doi.org/10.1371/journal.pone.0199239
13. Machado G. M., Oliveira M. M., Fernandes L. A. F. (2009). A Physiologically-based Model for Simulation of Color Vision Deficiency. *IEEE TVCG* 15(6), 1291–1298. https://www.inf.ufrgs.br/~oliveira/pubs_files/CVD_Simulation/CVD_Simulation.html
