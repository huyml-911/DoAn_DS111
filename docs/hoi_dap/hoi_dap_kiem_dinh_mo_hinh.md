> Trí Đào soạn thay Trí Phan (15/12/2026); Trí Phan đọc để trả lời được phần mình.

# Hỏi – đáp vấn đáp: phần kiểm định và mô hình (notebook 03, 05, 06)

Mỗi câu trả lời 30–60 giây, có số và chỉ được chỗ kiểm chứng. Số lấy từ output notebook hiện tại (dữ liệu 1498 dòng, đã bỏ tin Kinera 15/12), `bao_cao/bang/*.csv` và `Model/so_sanh_3_mo_hinh.csv`. Báo cáo tương ứng: mục 5.1–5.3 (`bao_cao/noi_dung/muc5_ket_qua.md`, `muc5_3_khuyen_nghi.md`). Mẹo khi bị hỏi: nói kết luận trước, một hai con số, rồi chỉ chỗ mở notebook.

---

**1. Sao nhóm báo cả Pearson, Spearman và Kendall? Có cặp nào ba hệ số không cùng kết luận không?**
- **Pearson r** đo quan hệ đường thẳng, nhạy với ngoại lệ. **Spearman ρ** và **Kendall τ** chỉ dùng thứ hạng, hợp với dữ liệu lệch và nhiều giá trị trùng (điểm sao, bảo hành). Kendall luôn nhỏ hơn về độ lớn nhưng thứ tự mạnh/yếu gần như giữ nguyên.
- Cặp **điểm sao – lượt bán**: Pearson dương (r = +0,069; p = 0,041) nhưng Spearman, Kendall âm (ρ = −0,248; τ = −0,174; p < 10⁻¹¹). Lý do: 31 sản phẩm dưới 4 sao, rất ít người mua, kéo đường thẳng lên; bỏ 31 dòng này thì Pearson thành −0,111. Sản phẩm tròn 5,0 sao bán trung vị 28, dưới 5,0 sao là 127.
- Cặp **bảo hành – giá**: r = +0,21 nhưng ρ = −0,06, vì quan hệ hình chữ U (0 tháng: 241 nghìn; 1–11 tháng: 131 nghìn; từ 12 tháng: 640 nghìn) → bảo hành đưa vào mô hình dạng nhóm.
- Nếu chỉ báo Pearson thì sẽ kết luận sai chiều ở cặp thứ nhất. Đây là lý do báo cả ba.

Nguồn: notebook 03 mục A.2 (đọc heatmap), A.3, A.4; `bao_cao/bang/nb03_tuong_quan_3_he_so.csv`.

**2. Trong ANOVA, F và p-value đọc thế nào? η² khác p-value ở đâu? Levene, Kruskal–Wallis, Tukey dùng để làm gì?**
- Cách làm: tự tách dữ liệu thành các nhóm rồi đưa vào `stats.f_oneway`. H₀: trung bình các nhóm bằng nhau. **F** = biến thiên giữa nhóm / biến thiên trong nhóm; F lớn thì p nhỏ. p < 0,05 → bác bỏ H₀.
- **p chỉ nói "có khác hay không", η² nói "khác nhiều hay ít"** (phần biến thiên do nhóm giải thích; khoảng 0,01 nhỏ, 0,06 trung bình, từ 0,14 lớn). Với n gần 1400–1500, hiệu ứng rất nhỏ cũng có p < 0,05. Ví dụ: thương hiệu – giá (H1) F = 391,9, η² = 0,344 → lớn; thương hiệu – lượt bán (H4) p = 0,0004 nhưng η² = 0,011 → có ý nghĩa nhưng rất nhỏ.
- **Levene** kiểm tra phương sai các nhóm có bằng nhau không (giả định của ANOVA): p < 0,05 ở H2, H3, H6, H7, H8, H10. **Kruskal–Wallis** là bản phi tham số, không cần giả định đó, và cho cùng kết luận ở cả 10 giả thuyết.
- **Tukey HSD** dùng sau khi ANOVA có ý nghĩa, để biết cặp nhóm nào khác nhau. Ví dụ: thương hiệu lớn hơn không thương hiệu 0,575 trên thang log10, tức gấp khoảng 3,8 lần.

Nguồn: notebook 03 phần B (mục B.1 cách làm, bảng tóm tắt, lưu ý giả định), B.2; `bao_cao/bang/nb03_anova_1_yeu_to.csv`.

**3. Sao phân tích và mô hình dùng log giá thay vì giá?**
- Giá lệch phải rất mạnh: thấp nhất 15.000 đ, cao nhất 14.990.000 đ, trung bình khoảng 432 nghìn nhưng trung vị 223.439 đ, skew 8,22 (notebook 02 mục 2). Lấy log làm phân phối gần chuẩn hơn, hợp với ANOVA và OLS.
- Giá thường thay đổi **theo tỉ lệ** (thương hiệu lớn "đắt gấp mấy lần"), nên trên thang log hệ số đọc thành %: hệ số b nghĩa là giá thay đổi khoảng (10^b − 1)·100 %. Ví dụ thương hiệu lớn b = 0,364 → (10^0,364 − 1)·100 ≈ +131,4%, tức khoảng 2,3 lần.
- Sai số cũng đọc theo tỉ lệ: nhóm báo sai số trung vị theo % giá (đoán 100 nghìn mà thật là 150 hay 66,7 nghìn đều tính là sai 50%).

Nguồn: notebook 02 mục 2 (bảng thống kê mô tả); notebook 05 phần mở đầu (Nguyên tắc), mục 4.1; notebook 06 mục 6.

**4. ANOVA hai yếu tố cho biết thêm gì so với ANOVA một yếu tố? Tương tác thương hiệu × LazMall nghĩa là sao?**
- Mô hình `y ~ C(A) * C(B)` (tổng bình phương loại II vì các nhóm không cân bằng) cho ảnh hưởng chính của từng yếu tố khi đã tính yếu tố kia, và **tương tác**: ảnh hưởng của A có đổi theo B không.
- **C.2 giá ~ thương hiệu × LazMall:** thương hiệu áp đảo (F = 325,6), tương tác có ý nghĩa (F = 20,08; p < 0,0001). Khi có tương tác thì không đọc riêng ảnh hưởng chính của LazMall (F = 5,46; p = 0,020), mà tách theo từng nhóm: LazMall **đắt hơn** ở không thương hiệu (204 so với 125 nghìn), **rẻ hơn** ở thương hiệu nhỏ (khoảng 167 so với 203 nghìn), **không khác** ở thương hiệu lớn (khoảng 490 so với 469 nghìn; p = 0,39).
- Nếu chỉ làm một yếu tố (H2: η² = 0,068) sẽ tưởng "LazMall thì đắt hơn", thật ra là do thành phần thương hiệu khác nhau.
- **C.1 lượt bán ~ nguồn hàng × mức khai thông tin:** tương tác F = 13,78; hàng trong nước khai càng nhiều thì log lượt bán càng cao (1,29 → 1,58 → 2,00), hàng nước ngoài không theo thứ tự.

Nguồn: notebook 03 phần C, C.1, C.2.

**5. Nhóm kiểm tra độ vững thế nào? Kết quả nào chắc, kết quả nào không?**
- Chạy lại các kết quả chính trên 4 tập con: đợt 1 (441 dòng), đợt 2 (1057 dòng), bỏ shop Prime Supply_Play Life (278 sản phẩm, 18,6% mẫu), bỏ 20 dòng giá ngoại lai.
- **Vững:** thương hiệu – giá (η² từ 0,26 đến 0,52 ở mọi tập con, p luôn ≈ 0); nơi gửi – lượt bán (có ý nghĩa ở cả hai đợt); mức khai thông tin và tương tác C.1 (cả hai đợt, nhưng H9 ở đợt 2 rất nhỏ, η² = 0,008).
- **Không vững:** giá – lượt bán ρ = −0,168 trên toàn bộ nhưng +0,05 ở đợt 1 và −0,00 ở đợt 2 (đều không có ý nghĩa); mức giảm giá – lượt bán η² từ 0,137 xuống 0,051 khi bỏ shop lớn; thương hiệu – lượt bán p = 0,83 khi bỏ shop lớn; tương tác C.2 chỉ có ý nghĩa ở đợt 1 (p = 0,021).
- Vì vậy báo cáo khẳng định chắc các kết quả về **giá**; về lượt bán chỉ nêu nơi gửi và mức khai thông tin. Lý do phải kiểm theo đợt: tỉ lệ bán 0 là 5% ở đợt 1 nhưng 40% ở đợt 2.

Nguồn: notebook 03 phần D; `bao_cao/bang/nb03_do_vung.csv`.

**6. CV ngẫu nhiên và CV theo shop khác nhau thế nào? Sao chọn mô hình theo CV theo shop?**
- **CV ngẫu nhiên** (`KFold`): một shop có thể nằm ở cả phần học lẫn phần kiểm tra, nên mô hình được lợi vì "nhận ra" shop đã gặp. **CV theo shop**: cả shop vào cùng một phần, phần kiểm tra toàn là shop chưa gặp; lặp 10 cách xếp shop.
- Lý do: một shop chiếm 18,6% dữ liệu, và mô hình dùng để chấm giá **tin đăng bất kỳ**, kể cả shop mới.
- Bằng chứng: cây quyết định sâu 7 có CV ngẫu nhiên 0,603 nhưng CV theo shop chỉ 0,431 (chênh khoảng 0,17); trên tập test shop mới (`tap_shop`) cây tụt xuống R² = −0,105, kém cả đoán bằng giá trung bình. OLS chênh ít hơn nhiều (0,624 so với 0,573).
- Tương ứng có hai cách chia test: `tap` (1198 train / 300 test) và `tap_shop` (1191 / 307, 0 shop trùng).

Nguồn: notebook 05 phần mở đầu, mục 3, mục 5; notebook 06 mục 1, 3, 6.

**7. Từ 28 biến, nhóm đi tới M2c 21 biến thế nào? Sao phải chặn phí ship ở 100 nghìn?**
- Thử lần lượt trên train bằng CV (R² CV theo shop): M0 mốc −0,061 → M1 chỉ thương hiệu 0,315 → M2 đủ 28 biến 0,555 → M3 thêm tương tác thương hiệu × LazMall 0,544 (không giúp) → M2b bỏ 7 biến có p ≥ 0,05 theo F-test HC3 (quy tắc đặt trước), còn 21 biến, 0,570 → **M2c** = M2b với phí ship chặn trên, 0,573 (CV ngẫu nhiên 0,624).
- **Chặn phí ship:** M2b đoán một tin giá thật 1,65 triệu thành 10,8 triệu chỉ vì phí ship 1,93 triệu (ngoại suy của hệ số tuyến tính). Ngưỡng 100 nghìn nằm trong khoảng trống của phân phối (phần lớn ≤ 37,7 nghìn, giá trị kế tiếp 529 nghìn). Chặn xong, giá dự đoán lớn nhất trên train còn 2,9 triệu.
- Nói thật: chênh giữa M2, M2b, M2c (0,555 – 0,573) nhỏ hơn dao động giữa các lần lặp; chọn M2c vì ít biến hơn và không ngoại suy vô lý. Lọc biến trên toàn bộ train làm CV hơi lạc quan, nên nhóm chạy thêm **Nested CV** (lọc biến bên trong từng fold): M2c còn 0,528 (0,482 – 0,571).

Nguồn: notebook 05 mục 3.1, 3.2, 3.4, nhận xét mục 3; `models/bang_thi_nghiem.csv`.

**8. VIF, Jarque–Bera, Breusch–Pagan, HC3 là gì? Kết quả của M2c ra sao?**
- **VIF** đo đa cộng tuyến: VIF lớn nhất 2,44 (`has_rating`), không cột nào vượt 5 → hệ số đọc riêng được.
- **Jarque–Bera** kiểm phần dư có chuẩn không: 193,1, p ≈ 0 → đuôi dày; 70 dòng train có giá thật gấp hơn 3,16 lần hoặc dưới 1/3,16 giá dự đoán.
- **Breusch–Pagan** kiểm phương sai phần dư có đồng nhất không: 174,0, p ≈ 0 → không đồng nhất (sai số đổi theo mức giá).
- **HC3** là sai số chuẩn bền với phương sai không đồng nhất (heteroscedasticity-consistent, bản số 3, tính từ phần dư của từng dòng và thận trọng hơn với dòng có đòn bẩy cao). Nó **không đổi hệ số**, chỉ sửa p-value và khoảng tin cậy cho đúng. Nhóm dùng HC3 cho bảng hệ số và cho F-test lọc biến.
- Hệ quả: không tính khoảng dự đoán theo phân phối chuẩn, mà dùng ngưỡng tỉ số giá (câu 10). Độ nhạy: bỏ 15 dòng giá ngoại lai hoặc bỏ `phi_ship_chan`, cả 8 biến cốt lõi giữ dấu và p ≤ 0,0312.

Nguồn: notebook 05 mục 3.2, 4.1, 4.2, 4.3.

**9. Gradient Boosting có R² cao hơn, sao vẫn giữ OLS?**
- **Quy tắc đặt trước:** chỉ thay OLS nếu mô hình khác hơn ít nhất **0,03 R² ở CV theo shop**. Gradient Boosting hơn **0,025** (0,597 so với 0,573) – gần nhưng chưa tới; khoảng dao động hai mô hình chồng lấn (0,567 – 0,627 so với 0,550 – 0,596).
- Với **shop mới** (`tap_shop`): OLS có R² cao nhất (0,478) và RMSE log thấp nhất (0,290); Random Forest ngang (0,474), Gradient Boosting kém hơn (0,425).
- **Điểm yếu phải nói thật:** OLS **không thắng mọi chỉ số**. Sai số trung vị % của OLS với shop mới là 61,3%, **kém** Gradient Boosting (55,7%) và Random Forest (47,5%): mô hình cây đoán sát hơn ở sản phẩm điển hình, nhưng sai lớn hơn ở một số sản phẩm khó (R² và RMSE phạt nặng sai số lớn). Với shop đã gặp (`tap`), Gradient Boosting hơn hẳn (0,707 so với 0,562).
- Ba mô hình đồng ý biến quan trọng nhất (thương hiệu, % shop tích cực, phí ship; tương quan thứ hạng 0,76 – 0,91). Vậy chọn OLS vì đúng quy tắc và **giải thích được bằng hệ số**, không phải vì chính xác hơn hẳn với shop mới.

Nguồn: notebook 06 mục 5, 6, 7, Tổng kết; notebook 05 mục 6; `Model/so_sanh_3_mo_hinh.csv`.

**10. Tin "đắt hơn hẳn" / "rẻ hơn hẳn" nghĩa là gì? Có phải shop bán sai giá không?**
- Giá dự đoán tính **ngoài mẫu**: chia 1498 dòng thành 5 phần, mỗi phần được dự đoán bởi mô hình học trên 4 phần còn lại. Tỉ số giá thật / giá dự đoán ≥ 2 → "đắt hơn hẳn", ≤ 0,5 → "rẻ hơn hẳn".
- Ngưỡng 2 lần vì sai số trung vị của mô hình đã khoảng 40% (ngoài mẫu 41,8%), chênh 20–50% vẫn là sai số thường gặp.
- Kết quả: **181** tin đắt hơn hẳn, **155** rẻ hơn hẳn, 1162 trong khoảng bình thường; tỉ lệ khá đều giữa ba nhóm thương hiệu (9–14% mỗi bên).
- **Không** phải kết luận bán sai giá. Đắt nhất là hàng cao cấp chính hãng (Bose Ultra Open 20,5 lần, AirPods Max 2 15,1 lần) vì mô hình không biết dòng sản phẩm. Rẻ nhất chủ yếu là tai nghe 15 – 49 nghìn bị đoán cao lên do mô hình kéo giá về giữa (độ lệch chuẩn log giá dự đoán 0,352 so với 0,443 của giá thật). Nhãn chỉ là "đáng xem lại".

Nguồn: notebook 05 mục 6, mục 8 (cả phần nhận xét); `data/clean/ket_qua_du_doan.csv`.

**11. Rò rỉ dữ liệu là gì? Nhóm tránh bằng cách nào?**
- Rò rỉ là khi mô hình được dùng thông tin mà lúc dự đoán thật sẽ không có, hoặc thông tin từ tập test lọt vào lúc học → điểm đẹp giả.
- **Biến rò rỉ:** bỏ **giá gốc** (`original_price`), vì giá = giá gốc × (1 − % giảm), tương quan với giá ρ = 0,944 – gần như chứa luôn đáp án.
- **Điền khuyết trong Pipeline:** trung vị điền thiếu và mã hóa one-hot học từ phần train của từng fold / từng lần huấn luyện (`tao_mo_hinh` ghép tiền xử lý và mô hình thành một `Pipeline`); cờ `has_*` cho mô hình biết ô nào là điền. EDA không điền gì.
- **Tập test chạm một lần**, mọi lựa chọn công thức và tham số chỉ bằng CV trên train; lọc biến được kiểm lại bằng Nested CV.
- **Nói thật phần còn hở:** danh sách 21 biến và ngưỡng chặn ship chốt trên train của `tap`, có chứa shop thuộc test của `tap_shop` → `tap_shop` không độc lập 100%; và M2c được thêm sau khi nhóm đã thấy điểm test của lần chạy trước. Cả hai được ghi trong phần hạn chế.

Nguồn: notebook 03 Bàn giao ③; notebook 05 phần mở đầu, mục 3, 3.2, mục 6 (giới hạn rò rỉ chéo), Tổng kết – Hạn chế; notebook 06 mục 1.

**12. (Dự phòng) Khung `BienSo` / `MauCongThuc` / `KhoCongThuc` đáp ứng yêu cầu "quản lý, lưu công thức, OOP" thế nào?**
- `BienSo`: mỗi biến khai tên, loại, nhóm tham chiếu, cách xử lý thiếu. `MauCongThuc`: một công thức = danh sách biến + tương tác, có tên và phiên bản, lưu ra JSON đọc bằng mắt (không chứa số liệu). `KhoCongThuc`: chứa các công thức M0 → M2c. `HoiQuyTuyenTinh` (OLS) và `HopDen` (Random Forest) dùng chung công thức.
- Mỗi lần chạy ghi một dòng vào `models/bang_thi_nghiem.csv` (17 dòng nhật ký) – minh chứng nhóm đã thử những gì.
- Mô hình cuối huấn luyện lại trên 1498 dòng, lưu `Model/ols_M2c_gon_chan_ship_v1.json` và `Model/trong_so_ols_M2c_v1.csv`; tải lại dự đoán khác bản gốc 0 đồng.

Nguồn: `src/mo_hinh_gia.py`; notebook 05 mục 1, 2, 7, 9.
