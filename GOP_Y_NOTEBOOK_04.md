# Góp ý và bổ sung notebook 04 (chuẩn bị đặc trưng)

Người xem: Trí · Ngày: 06/12/2026
Gửi: Huy · Xem trên nhánh `Tri/bo-sung-04` (tách từ `cap-nhat-du-lieu-0512`, commit `1a54d00`)

Mọi con số dưới đây đều lấy từ output khi chạy notebook (Python 3.13, scikit-learn 1.7.2), không có số ước lượng.

---

## 1. Đánh giá chung: notebook 04 làm chắc, dùng được để làm mô hình

Mình đã chạy lại bản gốc của Huy. File `lazada_tai_nghe_abt.csv` ra **giống hệt từng byte** (1499 × 39). Những phần làm đúng và nên giữ:

- Điền khuyết đặt **trong Pipeline, chỉ học từ train**. File đặc trưng vẫn giữ ô trống và có các cờ `has_*`, đúng quy tắc 1 trong `PIPELINE_DO_AN.md`.
- Đã loại giá gốc (vì giá = giá gốc × (1 − % giảm)). Mỗi biến bị loại đều ghi lý do.
- Chia train/test có phân tầng theo thương hiệu × đợt. Hai tập cùng phân phối giá (KS p = 0,83), và chia trước mọi bước học từ dữ liệu.
- Không có VIF > 5. Đã tự phát hiện việc 82% sản phẩm test có shop xuất hiện ở train và đo lại bằng GroupKFold. Phần này làm tốt.
- Mình kiểm tra thêm phần dư theo đợt: trung bình −0,021 ở đợt 1 và +0,008 ở đợt 2. Như vậy việc không đưa `dot_thu_thap` vào đặc trưng là hợp lý.

## 2. Các vấn đề tìm thấy

| # | Vấn đề | Bằng chứng (số từ output) | Mức |
|---|---|---|---|
| 1 | **Một shop chiếm gần 1/5 dữ liệu.** Điểm trên test ngẫu nhiên sẽ lạc quan hơn thực tế. | `Prime Supply_Play Life` có 278/1499 dòng (18,5%); 5 shop lớn nhất chiếm 38,1%. Shop này dễ đoán hơn hẳn: sai số trung vị 22,3% so với 44,7% của các shop khác. | Cao |
| 2 | **Kết quả GroupKFold đổi theo phiên bản sklearn.** `GroupKFold` không xáo trộn nên cách chia phụ thuộc phiên bản. | Notebook ghi R² = 0,546; chạy lại với sklearn 1.7.2 ra 0,564. | Trung bình |
| 3 | **Thiếu `requirements.txt`.** Máy chưa cài `statsmodels` thì notebook lỗi ngay ô import đầu tiên. | `ModuleNotFoundError: No module named 'statsmodels'` (Python 3.13 trên máy Trí). | Trung bình |
| 4 | **Cờ khuyết của điểm sao bị sai.** Có 20 dòng mà `has_reviews = 1` nhưng `rating_score` trống. Các ô này bị điền điểm sao trung vị mà mô hình không biết đó là giá trị điền. | 20 dòng (19 ở đợt 2, 1 ở đợt 1). Từ điển dữ liệu lại ghi `has_reviews` là "có điểm sao". | Trung bình |
| 5 | **Bảng chọn đặc trưng (mục B) tính trên toàn bộ 1499 dòng**, gồm cả test. | Rò rỉ nhỏ, nhưng trái với nguyên tắc chỉ nhìn tập test một lần. | Thấp |
| 6 | **Giá trị đáng nghi chưa được kiểm tra trước khi đưa vào mô hình.** | Tin Kinera Verdandi giá 77,2 triệu, gấp 5,2 lần giá cao thứ hai. Tin này có giá gốc 100,3 triệu, 0 lượt bán, 0 đánh giá, shop thường gửi từ nước ngoài. 18 dòng mang nhãn "Không dây (TWS)" nhưng tên ghi chụp tai / over-ear (ví dụ AirPods Max 2). | Thấp – cần nhóm quyết |
| 7 | **Chưa nói rõ lượt bán / số đánh giá chỉ là liên hệ, không phải nhân quả.** | Bỏ hẳn nhóm "độ phổ biến" (lượt bán, đánh giá, điểm sao, % giảm) thì R² chỉ còn 0,580, so với 0,611 khi dùng đủ. | Ghi chú báo cáo |

Phí vận chuyển ≥ 500 nghìn có 80 dòng, nhưng chỉ đến từ 5 shop và giống nhau trong cùng shop. Nhiều khả năng đây là phí thật, nên **giữ nguyên**. Mình có thử lấy log của phí ship: R² giảm từ 0,611 xuống 0,592, nên không đổi.

## 3. Đã bổ sung gì (nhánh `Tri/bo-sung-04`)

**`src/dac_trung.py`**
- `has_rating = rating_score.notna()` thay `has_reviews` trong danh sách cờ. Thông tin "có đánh giá hay không" vẫn nằm trong `log_reviews = 0`, nên không mất gì. Đã thêm lý do vào `BIEN_LOAI`, giờ có 16 mục.
- `chia_theo_shop(abt)` tạo cột **`tap_shop`**: cả shop vào cùng một tập. Hàm dùng `StratifiedGroupKFold`, thử `random_state` từ 0 đến 99 rồi chọn fold có tỉ lệ dòng gần 20% nhất và cơ cấu thương hiệu × đợt gần với toàn bộ nhất. **Tiêu chí chọn không dùng giá.**
- `cv_theo_shop(...)`: CV theo shop, lặp 10 lần với các cách xếp shop vào fold khác nhau. Kết quả không còn phụ thuộc phiên bản sklearn.
- `vif(X)`: VIF tính bằng `LinearRegression` (VIF = 1/(1 − R²)), nên notebook 04 không cần `statsmodels` nữa.
- Hằng số `SHOP_LON = "Prime Supply_Play Life"`.

**`notebooks/04_chuan_bi_dac_trung.ipynb`**: cột `tap` vẫn giữ nguyên làm cách chia chính, các phần cũ chỉ cập nhật số.
- **A.2 (mới):** kiểm tra giá trị đáng nghi (giá cao nhất, phí vận chuyển, nhãn loại tai nghe). Mục này chỉ đánh dấu, không sửa dữ liệu.
- **B:** bảng liên hệ giờ chỉ tính trên 1199 dòng train. Thêm ghi chú "liên hệ ≠ nhân quả" cho lượt bán và số đánh giá.
- **C:** in bảng chéo `has_reviews` × `has_rating` (20 dòng lệch) và giải thích vì sao đổi cờ.
- **D.2 (mới):** mức tập trung theo shop, kèm cột `tap_shop`. Kết quả: train 1170 dòng / 264 shop, test 329 dòng (21,9%) / 70 shop, không dòng test nào có shop ở train.
- **F:** VIF tính bằng `dt.vif`. Thêm bảng R² độ vững và bảng sai số theo shop / đợt / thương hiệu (xem mục 4).
- **G:** xuất thêm cột `tap_shop`. Từ điển có `has_rating` và `tap_shop`. ABT giờ là 1499 × 40.

**Khác:** thêm `requirements.txt` (có `statsmodels` vì notebook 05 vẫn cần). Cập nhật dòng 6.2 và 6.3 trong `PIPELINE_DO_AN.md`.

## 4. Kết quả sau khi bổ sung (cross-validation 5 lần, chỉ trên train)

| Cách đánh giá | R² trung bình | Thấp nhất – cao nhất |
|---|---|---|
| Đầy đủ 28 đặc trưng, KFold ngẫu nhiên | **0,611** | 0,535 – 0,702 (giữa các fold) |
| Đầy đủ, **CV theo shop, lặp 10 lần** | **0,561** | 0,530 – 0,584 (giữa các lần lặp) |
| Đầy đủ, bỏ shop lớn nhất | 0,593 | 0,505 – 0,665 |
| Đầy đủ, bỏ giá ngoại lai | 0,625 | 0,590 – 0,653 |
| Bỏ lượt bán, đánh giá, điểm sao, % giảm | 0,580 | 0,507 – 0,682 |
| Chỉ nhóm thương hiệu | 0,356 | 0,257 – 0,423 |

- Sai số tính theo tiền: RMSE (log10) = 0,272. **Sai số trung vị là 38,5% giá**, tính theo chiều lớn hơn: đoán 100 nghìn mà giá thật là 138,5 nghìn hoặc 72,2 nghìn đều tính là sai 38,5%. Chỉ 57% sản phẩm bị đoán sai không quá 50%.
- Theo nhóm thương hiệu, thương hiệu lớn khó đoán nhất (RMSE 0,312); không thương hiệu là 0,242.
- Phân phối log giá giữa hai tập của `tap_shop` **có khác** (KS D = 0,101, p = 0,01), vì mỗi shop có mặt bằng giá riêng. Đây đúng là tình huống "gặp shop mới" cần kiểm tra.

## 5. Đề xuất cho notebook 05

1. Chọn công thức chỉ trên train (`tap`), và chỉ chạm vào test một lần ở cuối.
2. Báo cáo cả R² KFold lẫn R² CV theo shop (`dt.cv_theo_shop`, ghi dạng khoảng), và điểm trên test của cả `tap` lẫn `tap_shop`.
3. Thử thêm công thức chỉ giữ một trong hai `log_sold` / `log_reviews` (ρ = 0,84), và công thức có tương tác `brand_lazmall`.
4. Ứng dụng "giá có hợp lý không": ngưỡng cảnh báo phải đặt so với sai số trung vị khoảng 38,5%. Không thể nói tin đắt hơn dự đoán 20% là "đắt bất thường".
5. Không đọc hệ số của lượt bán / số đánh giá như quan hệ nhân quả.
6. `src/mo_hinh_gia.py` vẫn dùng log tự nhiên và tự điền trung vị, nên cần chuyển sang đọc ABT và dùng `dt.tao_bo_tien_xu_ly()` trong Pipeline.

## 6. Cần nhóm quyết định

- **Tin Kinera 77,2 triệu:** mở lại trang (cột `url` trong tập sạch, item_id 13333633810) để xem có phải giá thật không. Nếu không phải, bỏ ở notebook 01. Hiện tại tin này vẫn được giữ, có cờ `price_outlier = 1`.
- **18 nhãn "TWS" nhưng tên ghi chụp tai:** sửa ở notebook 01, hoặc ghi vào mục hạn chế. `product_group` chỉ liên hệ yếu với giá (η² = 0,011) nên ảnh hưởng tới mô hình nhỏ.
- **Có đưa `tap_shop` vào báo cáo không**, hay chỉ dùng như một kiểm tra phụ.

## 7. Cách lấy bản bổ sung về máy

Bản bổ sung đã merge vào nhánh `tridao-branch` (nhánh `Tri/bo-sung-04` đã xóa).

```
git fetch origin
git switch tridao-branch
git pull
python -m pip install -r requirements.txt
python src/tao_abt.py
```

`python src/tao_abt.py` (thêm sau, theo góp ý của Huy) chạy toàn bộ bước data engineering bằng một lệnh: tạo bảng đặc trưng, chạy kiểm tra tự động, ghi `data/data_model/lazada_tai_nghe_abt.csv` và `tu_dien_dac_trung.csv`. Notebook 04 gọi cùng các hàm trong `src/dac_trung.py` nên ra cùng một file (đã so từng byte). Muốn xem giải thích và biểu đồ thì chạy notebook:

```
cd notebooks
python -m jupyter nbconvert --to notebook --execute --inplace 04_chuan_bi_dac_trung.ipynb
```
