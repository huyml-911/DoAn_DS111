# Minh bạch biến đưa vào mô hình và kết quả

Mọi số trong tài liệu lấy từ `paper/bang/` và được sinh bằng một lệnh: `python -X utf8 tools/minh_bach_bien_va_ket_qua_paper.py` (thêm `--do-quan-trong` để tính lại độ quan trọng). Script tái lập các số đã công bố trước khi tính số mới và dừng nếu lệch. Cả 10 số kiểm tra đều khớp (`bang_minh_bach_tai_lap_so_cong_bo.csv`).

Biến mục tiêu là log10 giá. Mẫu có 1498 tin của 333 shop. Trừ khi ghi khác, hệ số được ước lượng trên tập train `tap` (n = 1198, 284 shop). KTC là khoảng tin cậy; "cụm" là sai số chuẩn tính theo cụm shop.

**Hai bộ biến.** Kết quả chính dùng **20 biến**: công thức M2c của đồ án bỏ phí vận chuyển (trưởng nhóm chốt ngày 29/12/2026, lý do ở mục 5). Bộ **21 biến** M2c được giữ để đối chiếu, xem mục 4b. Quyết định này đưa ra sau khi đã thấy kết quả của cả hai bộ, và paper phải nói rõ điều đó. Tên file có hậu tố `_bo_phi_ship` là 20 biến; không hậu tố là 21 biến.

## 1. Kết quả chính

1. **Phí vận chuyển có rò rỉ giá nên không nằm trong bộ biến chính.** Ở shop lớn nhất (278 tin, 18,6% mẫu), mức phí gần như do giá quyết định. Bỏ biến này, R² theo CV shop của OLS giảm từ 0,573 còn 0,532.
2. **Bốn liên hệ đứng vững ở cả hai bộ biến**: thương hiệu lớn, mượn tên hãng lớn, bảo hành từ 12 tháng và % đánh giá tích cực của shop. Chúng giữ dấu ở mọi phép thử và vẫn có ý nghĩa trên 300 tin test không dùng để chọn biến.
3. **Bốn hệ số chỉ có ý nghĩa với HC3, không với sai số cụm**: loại nhét tai, chống nước có mã IP, % giao đúng hạn và cờ có hiện % giao đúng hạn.
4. **Thương hiệu nhỏ là kết quả không chắc.** Hệ số có p cụm = 0,019 với 20 biến nhưng 0,062 với 21 biến; p wild bootstrap là 0,059 ngay ở bộ 20 biến.
5. **Mô hình yếu ở hàng đắt.** Tin trên 455 nghìn đồng có sai số trung vị 74,9% và chiếm 45,7% tổng bình phương sai số.

## 2. Dòng chảy biến

| Mốc | Số cột | Thay đổi so với mốc trước |
|---|---:|---|
| Dữ liệu thô | 80 | |
| Dữ liệu sạch | 66 | giữ tên 29, dừng 51, thêm 37 |
| Bảng đặc trưng (ABT) | 42 | giữ 33, dừng 33, thêm 9 |
| Biến ứng viên | 28 | 14 cột còn lại của ABT là định danh, mục tiêu, cột phụ và chỉ số chia tập |
| Biến trong M2c | 21 | loại 7; phí vận chuyển được thay bằng bản chặn trên ở 100 nghìn đồng |
| Cột ma trận thiết kế của M2c | 30 | 16 biến số và cờ, 13 cột one-hot, 1 hệ số chặn |
| **Biến chính của paper** | **20** | bỏ phí vận chuyển vì rò rỉ giá; ma trận còn 29 cột |

Có 126 cột khác nhau từng xuất hiện. `bang_dong_chay_bien_80_66_28_21.csv` ghi cho từng cột trạng thái ở mỗi mốc, lý do giữ hoặc loại và nguồn của lý do. Khi notebook không nêu lý do, bảng ghi rõ là "suy ra từ code".

Từ 28 xuống 21 biến, quy tắc là F-test với sai số HC3 trên train: bỏ biến có p ≥ 0,05, riêng cờ khuyết được giữ nếu biến đi cùng còn trong mô hình. Bảy biến bị loại là giờ pin (p = 0,069), từ khóa "chính hãng" (0,224), LazMall (0,516), số đánh giá (0,560), tuổi shop (0,576), cờ tuổi shop (0,918) và từ khóa "AI dịch" (0,926). Nếu dùng sai số cụm, số biến có p < 0,05 trong mô hình 28 biến giảm từ 18 xuống 16.

Bộ 20 biến không chọn lại từ đầu, chỉ bỏ thêm phí vận chuyển. Trong mô hình 20 biến, mọi biến không phải cờ khuyết vẫn có p < 0,05 theo F-test HC3, nên quy tắc trên không loại thêm biến nào.

## 3. Các biến đưa vào mô hình

**Bảng 1. Hai mươi biến của mô hình chính, ước lượng trên tập train.** Dấu kỳ vọng dựa trên lý lẽ kinh tế nhưng được ghi lại sau khi đã có kết quả, không phải đăng ký trước. Dấu "?" là không đặt kỳ vọng. Lý do đưa từng biến vào và kết quả trên hai mẫu còn lại nằm trong `bang_giai_thich_20_bien_bo_phi_ship.csv`; bản 21 biến ở `bang_giai_thich_21_bien_m2c.csv`.

| Biến | Đơn vị / so với | Khuyết (%) | Trung vị điền | Kỳ vọng | % giá | KTC 95% cụm | p HC3 | p cụm | VIF |
|---|---|---:|---:|:-:|---:|---|---:|---:|---:|
| **Sản phẩm** | | | | | | | | | |
| Phiên bản Bluetooth | +1 phiên bản | 24,4 | 5,3 | + | +23,3 | [1,7; 49,4] | 0,007 | 0,033 | 1,29 |
| Tên có chống ồn chủ động | có so với không | 0 |  | + | +21,6 | [2,9; 43,7] | < 0,001 | 0,022 | 1,13 |
| Tên có màn hình/LED | có so với không | 0 |  | + | −12,4 | [−19,7; −4,5] | 0,002 | 0,003 | 1,07 |
| Không thương hiệu, tên mượn hãng lớn | có so với không | 0 |  | + | +109,6 | [66,6; 163,6] | < 0,001 | < 0,001 | 1,18 |
| Nhóm thương hiệu: Thương hiệu lớn | Không thương hiệu | 0 |  | + | +161,8 | [129,7; 198,4] | < 0,001 | < 0,001 | 2,08 |
| Nhóm thương hiệu: Thương hiệu nhỏ | Không thương hiệu | 0 |  | + | +15,5 | [2,4; 30,1] | 0,008 | 0,019 | 1,95 |
| Loại tai nghe: Chụp tai | Không dây (TWS) | 0 |  | + | +26,6 | [13,2; 41,6] | < 0,001 | < 0,001 | 1,57 |
| Loại tai nghe: Hở tai / một bên | Không dây (TWS) | 0 |  | ? | −10,1 | [−28,8; 13,5] | 0,387 | 0,369 | 1,21 |
| Loại tai nghe: Nhét tai | Không dây (TWS) | 0 |  | ? | +19,5 | [−2,6; 46,6] | 0,015 | 0,087 | 1,32 |
| Thông tin chống nước: Có (không rõ cấp) | Không khai báo | 0 |  | + | −6,9 | [−15,5; 2,5] | 0,070 | 0,146 | 1,23 |
| Thông tin chống nước: Có mã IP | Không khai báo | 0 |  | + | +17,1 | [−3,6; 42,3] | 0,033 | 0,111 | 1,19 |
| **Shop** | | | | | | | | | |
| % đánh giá tích cực của shop | +1 điểm % | 1,4 | 96,0 | + | +7,5 | [4,8; 10,2] | < 0,001 | < 0,001 | 1,51 |
| % đơn giao đúng hạn (48 giờ) | +1 điểm % | 13,1 | 98,0 | + | −0,9 | [−2,0; 0,3] | 0,040 | 0,132 | 1,11 |
| Nơi gửi hàng: Hà Nội | Nước ngoài | 0 |  | ? | −20,3 | [−31,8; −6,9] | < 0,001 | 0,004 | 1,55 |
| Nơi gửi hàng: TP.HCM | Nước ngoài | 0 |  | ? | +5,8 | [−10,9; 25,5] | 0,402 | 0,521 | 1,80 |
| Nơi gửi hàng: Tỉnh khác | Nước ngoài | 0 |  | ? | −31,2 | [−48,5; −7,9] | < 0,001 | 0,012 | 1,41 |
| **Tin đăng** | | | | | | | | | |
| % giảm giá hiển thị | +10 điểm % | 0 |  | − | −9,3 | [−13,8; −4,7] | < 0,001 | < 0,001 | 1,31 |
| Điểm sao trung bình | +1 sao | 34,2 | 4,9 | + | +16,8 | [5,6; 29,2] | 0,007 | 0,003 | 1,07 |
| Lượt bán | gấp 10 lần | 7,7 | 1,41 | − | −9,6 | [−14,2; −4,7] | < 0,001 | < 0,001 | 2,19 |
| Số biến thể | +1 biến thể | 0 |  | ? | −2,0 | [−3,5; −0,5] | 0,004 | 0,008 | 1,26 |
| Bảo hành: 1–11 tháng | Không bảo hành | 0 |  | + | −2,8 | [−18,0; 15,4] | 0,676 | 0,748 | 1,95 |
| Bảo hành: Không rõ | Không bảo hành | 0 |  | ? | +101,1 | [−6,0; 330,1] | 0,116 | 0,072 | 1,05 |
| Bảo hành: ≥ 12 tháng | Không bảo hành | 0 |  | + | +50,3 | [18,3; 90,9] | < 0,001 | < 0,001 | 1,58 |
| **Cờ khuyết** | | | | | | | | | |
| Có khai giờ pin | có so với không | 0 |  | + | +12,3 | [2,9; 22,6] | 0,009 | 0,010 | 1,24 |
| Có khai phiên bản Bluetooth | có so với không | 0 |  | + | −5,1 | [−20,1; 12,6] | 0,400 | 0,545 | 1,75 |
| Có hiện % giao đúng hạn | có so với không | 0 |  | + | +23,6 | [−4,0; 59,1] | 0,010 | 0,100 | 1,25 |
| Có điểm sao | có so với không | 0 |  | ? | +6,3 | [−5,5; 19,5] | 0,346 | 0,311 | 2,44 |
| Có hiện lượt bán | có so với không | 0 |  | ? | −8,3 | [−18,0; 2,6] | 0,173 | 0,130 | 1,09 |

Trung vị điền theo thang của mô hình: lượt bán là log10(1 + lượt bán).

![Hình 5](hinh/fig_05_ols_hc3_forest_plot_academic_bo_phi_ship_vi.png)

**Hình 5.** Phần trăm thay đổi giá theo từng biến, mô hình 20 biến (n = 1198, 284 shop). Thanh dày là KTC 95% HC3, thanh mảnh là KTC 95% cụm theo shop. Nhóm tham chiếu: không thương hiệu, không dây (TWS), gửi từ nước ngoài, không khai chống nước, không bảo hành. † Biến có quan hệ cơ học với giá, xem mục 5. Bản 21 biến: `fig_05_ols_hc3_forest_plot_academic_vi`.

### Cách đọc hệ số

Với hệ số b, giá thay đổi (10^b − 1) × 100% khi biến tăng một đơn vị và các biến khác giữ nguyên. Hệ số 0,4180 của thương hiệu lớn cho 10^0,4180 = 2,62, tức giá cao hơn 161,8% so với hàng không thương hiệu có cùng các đặc điểm còn lại. Phần trăm không cộng dồn được: tăng 10 điểm % giảm giá đi cùng giá thấp hơn 9,3%, không phải 10 × 1,0%.

Năm hệ số trái dấu kỳ vọng, chỉ hệ số đầu có ý nghĩa thống kê:

- **Tên có màn hình/LED (−12,4%)** có ý nghĩa với cả hai loại sai số. Có thể từ khóa này gắn với dòng hàng rẻ, nhưng dữ liệu không kiểm chứng được điều đó.
- **% giao đúng hạn (−0,9% mỗi điểm)** có p cụm = 0,132.
- **Bảo hành 1–11 tháng (−2,8%)** không khác không bảo hành (p cụm = 0,748).
- **Chống nước không rõ cấp (−6,9%)** có p cụm = 0,146.
- **Cờ có khai phiên bản Bluetooth (−5,1%)** có p cụm = 0,545.

### Vì sao cần sai số cụm theo shop

Các tin cùng shop không độc lập với nhau. HC3 chỉ sửa phương sai không đều, không sửa sự phụ thuộc này. Khi chuyển sang sai số cụm, KTC của thương hiệu lớn rộng ra từ [135,0; 191,8] thành [129,7; 198,4].

| Mẫu | p < 0,05 với HC3 | Với cụm | Với wild bootstrap | Mất ý nghĩa khi chuyển từ HC3 sang cụm |
|---|---:|---:|---:|---|
| Train `tap` (n = 1198) | 20/28 | 16/28 | 13/28 | loại nhét tai, có mã IP, % giao đúng hạn, cờ có hiện % giao đúng hạn |
| Train `tap_shop` (n = 1191) | 17/28 | 14/28 | 13/28 | chống nước không rõ cấp, phiên bản Bluetooth, chống ồn |
| Toàn mẫu (n = 1498) | 21/28 | 17/28 | 13/28 | loại nhét tai, có mã IP, phiên bản Bluetooth, số biến thể |

Sai số cụm vẫn có thể lạc quan khi kích thước cụm quá lệch. Train có 284 shop, nhưng mức tập trung chỉ tương đương khoảng 18 shop bằng nhau (nghịch đảo tổng bình phương tỉ phần). Vì vậy bảng có thêm p-value từ wild cluster bootstrap (1999 lần). Theo cách này, ba hệ số nữa trên train không còn đạt mức 5%: phiên bản Bluetooth (p = 0,113), gửi từ tỉnh khác (0,062) và thương hiệu nhỏ (0,059).

## 4. Độ vững của hệ số

**Bảng 2. Phần trăm thay đổi giá khi đổi mẫu hoặc bỏ biến.** Sáu cột đầu ước lượng trên train; "ns" là p cụm ≥ 0,05. Đầy đủ 28 hệ số ở `bang_minh_bach_do_vung_bo_phi_ship.csv`.

| Hệ số (% giá) | Gốc, 20 biến (n = 1198) | Bỏ giá ngoại lai (n = 1183) | Bỏ shop lớn nhất (n = 963) | Chỉ đợt 1 (n = 352) | Chỉ đợt 2 (n = 846) | Thêm lại phí vận chuyển (21 biến) (n = 1198) | Test `tap` (n = 300) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Thương hiệu lớn | +161,8 | +149,3 | +163,3 | +267,9 | +125,2 | +131,4 | +117,1 |
| Mượn tên hãng lớn | +109,6 | +113,2 | +109,8 | +78,9 | +121,5 | +116,3 | +123,7 |
| Bảo hành từ 12 tháng | +50,3 | +30,6 | +50,4 | +143,3 | +16,5 (ns) | +57,3 | +83,0 |
| % đánh giá tích cực (+1 điểm) | +7,5 | +7,2 | +7,7 | +7,1 | +7,2 | +8,8 | +5,1 |
| % giảm giá (+1 điểm) | −1,0 | −0,8 | −1,0 | −0,7 | −1,0 | −0,9 | −0,9 |
| Bluetooth (+1 phiên bản) | +23,3 | +31,6 | +13,2 (ns) | +29,3 (ns) | +24,2 (ns) | +20,0 | +0,5 (ns) |
| Tên có chống ồn | +21,6 | +24,4 | +35,8 | −4,4 (ns) | +22,1 | +19,1 | +43,6 (ns) |
| Thương hiệu nhỏ | +15,5 | +14,2 | +14,8 (ns) | +4,5 (ns) | +10,8 (ns) | +12,7 (ns) | +14,1 (ns) |
| Gửi từ TP.HCM | +5,8 (ns) | −2,7 (ns) | +8,5 (ns) | −12,7 (ns) | +22,1 | +28,4 | +5,5 (ns) |
| Bảo hành không rõ | +101,1 (ns) | +2,9 (ns) | +113,1 | +116,8 (ns) | không có tin | +138,6 | +188,4 (ns) |

- **Độ lớn của thương hiệu lớn không ổn định giữa hai đợt**: +267,9% ở đợt 1 và +125,2% ở đợt 2. Nên viết "khoảng gấp đôi trở lên" thay vì nhấn vào con số 161,8%.
- **Bảo hành từ 12 tháng** cùng dấu nhưng không đạt mức 5% nếu chỉ dùng đợt 2 của train (p = 0,207).
- **Thương hiệu nhỏ** không còn ý nghĩa khi bỏ shop lớn nhất, khi tách từng đợt hoặc trên 300 tin test. Không nên nêu thành kết luận.
- **Bảo hành không rõ** giảm từ +101,1% còn +2,9% khi bỏ giá ngoại lai. Nhóm này chỉ có 15 tin, không nên diễn giải.

Trên 300 tin test, 4 trong 28 hệ số đổi dấu so với train: loại nhét tai, số biến thể, cờ có điểm sao và cờ có hiện lượt bán. Không hệ số nào trong bốn hệ số này có ý nghĩa trên test.

## 4b. Đối chiếu với bộ 21 biến

**Bảng 2b. Những gì đổi khi bỏ phí vận chuyển** (train `tap`, n = 1198; p là p cụm).

| Hệ số | 20 biến: % giá [KTC 95% cụm] | p | 21 biến: % giá [KTC 95% cụm] | p |
|---|---:|---:|---:|---:|
| Nhóm thương hiệu: Thương hiệu lớn | +161,8 [129,7; 198,4] | < 0,001 | +131,4 [89,9; 181,9] | < 0,001 |
| Không thương hiệu, tên mượn hãng lớn | +109,6 [66,6; 163,6] | < 0,001 | +116,3 [70,8; 174,0] | < 0,001 |
| Bảo hành: ≥ 12 tháng | +50,3 [18,3; 90,9] | < 0,001 | +57,3 [22,1; 102,8] | < 0,001 |
| % đánh giá tích cực của shop | +7,5 [4,8; 10,2] | < 0,001 | +8,8 [5,9; 11,7] | < 0,001 |
| Nhóm thương hiệu: Thương hiệu nhỏ | +15,5 [2,4; 30,1] | 0,019 | +12,7 [−0,6; 27,7] | 0,062 |
| Loại tai nghe: Nhét tai | +19,5 [−2,6; 46,6] | 0,087 | +21,2 [0,9; 45,7] | 0,040 |
| Nơi gửi hàng: TP.HCM | +5,8 [−10,9; 25,5] | 0,521 | +28,4 [8,3; 52,4] | 0,004 |
| Bảo hành: Không rõ | +101,1 [−6,0; 330,1] | 0,072 | +138,6 [20,1; 374,0] | 0,013 |
| Phí vận chuyển (+100 nghìn đồng) | không có | | +314,3 [228,4; 422,5] | < 0,001 |
| R² CV theo shop / test `tap` / test `tap_shop` | 0,532 / 0,526 / 0,436 | | 0,573 / 0,562 / 0,478 | |

- Không hệ số nào đổi dấu giữa hai bộ, trên train lẫn toàn mẫu.
- **Đổi nhiều nhất là gửi từ TP.HCM và thương hiệu lớn.** Cả 278 tin của shop lớn nhất đều gửi từ nước ngoài, là nhóm tham chiếu của nơi gửi, nên phí vận chuyển và nơi gửi chia nhau cùng thông tin. Không đọc riêng hệ số nơi gửi.
- Với 21 biến, số hệ số có p < 0,05 là 22/29 (HC3), 19/29 (cụm) và 16/29 (wild bootstrap).

Hình 5 và 6 bản 21 biến: `fig_05_ols_hc3_forest_plot_academic_*`, `fig_06_feature_importance_and_error_audit_*` không có hậu tố.

## 5. Phí vận chuyển và % giảm giá có rò rỉ giá không?

### Phí vận chuyển: có, tập trung ở shop lớn nhất

Shop lớn nhất chỉ dùng hai mức phí. Trong 278 tin:

- Cả 69 tin giá từ 566 nghìn đồng trở lên có phí 529.000đ.
- Trong 209 tin giá từ 520 nghìn đồng trở xuống, 208 tin có phí 32.700đ. Ngoại lệ duy nhất là một tin giá 217 nghìn đồng.
- Chỉ cần một ngưỡng giá là đoán đúng mức phí của 99,6% số tin.

Shop này chiếm 82,4% trong 85 tin có phí từ 100 nghìn đồng. Với các tin đó, mô hình dùng một biến gần như suy ra từ giá để dự đoán giá. Khi bỏ biến phí, R² ngoài mẫu bên trong shop này giảm từ 0,527 còn 0,193. Dữ liệu không cho biết vì sao phí nhảy bậc ở khoảng giá này.

**Điều này sửa lại hai nhận định cũ.** Notebook 04 viết phí "giống nhau trong cùng một shop"; thực tế 29 shop có từ hai mức phí trở lên. Notebook 05 giải thích phí là "dấu hiệu của loại shop"; cách giải thích đó không đủ cho shop lớn nhất, nơi phí khác nhau theo giá ngay trong một shop. Tương quan trong cùng shop giữa phí và log giá là 0,550 trên mọi shop, nhưng chỉ còn 0,155 khi bỏ shop lớn nhất.

**Bảng 3. R² trên log10 giá khi bỏ hoặc thêm biến.** Tập test được xem lại ở đây chỉ để đo độ nhạy, không để chọn mô hình.

| Công thức | CV theo shop | CV, bỏ shop lớn nhất | Trong shop lớn nhất | Test `tap` | Test `tap_shop` | Sai số trung vị `tap_shop` (%) |
|---|---:|---:|---:|---:|---:|---:|
| M2c (21 biến) | 0,573 | 0,573 | 0,527 | 0,562 | 0,478 | 61,3 |
| **M2c bỏ phí vận chuyển (20 biến, bộ chính)** | 0,532 | 0,556 | 0,193 | 0,526 | 0,436 | 58,5 |
| M2c bỏ % giảm | 0,552 | 0,554 | 0,511 | 0,546 | 0,469 | 51,0 |
| M2c bỏ cả phí vận chuyển và % giảm | 0,510 | 0,533 | 0,185 | 0,514 | 0,441 | 50,7 |
| M2c bỏ lượt bán (log_sold, has_sold) | 0,568 | 0,569 | 0,557 | 0,558 | 0,464 | 61,5 |
| M2c bỏ phí vận chuyển và lượt bán | 0,523 | 0,550 | 0,199 | 0,523 | 0,412 | 61,3 |
| M2c + log10 giá gốc (đã cấm dùng) | 0,993 | 0,993 | 0,997 | 0,994 | 0,977 | 4,7 |

Bỏ phí vận chuyển làm CV theo shop giảm 0,041. Nếu loại shop lớn nhất trước, mức giảm chỉ còn 0,017. Đây không phải rò rỉ hoàn toàn như giá gốc (R² 0,993), nhưng đủ để không dùng M2c làm kết quả chính. Hệ số phí vẫn lớn khi bỏ shop lớn nhất (+324,4% khi phí tăng từ 0 lên 100 nghìn đồng), nên phí còn mang thông tin ngoài shop này.

**Quyết định (29/12/2026):** bộ 20 biến là kết quả chính vì là ước lượng thận trọng hơn; M2c 21 biến được báo cáo bên cạnh để đối chiếu. Cái giá là mất phần thông tin thật mà phí mang ở các shop khác.

Trong M2c, phí vận chuyển khuyết ở 7,2% số tin nhưng không có cờ khuyết. Ở bộ 20 biến, chỉ % đánh giá tích cực (khuyết 1,4%) còn thiếu cờ.

### % giảm giá: có quan hệ cơ học, nhưng không đủ để suy ra giá

Giá = giá gốc × (1 − % giảm), nên log10 giá là tổng của log10 giá gốc và log10(1 − % giảm). Hệ số −0,0043 của % giảm (mô hình 20 biến) vì thế tách được thành hai phần:

- phần cơ học: −0,0073, tương ứng giá thấp hơn 15,4% cho mỗi 10 điểm % giảm;
- phần giá gốc: +0,0030 (p cụm = 0,018), tức tin giảm sâu hơn có giá gốc niêm yết cao hơn.

Mức quan sát được là −9,3% cho mỗi 10 điểm, vì giá gốc cao hơn bù lại một phần mức giảm. Dữ liệu không cho biết giá gốc có bị nâng lên hay không.

Biến này không tự làm lộ giá: dùng riêng nó, CV theo shop chỉ đạt 0,095. Bỏ nó khỏi bộ 20 biến làm CV giảm 0,022 (từ 0,532 còn 0,510). Thêm giá gốc vào M2c thì R² lên 0,993, nên việc loại giá gốc là đúng. Không đọc hệ số này là "giảm giá làm hàng rẻ đi bao nhiêu".

## 6. Sai số theo phân khúc

**Bảng 4. Sai số ngoài mẫu của OLS 20 biến**, 5 phần chia theo shop, trung bình của 10 cách xếp shop, trên toàn bộ 1498 tin. Độ lệch là giá thật so với giá dự đoán; số dương nghĩa là mô hình đoán thấp.

| Phân khúc | n | Số shop | SD log10 giá | R² trong nhóm | RMSE log10 | MAE log10 | Sai số trung vị (%) | Độ lệch (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Toàn mẫu: Tất cả | 1498 | 333 | 0,432 | 0,528 | 0,297 | 0,225 | 49,7 | −1,6 |
| Tứ phân vị giá thật: Q1: ≤ 124k | 375 | 118 | 0,157 | −2,203 | 0,280 | 0,218 | 49,7 | −34,7 |
| Tứ phân vị giá thật: Q2: 124–223k | 375 | 89 | 0,069 | −8,885 | 0,216 | 0,169 | 39,1 | −17,8 |
| Tứ phân vị giá thật: Q3: 223–455k | 373 | 120 | 0,088 | −7,516 | 0,258 | 0,206 | 49,5 | −2,7 |
| Tứ phân vị giá thật: Q4: > 455k | 375 | 97 | 0,265 | −1,294 | 0,401 | 0,307 | 74,9 | +79,1 |
| Tứ phân vị giá dự đoán: Q1 | 375 | 115 | 0,271 | 0,039 | 0,265 | 0,202 | 43,4 | −1,3 |
| Tứ phân vị giá dự đoán: Q2 | 374 | 111 | 0,315 | 0,050 | 0,307 | 0,223 | 42,9 | +4,9 |
| Tứ phân vị giá dự đoán: Q3 | 374 | 92 | 0,305 | 0,086 | 0,291 | 0,230 | 57,1 | −0,6 |
| Tứ phân vị giá dự đoán: Q4 | 375 | 96 | 0,345 | 0,127 | 0,322 | 0,245 | 56,7 | −9,0 |
| Nhóm thương hiệu: Không thương hiệu | 512 | 139 | 0,343 | 0,362 | 0,274 | 0,204 | 41,1 | −1,1 |
| Nhóm thương hiệu: Thương hiệu nhỏ | 503 | 114 | 0,370 | 0,317 | 0,306 | 0,237 | 55,0 | −3,0 |
| Nhóm thương hiệu: Thương hiệu lớn | 483 | 99 | 0,336 | 0,145 | 0,311 | 0,236 | 55,2 | −0,8 |
| Loại tai nghe: Không dây (TWS) | 1052 | 235 | 0,419 | 0,570 | 0,275 | 0,207 | 45,6 | −2,2 |
| Loại tai nghe: Nhét tai | 153 | 70 | 0,450 | 0,422 | 0,341 | 0,265 | 65,1 | −1,7 |
| Loại tai nghe: Chụp tai | 234 | 106 | 0,438 | 0,398 | 0,339 | 0,257 | 53,6 | +0,3 |
| Loại tai nghe: Hở tai / một bên | 59 | 39 | 0,532 | 0,513 | 0,368 | 0,314 | 91,9 | +0,2 |
| Đợt thu thập: Đợt 1 (13/11) | 441 | 160 | 0,467 | 0,598 | 0,296 | 0,220 | 46,7 | −6,8 |
| Đợt thu thập: Đợt 2 (19/11) | 1057 | 241 | 0,376 | 0,373 | 0,297 | 0,227 | 51,0 | +0,6 |
| Shop: Shop lớn nhất | 278 | 1 | 0,313 | 0,193 | 0,281 | 0,205 | 42,8 | +5,9 |
| Shop: Các shop còn lại | 1220 | 332 | 0,450 | 0,554 | 0,300 | 0,230 | 51,3 | −3,3 |
| LazMall: LazMall | 928 | 145 | 0,435 | 0,503 | 0,306 | 0,234 | 53,9 | −3,1 |
| LazMall: Shop thường | 570 | 189 | 0,388 | 0,474 | 0,281 | 0,211 | 43,9 | +0,7 |

![Hình 6](hinh/fig_06_feature_importance_and_error_audit_bo_phi_ship_vi.png)

**Hình 6.** (a) Mức giảm R² ngoài mẫu khi xáo trộn từng biến; thanh ngang là độ lệch chuẩn giữa 3 lần chia shop. (b) Sai số trung vị và độ lệch theo phân khúc. Q1–Q4 của giá dự đoán được chia lại ở từng lần lặp. Mô hình 20 biến; bản 21 biến: `fig_06_feature_importance_and_error_audit_vi`.

**R² âm trong từng tứ phân vị giá thật không có nghĩa mô hình vô dụng ở đó.** R² so sai số với độ phân tán của giá trong nhóm. Khi cắt mẫu theo chính giá, độ phân tán giảm mạnh: độ lệch chuẩn của log10 giá là 0,069 ở Q2, so với 0,432 toàn mẫu. RMSE ở Q2 lại thấp nhất trong bốn nhóm (0,216), dù R² là −8,885. Với các nhóm này nên đọc RMSE và sai số trung vị.

**Độ lệch theo giá thật cũng cần đọc cẩn thận.** Mô hình đoán cao cho hàng rẻ (Q1: −34,7%) và đoán thấp cho hàng đắt (Q4: +79,1%). Một phần là hệ quả tất yếu của việc chia nhóm theo giá thật khi mô hình chưa giải thích hết giá. Khi chia theo giá dự đoán, ba nhóm đầu lệch ít (từ −1,3% đến +4,9%) và nhóm cao nhất lệch −9,0%.

Loại hở tai / một bên có sai số trung vị cao nhất (91,9%) nhưng chỉ có 59 tin.

**So với 21 biến:** bỏ phí vận chuyển làm hàng đắt khó đoán hơn. Sai số trung vị ở Q4 tăng từ 69,1% lên 74,9% và độ lệch từ +54,4% lên +79,1%. R² bên trong shop lớn nhất giảm từ 0,527 còn 0,193. Toàn mẫu, sai số trung vị tăng từ 47,1% lên 49,7%.

## 7. Mô hình dựa vào biến nào?

Độ quan trọng là mức giảm R² khi xáo trộn từng biến gốc trên các shop chưa thấy (3 lần chia × 5 phần × 10 hoán vị). Random Forest dùng 500 cây, lá tối thiểu 3 tin (notebook 05). Gradient Boosting dùng 300 cây, tốc độ học 0,05, độ sâu 3, lấy mẫu 80% (notebook 06). Đây là siêu tham số của đồ án, chưa phải kết quả tuning mới.

| Biến | OLS | Random Forest | Gradient Boosting |
|---|---:|---:|---:|
| Nhóm thương hiệu | 0,317 | 0,464 | 0,352 |
| % đánh giá tích cực | 0,072 | 0,091 | 0,085 |
| % giảm giá | 0,053 | 0,106 | 0,084 |
| Mượn tên hãng lớn | 0,039 | 0,021 | 0,027 |
| Bảo hành | 0,034 | 0,015 | 0,035 |
| R² ngoài mẫu của mô hình | 0,514 | 0,553 | 0,551 |

Bảng dùng bộ 20 biến. Cả ba mô hình có cùng ba biến đứng đầu, thương hiệu ở hạng nhất; % đánh giá tích cực và % giảm giá đổi chỗ nhau ở Random Forest. Từ hạng tư trở đi, các mô hình không còn thống nhất. Tương quan thứ hạng Spearman là 0,80 (OLS – Random Forest), 0,78 (OLS – Gradient Boosting) và 0,89 (hai mô hình cây).

Với 21 biến, phí vận chuyển chen vào bốn biến đứng đầu ở cả ba mô hình. Sự đồng thuận đó không chứng minh biến hợp lệ, vì ba mô hình cùng khai thác một rò rỉ.

## 8. Hạn chế

1. **Liên hệ, không phải nhân quả.** Đây là dữ liệu quan sát. Hệ số cho biết các tin khác nhau thế nào, không cho biết giá đổi ra sao nếu shop thay đổi một đặc điểm.
2. **Biến do shop tự khai.** Thương hiệu, bảo hành, chống nước, giờ pin và từ khóa trong tên chưa được kiểm chứng.
3. **Lượt bán có thể chịu ảnh hưởng ngược từ giá**, vì giá thấp có thể làm bán nhiều hơn. Bỏ lượt bán khỏi bộ 20 biến làm CV theo shop giảm 0,009 (từ 0,532 còn 0,523) và không đổi dấu bốn kết luận chính.
4. **Thiếu dòng sản phẩm.** Mô hình không phân biệt mẫu cao cấp với mẫu phổ thông của cùng một hãng. R² trong nhóm thương hiệu lớn chỉ là 0,145.
5. **p-value lạc quan.** Biến được chọn và ước lượng trên cùng tập train. Cột test ở Bảng 2 là phép kiểm tra độc lập hơn, nhưng cỡ mẫu nhỏ và nhiều shop trùng với train.
6. **Phụ thuộc vào một shop.** Shop lớn nhất chiếm 18,6% mẫu và là nguồn chính của rò rỉ phí vận chuyển.
7. **Bộ biến chính được chốt sau khi thấy kết quả.** Bỏ phí vận chuyển có lý do từ dữ liệu, nhưng không phải kế hoạch đặt trước. Vì vậy cả hai bộ đều được báo cáo.
