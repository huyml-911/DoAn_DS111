# So sánh mô hình trên thang R² và tinh chỉnh siêu tham số

Mọi con số lấy từ các file `paper/bang/bang_so_sanh_*.csv` và `bang_tuning_*.csv`; riêng số liệu phí vận chuyển ở mục 2.2 tính từ `data/data_model/lazada_tai_nghe_abt.csv`. R² tính trên log10(giá) trừ khi ghi khác.

## Kết quả chính

- Extra Trees đứng đầu ở cả hai bộ biến: R² nested CV 0,593 với 20 biến (bộ chính, bỏ `phi_ship_chan`) và 0,617 với 21 biến. OLS đạt 0,518 và 0,561.
- Theo quy tắc nhóm đặt trước (chỉ thay OLS nếu mô hình khác hơn ít nhất 0,03 R² ở CV theo shop), kết luận cũ "giữ OLS" **không còn đứng vững** ở cả hai bộ biến.
- Bằng chứng thống kê chưa chắc: sau hiệu chỉnh Holm, không mô hình nào hơn OLS có ý nghĩa ở mức 5% trên 20 hoặc 21 biến. Extra Trees có p Holm = 0,078 (20 biến) và 0,575 (21 biến).
- Tinh chỉnh lợi ít với mô hình tổ hợp (từ +0,017 đến +0,045 R² trên 20 biến, từ +0,009 đến +0,033 trên 21 biến).

## 1. Phương pháp thực nghiệm

**Dữ liệu và biến.** Dữ liệu gồm 1498 tin của 333 shop, không tin nào thiếu tên shop. Kết quả chính của paper dùng 20 biến: công thức M2c của đồ án bỏ `phi_ship_chan` (trưởng nhóm chốt ngày 29/12/2026, sau khi có số của cả hai bộ; lý do ở mục 2.2). Hai bộ để đối chiếu là 21 biến M2c và 28 biến ứng viên trước khi lọc. Việc điền khuyết, chuẩn hóa và mã hóa one-hot được học lại trong từng phần học của mỗi fold.

**Mô hình.** Có hai mốc: M0 (trung bình) và M1 (chỉ nhóm thương hiệu). Mười một mô hình còn lại gồm bốn mô hình tuyến tính (OLS, Ridge, Lasso, ElasticNet), SVR-RBF, cây quyết định và năm mô hình tổ hợp cây. Mười mô hình có siêu tham số đều được thử đúng 30 cấu hình: lưới đều trên thang log cho Ridge và Lasso, tìm ngẫu nhiên cho các mô hình khác. Danh sách 30 cấu hình cố định cho mọi fold. Random Forest và Extra Trees dùng 100 cây khi dò và 300 cây khi học lại.

**Giao thức chính: nested cross-validation theo shop.** Vòng ngoài chia shop thành 5 fold, lặp 5 lần với cách xáo trộn khác nhau (25 fold). Trong mỗi phần học, vòng trong lại chia 5 fold theo shop để chọn cấu hình có R² trung bình cao nhất. Mọi mô hình dùng cùng các fold. Chương trình dừng nếu một shop xuất hiện ở cả hai phía. Fold chia đều theo số shop chứ không theo số tin, nên phần chấm có từ 148 đến 702 tin.

**Giao thức phụ.** Hai tập giữ lại có sẵn là `tap` (1198/300, chia ngẫu nhiên) và `tap_shop` (1191/307, shop không trùng); siêu tham số được chọn riêng trong từng phần train.

**Kiểm định.** Mỗi mô hình được so với OLS theo cặp trên cùng 25 fold bằng corrected resampled t-test (Nadeau và Bengio, 2003). Phương sai của hiệu được nhân (1/25 + n_test/n_train), với tỉ lệ trung bình 0,273, vì các fold dùng chung dữ liệu học. Giá trị p được hiệu chỉnh Holm cho 10 so sánh trong mỗi bộ biến.

**Kiểm tra tái lập.** Mã mới cho lại cả 12 giá trị R² đã công bố ở notebook 06, khớp đến bốn chữ số thập phân (`bang_so_sanh_tai_lap_so_cu.csv`).

## 2. Kết quả

### 2.1. Bảng chính, 20 biến (Hình 3)

![Hình 3](hinh/fig_03_unified_r2_comparison_bo_phi_ship_vi.png)

| Mô hình | R² nested CV [KTC 95%] | SD 25 fold | R² mặc định | Tuning lợi | R² train | RMSE | MAE | Sai số trung vị | R² (VND)* | R² tap | R² tap_shop |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Extra Trees | **0,593** [0,459; 0,728] | 0,117 | 0,548 | +0,045 | 0,783 | 0,278 | 0,209 | 43,3% | 0,260 | 0,612 | 0,554 |
| Random Forest | **0,570** [0,440; 0,700] | 0,113 | 0,553 | +0,017 | 0,774 | 0,286 | 0,215 | 44,9% | 0,230 | 0,599 | 0,483 |
| Gradient Boosting | **0,564** [0,407; 0,722] | 0,136 | 0,538 | +0,027 | 0,798 | 0,286 | 0,215 | 44,9% | 0,229 | 0,639 | 0,468 |
| XGBoost | **0,563** [0,397; 0,728] | 0,143 | 0,527 | +0,036 | 0,868 | 0,286 | 0,213 | 45,3% | 0,214 | 0,627 | 0,365 |
| HistGradientBoosting | **0,552** [0,376; 0,727] | 0,152 | 0,526 | +0,026 | 0,852 | 0,290 | 0,217 | 46,8% | 0,236 | 0,589 | 0,443 |
| SVR-RBF | **0,550** [0,410; 0,691] | 0,122 | 0,545 | +0,005 | 0,687 | 0,293 | 0,213 | 43,1% | 0,161 | 0,573 | 0,438 |
| Ridge | **0,521** [0,401; 0,642] | 0,104 | 0,519 | +0,003 | 0,592 | 0,304 | 0,231 | 51,4% | 0,188 | 0,520 | 0,423 |
| ElasticNet | **0,519** [0,401; 0,638] | 0,103 | −0,050 | +0,569 | 0,592 | 0,304 | 0,232 | 51,4% | 0,189 | 0,521 | 0,430 |
| Lasso | **0,519** [0,396; 0,642] | 0,107 | −0,050 | +0,569 | 0,593 | 0,304 | 0,232 | 50,9% | 0,192 | 0,522 | 0,435 |
| OLS | **0,518** [0,391; 0,645] | 0,110 | 0,518 | – | 0,594 | 0,304 | 0,232 | 51,6% | 0,199 | 0,526 | 0,436 |
| Decision Tree | **0,460** [0,296; 0,625] | 0,142 | 0,136 | +0,324 | 0,619 | 0,321 | 0,242 | 54,0% | 0,185 | 0,498 | 0,450 |
| M1: chỉ brand_group | **0,299** [0,172; 0,426] | 0,110 | 0,299 | – | 0,346 | 0,370 | 0,294 | 81,4% | 0,091 | 0,288 | 0,254 |
| M0: trung bình | **−0,050** [−0,123; 0,024] | 0,064 | −0,050 | – | 0,000 | 0,457 | 0,370 | 114,6% | −0,070 | −0,000 | −0,000 |

### 2.1b. Bảng đối chiếu, 21 biến

| Mô hình | R² nested CV [KTC 95%] | SD 25 fold | R² mặc định | Tuning lợi | R² train | RMSE | MAE | Sai số trung vị | R² (VND)* | R² tap | R² tap_shop |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Extra Trees | **0,617** [0,504; 0,729] | 0,097 | 0,599 | +0,018 | 0,869 | 0,271 | 0,202 | 41,4% | 0,261 | 0,654 | 0,588 |
| Gradient Boosting | **0,606** [0,490; 0,723] | 0,101 | 0,598 | +0,009 | 0,848 | 0,275 | 0,207 | 43,9% | 0,256 | 0,684 | 0,466 |
| XGBoost | **0,599** [0,485; 0,713] | 0,099 | 0,566 | +0,033 | 0,889 | 0,277 | 0,207 | 44,5% | 0,225 | 0,687 | 0,398 |
| SVR-RBF | **0,592** [0,486; 0,699] | 0,092 | 0,595 | −0,003 | 0,733 | 0,281 | 0,206 | 42,1% | 0,165 | 0,624 | 0,440 |
| Random Forest | **0,589** [0,487; 0,691] | 0,088 | 0,580 | +0,009 | 0,825 | 0,282 | 0,213 | 45,0% | 0,231 | 0,706 | 0,504 |
| HistGradientBoosting | **0,583** [0,456; 0,709] | 0,109 | 0,568 | +0,015 | 0,866 | 0,282 | 0,212 | 44,3% | 0,223 | 0,665 | 0,482 |
| ElasticNet | **0,565** [0,479; 0,651] | 0,074 | −0,050 | +0,615 | 0,641 | 0,291 | 0,223 | 49,7% | 0,204 | 0,557 | 0,474 |
| Ridge | **0,564** [0,477; 0,651] | 0,075 | 0,562 | +0,002 | 0,640 | 0,291 | 0,223 | 49,5% | 0,193 | 0,557 | 0,464 |
| Lasso | **0,562** [0,475; 0,650] | 0,076 | −0,050 | +0,612 | 0,642 | 0,292 | 0,223 | 49,8% | 0,200 | 0,558 | 0,477 |
| OLS | **0,561** [0,470; 0,652] | 0,079 | 0,561 | – | 0,643 | 0,292 | 0,224 | 50,0% | 0,200 | 0,562 | 0,478 |
| Decision Tree | **0,445** [0,293; 0,598] | 0,132 | 0,221 | +0,225 | 0,654 | 0,326 | 0,245 | 54,1% | 0,174 | 0,577 | 0,447 |
| M1: chỉ brand_group | **0,299** [0,172; 0,426] | 0,110 | 0,299 | – | 0,346 | 0,370 | 0,294 | 81,4% | 0,091 | 0,288 | 0,254 |
| M0: trung bình | **−0,050** [−0,123; 0,024] | 0,064 | −0,050 | – | 0,000 | 0,457 | 0,370 | 114,6% | −0,070 | −0,000 | −0,000 |

RMSE và MAE tính trên log10(giá). Sai số trung vị là trung vị của 10^|e| − 1. Hai cột cuối là một lần chia duy nhất. (*) R² trên VND là **thang khác**, không so trực tiếp với các cột R² khác: vài tin giá rất cao chi phối thang này, và 10^(dự đoán log) gần với trung vị hơn là trung bình của giá.

Mô hình tổ hợp có R² train từ 0,774 đến 0,868 với 20 biến (0,825 đến 0,889 với 21 biến), cao hơn nhiều so với R² nested CV, nên vẫn học quá khớp sau khi tinh chỉnh. Bốn mô hình tuyến tính chỉ chênh 0,07 đến 0,08 giữa train và CV với 20 biến. Ridge, Lasso và ElasticNet gần như trùng OLS.

### 2.2. Hai bộ biến đặt cạnh nhau: có và không có phí vận chuyển

Ở shop lớn nhất (278 tin, 18,6% dữ liệu), phí vận chuyển chỉ có hai mức: 32.700 đồng (208 tin, giá trung vị 211.500 đồng) và 529.000 đồng (70 tin, giá trung vị 864.000 đồng). Tương quan Spearman giữa phí và giá là 0,74 ở shop này nhưng chỉ 0,02 ở các shop còn lại. `phi_ship_chan` vì vậy có thể tiết lộ mức giá.

| Mô hình | R² 21 biến (hạng) | R² 20 biến (hạng) | Hơn OLS, 21 biến | p / p Holm | ≥ 0,03 | Hơn OLS, 20 biến | p / p Holm | ≥ 0,03 | tap_shop 21 / 20 biến |
|---|---|---|---|---|---|---|---|---|---|
| Extra Trees | 0,617 (1) | 0,593 (1) | +0,055 [−0,003; 0,114] | 0,064 / 0,575 | Đạt | +0,075 [0,022; 0,129] | 0,008 / 0,078 | Đạt | 0,588 / 0,554 |
| Gradient Boosting | 0,606 (2) | 0,564 (3) | +0,045 [−0,020; 0,110] | 0,166 / 1,000 | Đạt | +0,047 [−0,024; 0,117] | 0,184 / 1,000 | Đạt | 0,466 / 0,468 |
| XGBoost | 0,599 (3) | 0,563 (4) | +0,038 [−0,015; 0,091] | 0,155 / 1,000 | Đạt | +0,045 [−0,027; 0,116] | 0,208 / 1,000 | Đạt | 0,398 / 0,365 |
| SVR-RBF | 0,592 (4) | 0,550 (6) | +0,031 [−0,029; 0,091] | 0,295 / 1,000 | Đạt | +0,032 [−0,015; 0,080] | 0,174 / 1,000 | Đạt | 0,440 / 0,438 |
| Random Forest | 0,589 (5) | 0,570 (2) | +0,028 [−0,031; 0,087] | 0,336 / 1,000 | Không | +0,052 [−0,005; 0,109] | 0,070 / 0,634 | Đạt | 0,504 / 0,483 |
| HistGradientBoosting | 0,583 (6) | 0,552 (5) | +0,021 [−0,034; 0,076] | 0,434 / 1,000 | Không | +0,034 [−0,046; 0,113] | 0,389 / 1,000 | Đạt | 0,482 / 0,443 |
| ElasticNet | 0,565 (7) | 0,519 (8) | +0,004 [−0,011; 0,018] | 0,592 / 1,000 | Không | +0,001 [−0,012; 0,014] | 0,816 / 1,000 | Không | 0,474 / 0,430 |
| Ridge | 0,564 (8) | 0,521 (7) | +0,003 [−0,011; 0,017] | 0,655 / 1,000 | Không | +0,003 [−0,008; 0,015] | 0,543 / 1,000 | Không | 0,464 / 0,423 |
| Lasso | 0,562 (9) | 0,519 (9) | +0,001 [−0,006; 0,008] | 0,725 / 1,000 | Không | +0,001 [−0,006; 0,008] | 0,700 / 1,000 | Không | 0,477 / 0,435 |
| Decision Tree | 0,445 (11) | 0,460 (11) | −0,116 [−0,228; −0,004] | 0,044 / 0,435 | Không | −0,058 [−0,145; 0,030] | 0,187 / 1,000 | Không | 0,447 / 0,450 |
| OLS | 0,561 (10) | 0,518 (10) | – | – | – | – | – | – | 0,478 / 0,436 |

- **Mức R²:** bỏ biến này làm R² nested CV của mọi mô hình trừ cây quyết định giảm từ 0,019 đến 0,046. Không mức giảm nào có ý nghĩa thống kê sau Holm.
- **Thứ hạng:** Extra Trees vẫn đứng đầu. Random Forest lên từ hạng 5 thành hạng 2 và SVR xuống từ hạng 4 thành hạng 6. Các mô hình tuyến tính vẫn đứng dưới nhóm này và cây quyết định vẫn đứng cuối trong các mô hình không phải mốc.
- **Quy tắc 0,03:** với 21 biến, bốn mô hình đạt ngưỡng (Extra Trees, Gradient Boosting, XGBoost, SVR). Với 20 biến có sáu mô hình, thêm Random Forest và HistGradientBoosting. Hướng kết luận không đổi và lợi thế của Extra Trees so với OLS còn tăng, từ +0,055 lên +0,075.
- **Ý nghĩa thống kê:** với 20 biến, KTC 95% chưa hiệu chỉnh của Extra Trees không chứa 0 (p = 0,008), nhưng p Holm = 0,078 vẫn trên 0,05.

**Quyết định (29/12/2026):** 20 biến là kết quả chính, 21 biến để đối chiếu.

### 2.3. Chọn mô hình

Đồ án cũ giữ OLS vì Gradient Boosting chỉ hơn 0,025 (0,597 so với 0,573, CV theo shop trên tap-train). Trên đủ 1498 tin, Gradient Boosting hơn 0,045. Tinh chỉnh không phải lý do chính: bản mặc định đã đạt 0,598, tức hơn OLS 0,036. Khác biệt có lẽ đến từ dữ liệu và cách chia fold, dù cấu hình Gradient Boosting cũ và mới cũng không giống hệt nhau. KTC của các hiệu rộng khoảng ±0,06, gấp đôi ngưỡng 0,03, nên quy tắc này dễ đổi kết luận khi đổi cách đo.

Cách phát biểu phù hợp với số liệu: Extra Trees là lựa chọn tốt nhất nếu mục tiêu là **dự đoán**, còn OLS vẫn hợp lý cho mục tiêu **giải thích** vì đọc được hệ số. Không nên viết "Extra Trees tốt hơn OLS có ý nghĩa thống kê", cũng không nên viết "hai mô hình tương đương", vì KTC còn chứa mức hơn tới 0,114.

Trên tập `tap_shop`, Extra Trees đạt 0,588 so với 0,478 của OLS, nhưng XGBoost (0,398) và Gradient Boosting (0,466) lại thấp hơn OLS. Một lần chia duy nhất không đủ để xếp hạng.

### 2.4. Tinh chỉnh siêu tham số, 20 biến (Hình 4)

![Hình 4](hinh/fig_04_hyperparameter_tuning_curves_bo_phi_ship_vi.png)

**Mức lợi so với giá trị mặc định** (25 fold ngoài, corrected resampled t-test, Holm cho 10 so sánh):

| Mô hình | R² mặc định | R² tuned | Mức lợi [KTC 95%] | p | p Holm | Số fold hơn |
|---|---|---|---|---|---|---|
| ElasticNet | −0,050 | 0,519 | +0,569 [0,462; 0,676] | < 0,001 | < 0,001 | 25/25 |
| Lasso | −0,050 | 0,519 | +0,569 [0,458; 0,680] | < 0,001 | < 0,001 | 25/25 |
| Decision Tree | 0,136 | 0,460 | +0,324 [0,130; 0,519] | 0,002 | 0,017 | 25/25 |
| Extra Trees | 0,548 | 0,593 | +0,045 [−0,015; 0,105] | 0,136 | 0,815 | 21/25 |
| XGBoost | 0,527 | 0,563 | +0,036 [−0,003; 0,074] | 0,067 | 0,468 | 21/25 |
| Gradient Boosting | 0,538 | 0,564 | +0,027 [−0,024; 0,077] | 0,289 | 1,000 | 20/25 |
| HistGradientBoosting | 0,526 | 0,552 | +0,026 [−0,013; 0,065] | 0,182 | 0,912 | 20/25 |
| Random Forest | 0,553 | 0,570 | +0,017 [−0,023; 0,057] | 0,392 | 1,000 | 18/25 |
| SVR-RBF | 0,545 | 0,550 | +0,005 [−0,033; 0,043] | 0,784 | 1,000 | 12/25 |
| Ridge | 0,519 | 0,521 | +0,003 [−0,007; 0,012] | 0,603 | 1,000 | 16/25 |

Không mức lợi nào của năm mô hình tổ hợp, SVR hay Ridge có ý nghĩa thống kê. Ba mức lợi lớn cần đọc đúng:

- Lasso và ElasticNet (+0,569): alpha mặc định bằng 1 quá lớn với thang log10, mọi hệ số bị ép về 0 và mô hình trở thành M0. Đây là lỗi của giá trị mặc định, không phải thành tích của tinh chỉnh.
- Cây quyết định (+0,324): cây mặc định không giới hạn độ sâu nên học thuộc phần học.

**Không gian tìm và giá trị được chọn:**

| Mô hình | Tham số | Khoảng tìm | Thang | Chọn trên tap-train | Chọn trên tap_shop-train | Phân bố qua 25 fold ngoài |
|---|---|---|---|---|---|---|
| Ridge | `alpha` | 1e-3 – 1e4 | log, lưới đều | 7,279 | 12,69 | trung vị 7,279; IQR 4,175 – 12,69; min 2,395, max 12,69 |
| Lasso | `alpha` | 1e-5 – 1 | log, lưới đều | 0,0005298 | 0,000161 | trung vị 0,0005298; IQR 0,0001083 – 0,000788; min 1e-05, max 0,002593 |
| ElasticNet | `alpha` | 1e-5 – 1 | log | 0,001445 | 0,001445 | trung vị 0,001445; IQR 0,0003619 – 0,009164; min 0,0003335, max 0,009164 |
| ElasticNet | `l1_ratio` | 0,05 – 1 | tuyến tính | 0,3267 | 0,3267 | trung vị 0,1428; IQR 0,09413 – 0,3267; min 0,09413, max 0,5441 |
| SVR-RBF | `C` | 1e-2 – 1e2 | log | 4,468 | 4,468 | trung vị 0,5343; IQR 0,5343 – 4,468; min 0,1754, max 4,468 |
| SVR-RBF | `gamma` | 1e-4 – 1 | log | 0,01203 | 0,01203 | trung vị 0,02802; IQR 0,01203 – 0,02802; min 0,009565, max 0,08288 |
| SVR-RBF | `epsilon` | 0,01 – 0,3 | log | 0,02887 | 0,02887 | trung vị 0,02693; IQR 0,02693 – 0,02887; min 0,01514, max 0,03022 |
| Decision Tree | `max_depth` | 2 – 15 | tuyến tính | 3 | 4 | trung vị 9; IQR 9 – 11; min 4, max 14 |
| Decision Tree | `min_samples_leaf` | 1 – 50 | tuyến tính | 4 | 22 | trung vị 28; IQR 22 – 40; min 7, max 49 |
| Decision Tree | `ccp_alpha` | 1e-5 – 1e-2 | log | 0,0002246 | 2,683e-05 | trung vị 0,0001886; IQR 1,494e-05 – 0,000416; min 1,05e-05, max 0,001129 |
| Random Forest | `max_depth` | không giới hạn, 5, 8, 12, 20 | rời rạc | 12 | 8 | 8: 18/25; 12: 6/25; 5: 1/25 |
| Random Forest | `min_samples_leaf` | 1 – 20 | tuyến tính | 7 | 4 | trung vị 4; IQR 3 – 4; min 2, max 7 |
| Random Forest | `max_features` | 0,1 – 1 | tuyến tính | 0,3169 | 0,5133 | trung vị 0,5133; IQR 0,3169 – 0,5133; min 0,1185, max 0,9447 |
| Extra Trees | `max_depth` | không giới hạn, 5, 8, 12, 20 | rời rạc | 12 | 8 | 8: 24/25; 12: 1/25 |
| Extra Trees | `min_samples_leaf` | 1 – 20 | tuyến tính | 7 | 4 | trung vị 4; IQR 3 – 4; min 2, max 5 |
| Extra Trees | `max_features` | 0,1 – 1 | tuyến tính | 0,3169 | 0,9184 | trung vị 0,7362; IQR 0,5133 – 0,7362; min 0,5133, max 0,9447 |
| Gradient Boosting | `n_estimators` | 50 – 600 | tuyến tính | 155 | 70 | trung vị 155; IQR 155 – 329; min 70, max 468 |
| Gradient Boosting | `learning_rate` | 0,01 – 0,3 | log | 0,02411 | 0,03575 | trung vị 0,02411; IQR 0,02411 – 0,02713; min 0,01317, max 0,07641 |
| Gradient Boosting | `max_depth` | 2 – 6 | tuyến tính | 5 | 6 | trung vị 5; IQR 4 – 5; min 4, max 6 |
| Gradient Boosting | `min_samples_leaf` | 1 – 30 | tuyến tính | 6 | 8 | trung vị 6; IQR 6 – 8; min 6, max 13 |
| Gradient Boosting | `subsample` | 0,6 – 1 | tuyến tính | 0,8271 | 0,6624 | trung vị 0,8271; IQR 0,8159 – 0,8271; min 0,6624, max 0,9085 |
| Gradient Boosting | `max_features` | 0,2 – 1 | tuyến tính | 0,4494 | 0,3467 | trung vị 0,3937; IQR 0,3591 – 0,4494; min 0,2362, max 0,4494 |
| HistGradientBoosting | `max_iter` | 50 – 600 | tuyến tính | 188 | 570 | trung vị 570; IQR 216 – 570; min 54, max 570 |
| HistGradientBoosting | `learning_rate` | 0,01 – 0,3 | log | 0,01019 | 0,01289 | trung vị 0,01289; IQR 0,01289 – 0,01483; min 0,01019, max 0,1131 |
| HistGradientBoosting | `max_leaf_nodes` | 4 – 63 | tuyến tính | 54 | 27 | trung vị 27; IQR 21 – 27; min 12, max 54 |
| HistGradientBoosting | `min_samples_leaf` | 5 – 60 | tuyến tính | 21 | 5 | trung vị 5; IQR 5 – 12; min 5, max 59 |
| HistGradientBoosting | `l2_regularization` | 1e-3 – 10 | log | 0,006235 | 1,617 | trung vị 1,617; IQR 0,02716 – 1,617; min 0,003009, max 2,753 |
| XGBoost | `n_estimators` | 50 – 600 | tuyến tính | 256 | 477 | trung vị 439; IQR 256 – 509; min 239, max 574 |
| XGBoost | `learning_rate` | 0,01 – 0,3 | log | 0,02389 | 0,0227 | trung vị 0,0227; IQR 0,02059 – 0,02411; min 0,01471, max 0,1755 |
| XGBoost | `max_depth` | 2 – 8 | tuyến tính | 4 | 5 | trung vị 5; IQR 5 – 5; min 4, max 8 |
| XGBoost | `min_child_weight` | 1 – 20 | tuyến tính | 9 | 7 | trung vị 4; IQR 1 – 9; min 1, max 10 |
| XGBoost | `subsample` | 0,6 – 1 | tuyến tính | 0,6102 | 0,6138 | trung vị 0,6138; IQR 0,6028 – 0,8271; min 0,6028, max 0,9269 |
| XGBoost | `colsample_bytree` | 0,4 – 1 | tuyến tính | 0,5416 | 0,5385 | trung vị 0,7627; IQR 0,5416 – 0,8995; min 0,4188, max 0,9456 |
| XGBoost | `reg_lambda` | 0,1 – 30 | log | 1,146 | 1,685 | trung vị 1,685; IQR 1,146 – 3,274; min 0,1551, max 16,47 |

Extra Trees chọn `max_depth` = 8 ở 24/25 fold. Cây quyết định kém ổn định: 12 cấu hình khác nhau được chọn qua 25 fold. Hình 4 đổi một tham số và giữ các tham số còn lại ở cấu hình được chọn nhiều nhất. Ridge và ElasticNet có hai cấu hình được chọn nhiều bằng nhau; khi đó lấy cấu hình có R² vòng trong trung bình cao hơn. Hình này chỉ để mô tả vì dùng chung các fold ngoài.

**Tham số nằm sát biên.** Một giá trị được tính là sát biên khi nằm trong 10% đầu hoặc cuối của khoảng tìm, theo thang tìm. Bảng dưới liệt kê các tham số sát một biên ở ít nhất 12/25 fold; số đếm của mọi tham số nằm ở các cột `so_fold_sat_bien_*` trong CSV.

| Mô hình | Tham số | Khoảng tìm | Biên | Số fold chọn giá trị sát biên | Số cấu hình thử sát biên |
|---|---|---|---|---|---|
| HistGradientBoosting | `learning_rate` | 0,01 – 0,3 | dưới | 17/25 | 4/30 |
| HistGradientBoosting | `min_samples_leaf` | 5 – 60 | dưới | 16/25 | 5/30 |
| ElasticNet | `l1_ratio` | 0,05 – 1 | dưới | 15/25 | 2/30 |
| HistGradientBoosting | `max_iter` | 50 – 600 | trên | 15/25 | 4/30 |
| XGBoost | `subsample` | 0,6 – 1 | dưới | 15/25 | 6/30 |
| XGBoost | `min_child_weight` | 1 – 20 | dưới | 12/25 | 5/30 |

- HistGradientBoosting: 15/25 fold chọn cùng một cấu hình, sát biên ở cả ba tham số (`max_iter` = 570, `learning_rate` = 0,0129, `min_samples_leaf` = 5). Vì các tham số đi cùng nhau, chưa biết tham số nào thật sự cần khoảng rộng hơn.
- XGBoost `subsample` và ElasticNet `l1_ratio` có thể nới xuống dưới. `min_child_weight` = 1 trùng giá trị mặc định của XGBoost.
- Mỗi mô hình chỉ thử 30 cấu hình, nên sát biên là dấu hiệu nên xem lại, chưa phải bằng chứng rằng nới khoảng sẽ tăng R².

**So với 21 biến.** Kết luận về ý nghĩa thống kê giống nhau. Trên 20 biến, mức lợi của năm mô hình tổ hợp lớn hơn (từ +0,017 đến +0,045, so với từ +0,009 đến +0,033). Hai mô hình nghiêng về cấu hình gọn hơn: Extra Trees có `max_depth` 8 ở 24/25 fold (21 biến: 11/25), Gradient Boosting có trung vị 155 cây (21 biến: 387). Bản 21 biến nằm ở `bang_tuning_sieu_tham_so.csv`, `bang_tuning_duong_cong.csv`, nhóm "tuned so với mặc định" của `bang_so_sanh_kiem_dinh_cap.csv` và hình `fig_04_hyperparameter_tuning_curves_vi`.

### 2.5. Mức lạc quan khi không chia theo shop

Cùng tap-train và cùng siêu tham số, chỉ khác cách chia fold (5 fold × 5 lần):

| Mô hình | CV ngẫu nhiên | CV theo shop | Chênh lệch |
|---|---|---|---|
| Extra Trees | 0,683 | 0,608 | +0,075 |
| Gradient Boosting | 0,704 | 0,615 | +0,089 |
| XGBoost | 0,706 | 0,605 | +0,101 |
| SVR-RBF | 0,674 | 0,614 | +0,061 |
| Random Forest | 0,722 | 0,585 | +0,137 |
| HistGradientBoosting | 0,686 | 0,589 | +0,096 |
| ElasticNet | 0,629 | 0,582 | +0,047 |
| Ridge | 0,630 | 0,584 | +0,046 |
| Lasso | 0,628 | 0,582 | +0,047 |
| Decision Tree | 0,554 | 0,385 | +0,169 |
| OLS | 0,628 | 0,582 | +0,046 |

Chia ngẫu nhiên cho R² cao hơn ở mọi mô hình, nhiều nhất ở cây quyết định và Random Forest. Siêu tham số ở đây được chọn trên chính tap-train, nên cột CV theo shop hơi lạc quan; bảng này chỉ dùng để đọc chênh lệch.

### 2.6. Độ nhạy với bước lọc biến (28 biến)

| Mô hình | R² 21 biến | R² 28 biến | Hiệu 21 − 28 [KTC 95%] | Hơn OLS (28 biến) | p Holm (28 biến) |
|---|---|---|---|---|---|
| OLS | 0,561 | 0,547 | +0,015 [−0,007; 0,036] | – | – |
| Ridge | 0,564 | 0,549 | +0,015 [−0,006; 0,037] | +0,002 | 0,736 |
| Random Forest | 0,589 | 0,592 | −0,002 [−0,021; 0,016] | +0,045 | 0,259 |
| Gradient Boosting | 0,606 | 0,605 | +0,001 [−0,030; 0,032] | +0,059 | 0,165 |
| XGBoost | 0,599 | 0,619 | −0,020 [−0,049; 0,010] | +0,072 | 0,023 |

Với 28 biến, OLS giảm nhẹ còn XGBoost tăng. XGBoost khi đó hơn OLS 0,072 (KTC 95% [0,023; 0,121], p Holm = 0,023 cho 4 so sánh). Ngoài hai mốc, đây là mô hình duy nhất khác OLS có ý nghĩa sau Holm trong ba bộ biến. Một cách hiểu là bước lọc biến theo hồi quy có lợi cho OLS. Bộ 28 biến vẫn chứa phí vận chuyển (chưa chặn trên), nên chịu cùng vấn đề ở mục 2.2.

## 3. Hạn chế

1. **Các tập test đã từng được xem.** `tap` và `tap_shop` đã dùng trong đồ án môn học, nên không phải lần kiểm tra độc lập. Nested CV cũng dùng lại toàn bộ dữ liệu này.
2. **Chọn biến nằm ngoài nested CV.** 21 biến M2c được chọn trên tap-train, tức trên phần lớn dữ liệu dùng để chấm. Mục 2.6 cho thấy ảnh hưởng nhỏ với RF và GB, nhưng không loại bỏ được thiên lệch.
3. **Phí vận chuyển** có thể tiết lộ giá (mục 2.2).
4. **Phân tích thêm sau khi thấy dữ liệu.** Bộ 20 biến được bổ sung khi đã phát hiện vấn đề phí vận chuyển, và được chọn làm kết quả chính sau khi thấy số của cả hai bộ. Quy tắc 0,03 đặt trước cho đồ án cũ, không phải cho giao thức mới này.
5. **Dữ liệu tập trung vào ít shop và fold không đều.** R² của từng fold dao động mạnh (OLS từ 0,337 đến 0,698). Corrected t-test là phép xấp xỉ, giả định tỉ lệ test/train ổn định.
6. **Ngân sách 30 cấu hình** mỏng với mô hình có 6 đến 7 tham số. Kết quả không chứng minh rằng tinh chỉnh kỹ hơn sẽ vô ích.
7. **Phạm vi:** một sàn, một loại sản phẩm, hai đợt thu thập trong tháng 11.

## 4. Chạy lại

```
python -X utf8 tools/tuning_va_so_sanh_r2_paper.py --n-jobs 8
python -X utf8 tools/ve_hinh_r2_paper.py
```

Chỉ tính lại các bảng tuning của 20 biến từ `bang_so_sanh_tung_fold.csv` (khoảng 3 phút với 4 tiến trình, không cần cache):

```
python -X utf8 tools/tuning_va_so_sanh_r2_paper.py --chi-duong-cong --n-jobs 4
```

Tính từ đầu mất khoảng 50 phút với 8 tiến trình trên máy 12 lõi đang dùng chung; có cache thì dưới 2 phút. Kết quả tất định: tính lại một fold của XGBoost, SVR và Gradient Boosting cho dự đoán trùng tuyệt đối.

| File trong `paper/bang` | Nội dung |
|---|---|
| `bang_so_sanh_mo_hinh_r2.csv`, `..._bo_phi_ship.csv` | Bảng chính cho 21 và 20 biến |
| `bang_so_sanh_tung_fold.csv` | Điểm từng fold, mọi giao thức, bản mặc định và tuned |
| `bang_so_sanh_du_doan_ngoai_mau.csv`, `..._bo_phi_ship.csv` | Dự đoán ngoài mẫu của từng tin ở mỗi lần lặp |
| `bang_so_sanh_kiem_dinh_cap.csv` | Hiệu, KTC, p, p Holm |
| `bang_so_sanh_do_nhay_28_bien.csv` | Độ nhạy 28 biến |
| `bang_tuning_sieu_tham_so_bo_phi_ship.csv`, `bang_tuning_duong_cong_bo_phi_ship.csv` | 20 biến: không gian tìm, giá trị được chọn, số fold sát biên; số liệu Hình 4 |
| `bang_tuning_loi_ich_bo_phi_ship.csv` | 20 biến: tuned so với mặc định, KTC, p, p Holm |
| `bang_tuning_sieu_tham_so.csv`, `bang_tuning_30_cau_hinh.csv`, `bang_tuning_duong_cong.csv` | 21 biến: không gian tìm, điểm của 30 cấu hình (chỉ có cho 21 biến), số liệu Hình 4 |

Hình chính (20 biến): `fig_03_unified_r2_comparison_bo_phi_ship_vi`, `fig_04_hyperparameter_tuning_curves_bo_phi_ship_vi` và bản `_en`. Bản đối chiếu 21 biến không có hậu tố `_bo_phi_ship`.

## Tài liệu tham khảo cho phương pháp

- Nadeau, C., Bengio, Y. (2003). Inference for the generalization error. *Machine Learning*, 52, 239–281.
- Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics*, 6, 65–70.
