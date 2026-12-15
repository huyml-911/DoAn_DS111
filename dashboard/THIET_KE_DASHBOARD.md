# Dashboard Power BI – Tai nghe Bluetooth trên Lazada (GĐ7)

Người dựng: **Trí Đào** (checklist K1–K5). Dữ liệu, công thức DAX và bảng đối chiếu do Claude chuẩn bị (J1–J3).
File nộp: `dashboard/DS111_Lazada_TaiNghe.pbix`.

---

## 0. Chuẩn bị (5 phút)

1. Ở thư mục gốc repo, chạy:
   ```
   python src/xuat_power_bi.py
   ```
   Script in `Kiểm tra khóa: đạt` và ghi 13 file vào `dashboard/du_lieu/`.
   Nếu báo thiếu file thì chạy notebook 01, 03, 05, 06 trước.
2. Mở **Power BI Desktop**, tạo file trống, lưu ngay thành `dashboard/DS111_Lazada_TaiNghe.pbix`.
3. **Quan trọng – dấu thập phân:** file CSV dùng dấu chấm (`0.938`). Máy cài tiếng Việt hiểu dấu chấm là dấu ngăn nghìn, nên `0.938` có thể bị đọc thành `938`.
   Trước khi nạp dữ liệu: *File → Options and settings → Options → **Current File → Regional Settings** → Locale for import = **English (United States)***.
4. Nạp theme màu (trùng màu với hình trong báo cáo): *View → Themes → Browse for themes →* `dashboard/theme_ds111.json`.

## 1. Nạp dữ liệu

*Home → Get data → Text/CSV*, lần lượt chọn từng file trong `dashboard/du_lieu/` → **Transform Data** (không bấm Load ngay):

| Bảng | Việc cần làm trong Power Query |
|---|---|
| `Fact_SanPham` | Đổi kiểu `item_id` thành **Text**. Kiểm tra `price`, `gia_du_doan`, `ty_so_that_du_doan`, `rating_score`, `dat_5_sao` là **Decimal Number** (nếu thấy 938 thay vì 0,938 là quên bước 0.3) |
| `Dim_*` (8 bảng) | giữ nguyên |
| `Ref_*` (4 bảng) | giữ nguyên |

Bấm **Close & Apply**. Kiểm tra nhanh: `Fact_SanPham` có **1498 dòng**.

Mẹo (giống nhóm tham khảo, không bắt buộc): tạo tham số *Manage Parameters → New* tên `ThuMucDuLieu` = đường dẫn tới `dashboard\du_lieu`, rồi trong mỗi truy vấn sửa nguồn thành `File.Contents(ThuMucDuLieu & "\Fact_SanPham.csv")`. Khi đổi máy chỉ cần sửa một chỗ.

## 2. Mô hình dữ liệu (Star Schema)

Vào *Model view*, xóa các quan hệ Power BI tự đoán sai, rồi tạo đúng 8 quan hệ. Tất cả đều **một – nhiều (1:*)**, *Cross filter direction = **Single***:

| Từ (phía 1) | Tới (phía nhiều) |
|---|---|
| `Dim_ThuongHieu[brand_group]` | `Fact_SanPham[brand_group]` |
| `Dim_LoaiTaiNghe[product_group]` | `Fact_SanPham[product_group]` |
| `Dim_NoiGui[location_group]` | `Fact_SanPham[location_group]` |
| `Dim_Dot[dot_thu_thap]` | `Fact_SanPham[dot_thu_thap]` |
| `Dim_NhomGia[nhom_gia]` | `Fact_SanPham[nhom_gia]` |
| `Dim_NhomDanhGia[nhom_danh_gia]` | `Fact_SanPham[nhom_danh_gia]` |
| `Dim_MucGiam[muc_giam]` | `Fact_SanPham[muc_giam]` |
| `Dim_DanhGiaGia[danh_gia_gia]` | `Fact_SanPham[danh_gia_gia]` |

Các bảng `Ref_*` **không nối** với bảng nào: đó là kết quả tính sẵn trên toàn bộ dữ liệu. Visual dùng chúng phải có chú thích "không đổi theo bộ lọc".

**Sắp xếp đúng thứ tự:** ở mỗi bảng `Dim_*` (trừ `Dim_Dot`), chọn cột khóa → *Column tools → Sort by column → `thu_tu`*. Nếu không làm, "Q4: > 456k" sẽ đứng trước "Q1".

**Slicer luôn lấy cột của bảng Dim**, ví dụ `Dim_ThuongHieu[brand_group]`, không lấy cột cùng tên trong Fact.

Cột `url` của Fact: *Column tools → Data category = **Web URL***, để bảng ở trang 3 bấm mở được trang Lazada.

## 3. Measures (DAX)

Tạo bảng rỗng chứa measure: *Home → Enter data → đặt tên `_Measures` → Load*. Chọn bảng đó → *New measure*, dán từng công thức:

```DAX
Số sản phẩm = COUNTROWS ( Fact_SanPham )

Số shop = DISTINCTCOUNT ( Fact_SanPham[seller_name] )

Giá trung vị = MEDIAN ( Fact_SanPham[price] )

Lượt bán trung vị = MEDIAN ( Fact_SanPham[sold_num] )          -- ô trống (không hiện lượt bán) tự bị bỏ qua

Tổng lượt bán = SUM ( Fact_SanPham[sold_num] )

% LazMall = DIVIDE ( CALCULATE ( [Số sản phẩm], Fact_SanPham[is_lazmall] = 1 ), [Số sản phẩm] ) * 100

% đạt 5 sao = AVERAGE ( Fact_SanPham[dat_5_sao] ) * 100        -- chỉ tính sản phẩm có điểm sao

Số tin đắt hơn hẳn = CALCULATE ( [Số sản phẩm], KEEPFILTERS ( Fact_SanPham[danh_gia_gia] = "đắt hơn hẳn (≥ 2 lần)" ) )

Số tin rẻ hơn hẳn = CALCULATE ( [Số sản phẩm], KEEPFILTERS ( Fact_SanPham[danh_gia_gia] = "rẻ hơn hẳn (≤ 0,5 lần)" ) )

Tỉ số giá thật / dự đoán (trung vị) = MEDIAN ( Fact_SanPham[ty_so_that_du_doan] )

% lượt bán của nhóm =
DIVIDE ( [Tổng lượt bán], CALCULATE ( [Tổng lượt bán], ALLSELECTED ( Fact_SanPham[seller_name] ) ) ) * 100

Nhãn n = "n = " & FORMAT ( [Số sản phẩm], "#,0" )
```

Định dạng: `Giá trung vị` chọn *Whole number*, có dấu ngăn nghìn; các measure `%` chọn 1 chữ số thập phân.

Cho trang 2 (giá khi tên có / không có từ khóa), tạo bảng phụ bằng *Modeling → New table*:

```DAX
TuKhoa = DATATABLE ( "tu_khoa", STRING, "thu_tu", INTEGER,
    { { "Chống ồn (ANC)", 1 }, { "AI dịch", 2 }, { "Màn hình / LED", 3 }, { "Mượn tên hãng lớn", 4 } } )
```

rồi thêm 2 measure:

```DAX
Giá TV – có từ khóa =
SWITCH ( SELECTEDVALUE ( TuKhoa[tu_khoa] ),
    "Chống ồn (ANC)",    CALCULATE ( [Giá trung vị], Fact_SanPham[kw_anc] = 1 ),
    "AI dịch",           CALCULATE ( [Giá trung vị], Fact_SanPham[kw_ai_dich] = 1 ),
    "Màn hình / LED",    CALCULATE ( [Giá trung vị], Fact_SanPham[kw_man_hinh_led] = 1 ),
    "Mượn tên hãng lớn", CALCULATE ( [Giá trung vị], Fact_SanPham[name_mentions_big_brand] = 1 ) )

Giá TV – không có từ khóa =
SWITCH ( SELECTEDVALUE ( TuKhoa[tu_khoa] ),
    "Chống ồn (ANC)",    CALCULATE ( [Giá trung vị], Fact_SanPham[kw_anc] = 0 ),
    "AI dịch",           CALCULATE ( [Giá trung vị], Fact_SanPham[kw_ai_dich] = 0 ),
    "Màn hình / LED",    CALCULATE ( [Giá trung vị], Fact_SanPham[kw_man_hinh_led] = 0 ),
    "Mượn tên hãng lớn", CALCULATE ( [Giá trung vị], Fact_SanPham[name_mentions_big_brand] = 0 ) )
```

Lưu ý: so sánh "mượn tên hãng lớn" ở notebook 02 chỉ xét **hàng không thương hiệu**. Trên dashboard, đặt slicer thương hiệu = "Không thương hiệu" khi đọc dòng này.

## 4. Ba trang

Nguyên tắc chung:
- tiêu đề mỗi visual là **câu hỏi** hoặc **kết luận**;
- tooltip luôn có `Nhãn n`;
- đi từ trên xuống: **thẻ KPI → phân phối → so sánh nhóm → bảng chi tiết** (bố cục chữ Z);
- tối đa 5 màu mỗi trang, không dùng 3D;
- màu nhóm thương hiệu giữ cố định theo `Dim_ThuongHieu[mau]`.

### Trang 1 · Thị trường tai nghe Bluetooth trên Lazada (Q1, Q2, Q6)

| Vị trí | Visual | Trường | Tiêu đề gợi ý |
|---|---|---|---|
| Hàng trên | 5 thẻ (Card) | `Số sản phẩm`, `Số shop`, `Giá trung vị`, `Lượt bán trung vị`, `% LazMall` | – |
| Trái giữa | Column chart | Trục: `Dim_NhomGia[nhom_gia]`; Giá trị: `Số sản phẩm` | Giá phân bố thế nào? (4 nhóm bằng nhau theo tứ phân vị) |
| Phải giữa | Clustered column | Trục: `Dim_ThuongHieu[brand_group]`; Legend: `Fact_SanPham[is_lazmall]`; Giá trị: `Giá trung vị` | Thương hiệu lớn đắt hơn khoảng 3 lần; LazMall không có nghĩa là đắt hơn |
| Trái dưới | Bar chart, Top N = 10 | Trục: `Fact_SanPham[seller_name]`; Giá trị: `% lượt bán của nhóm` | Doanh số tập trung vào vài shop |
| Phải dưới | Bar chart | `Ref_PheuLamSach`: trục `buoc`, giá trị `so_dong` | Làm sạch: 1550 → 1498 dòng (bảng tĩnh, không đổi theo bộ lọc) |
| Cạnh trái | 4 slicer | `Dim_Dot[ten_dot]`, `Dim_ThuongHieu[brand_group]`, `Dim_LoaiTaiNghe[product_group]`, `Dim_NoiGui[location_group]` | – |

### Trang 2 · Yếu tố đi cùng giá và lượt bán (Q3, Q4, Q7, Q8)

| Visual | Trường | Tiêu đề gợi ý |
|---|---|---|
| Column chart | Trục: `Dim_NhomDanhGia[nhom_danh_gia]` (lọc bỏ "Chưa có điểm sao"); Giá trị: `% đạt 5 sao` | Ít đánh giá thì điểm 5,0 sao ít đáng tin |
| Column chart | Trục: `Dim_MucGiam[muc_giam]`; Giá trị: `Lượt bán trung vị` | Giảm giá sâu chưa chắc bán chạy hơn |
| Clustered bar | Trục: `TuKhoa[tu_khoa]` (sort theo `thu_tu`); Giá trị: `Giá TV – có từ khóa`, `Giá TV – không có từ khóa` | Tính năng ghi trong tên đi cùng mức giá nào? |
| Table | `Ref_ANOVA`: `Giả thuyết`, `eta2`, `p_value`, `ket_luan` | Kết quả ANOVA (tính trên toàn bộ, không đổi theo bộ lọc) |
| Slicer | như trang 1 (dùng *Sync slicers* để đồng bộ 3 trang) | – |

### Trang 3 · Giá này có hợp lý không? (cho người mua, Q9)

| Visual | Trường | Tiêu đề gợi ý |
|---|---|---|
| 3 thẻ | `Số tin đắt hơn hẳn`, `Số tin rẻ hơn hẳn`, `Tỉ số giá thật / dự đoán (trung vị)` | – |
| Scatter | X: `gia_du_doan`; Y: `price` (cả hai trục *Logarithmic scale*); Values (Details): `item_id`; Legend: `Dim_DanhGiaGia[danh_gia_gia]` | Giá thật so với giá mô hình dự đoán (ngoài mẫu) |
| Column chart | Trục: `Dim_DanhGiaGia[danh_gia_gia]`; Giá trị: `Số sản phẩm` | Bao nhiêu tin nằm ngoài khoảng bình thường? |
| Table | `name`, `seller_name`, `price`, `gia_du_doan`, `ty_so_that_du_doan`, `url`; slicer `Dim_DanhGiaGia` | Danh sách tin đáng xem lại |
| Bar chart | `Ref_HeSo_OLS`: trục `bien_ngan`, giá trị `pct_thay_doi_gia` (lọc bỏ `Intercept`, chỉ giữ `co_y_nghia_5pct` = True) | Yếu tố nào đi cùng giá? (% thay đổi giá, mô hình M2c) |
| Table | `Ref_SoSanhMoHinh`: `mo_hinh`, `cv_theo_shop`, `test_tap_r2`, `test_tap_shop_r2` | Vì sao giữ hồi quy tuyến tính? |

Ghi chú bắt buộc trên trang 3 (Text box): *"Giá dự đoán ngoài mẫu: mỗi sản phẩm được chấm bởi mô hình không học sản phẩm đó (5 phần, notebook 05 mục 8). 'Đắt/rẻ hơn hẳn' = tỉ số ≥ 2 hoặc ≤ 0,5. Đây là gợi ý để xem kỹ hơn, không phải kết luận tin đó bán sai giá."*

Hệ số trong `Ref_HeSo_OLS` là mô hình **huấn luyện lại trên toàn bộ 1498 dòng** (notebook 05 mục 7), nên hơi khác bảng hệ số **trên tập train** trong báo cáo (ví dụ thương hiệu lớn +126,9% so với +131,4%). Khi trình bày nói rõ điểm này.

## 5. Đối chiếu số với Python (K4)

Đây là câu trả lời chính khi thầy hỏi "làm sao biết dashboard đúng?".

**Cách tự động (đã làm 13/12/2026 trên dữ liệu 1499 dòng: khớp 72/72; phải chạy lại sau khi loại Kinera 15/12, chênh lớn nhất 0,00005 do Python làm tròn 4 chữ số):** mở dashboard trong Power BI Desktop rồi chạy
```
python tools/doi_chieu_power_bi.py
```
Script hỏi thẳng engine của Power BI đang mở (Analysis Services cục bộ, qua thư viện `Microsoft.PowerBI.AdomdClient.dll` có sẵn trong bộ cài), tính **đúng các measure DAX của dashboard** ở 8 ngữ cảnh lọc, so với số Python và ghi `dashboard/ket_qua_doi_chieu.csv`. Cách làm tay bên dưới để tham khảo, hoặc để kiểm vài số trước mặt thầy.

1. Thêm một trang ẩn tên `Đối chiếu`, đặt một **Table** gồm các measure: `Số sản phẩm`, `Số shop`, `Giá trung vị`, `Lượt bán trung vị`, `% LazMall`, `% đạt 5 sao`, `Số tin đắt hơn hẳn`, `Số tin rẻ hơn hẳn`, `Tỉ số giá thật / dự đoán (trung vị)`.
2. Lần lượt đặt bộ lọc theo từng ngữ cảnh trong `dashboard/doi_chieu_so_lieu.csv`:
   - Toàn bộ;
   - Đợt 1, Đợt 2;
   - LazMall = 1;
   - Loại = Không dây (TWS);
   - từng nhóm thương hiệu.
3. Chép file thành `dashboard/ket_qua_doi_chieu.csv`, điền cột `gia_tri_power_bi`. Cột `khop` ghi `Có` nếu chênh ≤ 0,01 (số đếm phải bằng tuyệt đối).
4. Mục tiêu: **72/72 khớp**. Nếu lệch, thường do: quên bước 0.3 (dấu thập phân), slicer lấy cột của Fact thay vì Dim, hoặc quan hệ đang để hai chiều.

Một vài giá trị đúng để thử nhanh (Toàn bộ): Số sản phẩm 1498 · Số shop 333 · Giá trung vị 223.439 · Lượt bán trung vị 25 · % LazMall 61,9 · % đạt 5 sao 44,1 · đắt hơn hẳn 181 · rẻ hơn hẳn 155.

## 6. Chụp ảnh cho báo cáo và slide (K5)

Mỗi trang để chế độ *View → Fit to page*, chụp toàn trang (Snipping Tool hoặc *File → Export → Export to PDF* rồi cắt), lưu:
`bao_cao/hinh/dashboard_trang1.png`, `dashboard_trang2.png`, `dashboard_trang3.png`.

## 7. "Dashboard thiết kế theo kỹ thuật nào?" (ôn vấn đáp)

| Thầy hỏi về | Trả lời ngắn |
|---|---|
| Mục tiêu | Goal – Metric – Key Result cho từng trang. Trang 1: hiểu thị trường (KPI: số SP, giá trung vị, % LazMall). Trang 2: yếu tố đi cùng giá/lượt bán (η², % đạt 5 sao). Trang 3: giúp người mua nhận ra tin giá bất thường (181 / 155 tin) |
| Bố cục | Chữ Z, từ tổng quan tới chi tiết; slicer đồng bộ 3 trang; mỗi visual trả lời một câu hỏi, tiêu đề là câu hỏi hoặc kết luận |
| Màu | Bảng màu cố định theo nhóm thương hiệu, **trùng với hình Python** trong báo cáo (theme `theme_ds111.json`); tối đa 5 màu; không 3D |
| Dữ liệu | Star Schema: 1 Fact (1498 sản phẩm), 8 Dim, quan hệ 1:* một chiều; bảng Ref tính sẵn không nối quan hệ. Python xuất và tự kiểm tra khóa (`src/xuat_power_bi.py`) |
| Độ tin cậy | Đối chiếu 9 measure × 8 ngữ cảnh = 72 số giữa DAX và Python (`ket_qua_doi_chieu.csv`) |
| Công cụ | Power BI Desktop, DAX, Power Query; Python (pandas) chuẩn bị dữ liệu; có dùng AI (Claude) hỗ trợ viết script xuất dữ liệu, gợi ý DAX và bố cục, còn nhóm tự dựng và kiểm tra |
| Giới hạn | Measure động là liên hệ trong bộ lọc, không phải nhân quả; dữ liệu cắt ngang 2 đợt (13/11 và 19/11/2026); giá dự đoán có sai số trung vị khoảng 46% |
