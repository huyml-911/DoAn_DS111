# Phân tích bổ sung: khoảng chênh, cơ chế, bỏ shop lớn nhất

Ngày 29/12/2026. Trả lời mục 6.1–6.3 của `DE_CUONG_PAPER.md`. Bộ 20 biến (bỏ phí vận chuyển), biến mục tiêu log10(giá). Hình: `hinh/fig_07_seller_leakage_gap_{vi,en}`.

## 1. Kết luận

- **Đứng được:** R² theo CV ngẫu nhiên cao hơn R² theo shop ở cả bảy mô hình, có hay không có shop lớn nhất. KTC 95% của khoảng chênh đều nằm trên 0.
- **Đứng được:** lợi thế so với OLS giảm khi chia theo shop ở Random Forest, Gradient Boosting và XGBoost, ở cả hai mẫu.
- **Chưa kết luận:** cùng nhận định cho Extra Trees. KTC chứa 0 ở mẫu đủ và chỉ vừa trên 0 khi bỏ shop lớn nhất.
- **Phù hợp với luận điểm:** cho mô hình học thêm tin cùng shop thì sai số trên cùng tập tin giảm. Phép thử không chỉ ra mô hình dùng thông tin nào của shop.
- **Không được viết:** "mô hình cây mất hết lợi thế khi gặp shop mới". Điểm ước lượng vẫn cao hơn OLS 0,043–0,071.

## 2. Thiết kế

- **Siêu tham số cố định:** cấu hình được chọn nhiều nhất qua 25 fold ngoài của `bo_ship_20` (`bang_bo_sung_sieu_tham_so_co_dinh.csv`). Ridge hòa hai cấu hình 8/25 nên lấy cấu hình gặp trước. RF và ET giữ 300 cây.
- **A.** 1498 tin, 5 fold × 5 lần. Fold theo shop là fold ngoài của bảng chính. Fold ngẫu nhiên là hoán vị nhãn của các fold đó, nên cỡ fold bằng nhau tuyệt đối. Khi chia ngẫu nhiên, 85,7% tin chấm có shop nằm trong train.
- **KTC của A và C:** lấy lại shop có hoàn lại 10.000 lần trên dự đoán ngoài mẫu, tính R² gộp rồi trung bình 5 lần lặp. Mọi mô hình và cách chia dùng chung các lần lấy. **Bootstrap này không học lại mô hình nên không gồm bất định do học lại; KTC có thể hẹp hơn thực tế.**
- **B.** Mỗi lượt xét một shop: rút 10 tin làm kho, chấm tối đa 20 tin còn lại, cho train chứa k = 0, 1, 2, 5, 10 tin của kho (lồng nhau). Thêm k tin cùng shop thì bớt k tin của shop khác. Lặp 5 lần, lấy trung bình trong shop, mỗi shop một trọng số, bootstrap theo shop 10.000 lần.
- **Ngưỡng của B:** shop có từ 12 tin (10 tin kho và ít nhất 2 tin chấm), được 22 shop, 852 tin. Ngưỡng chọn theo số shop dùng được, trước khi xem sai số.
- **Tự kiểm trong mã:** đúng k tin cùng shop trong train (k = 0 thì không có tin nào), cỡ train bằng nhau với mọi k, tập chấm không trùng train.
- **C.** Lặp lại A trên 1220 tin, 332 shop, chia fold lại.

OLS theo shop khớp R² gộp của bảng chính (0,518). R² gộp khác R² trung bình từng fold, không trộn hai loại trong một bảng.

## 3. A: khoảng chênh trên 1498 tin

Ngoặc vuông là KTC 95%. "Lợi thế giảm" = hơn OLS khi chia ngẫu nhiên trừ hơn OLS khi chia theo shop.

| Mô hình | R² ngẫu nhiên | R² theo shop | Khoảng chênh | Hơn OLS, ngẫu nhiên | Hơn OLS, theo shop | Lợi thế giảm | Hạng |
|---|---|---|---|---|---|---|---|
| OLS | 0,560 | 0,518 | +0,042 [+0,019; +0,063] | – | – | – | 7 → 7 |
| Ridge | 0,561 | 0,521 | +0,041 [+0,019; +0,060] | +0,002 [−0,003; +0,007] | +0,003 [−0,002; +0,008] | −0,001 [−0,004; +0,001] | 6 → 6 |
| SVR-RBF | 0,608 | 0,552 | +0,056 [+0,031; +0,080] | +0,048 [+0,024; +0,079] | +0,034 [+0,005; +0,066] | +0,014 [+0,002; +0,028] | 5 → 5 |
| Random Forest | 0,650 | 0,570 | +0,080 [+0,039; +0,122] | +0,091 [+0,059; +0,120] | +0,053 [+0,015; +0,090] | +0,038 [+0,012; +0,065] | 4 → 3 |
| Extra Trees | 0,653 | 0,588 | +0,064 [+0,031; +0,098] | +0,093 [+0,063; +0,123] | +0,071 [+0,035; +0,107] | +0,022 [−0,001; +0,044] | 3 → 1 |
| Gradient Boosting | 0,662 | 0,573 | +0,089 [+0,041; +0,136] | +0,102 [+0,075; +0,129] | +0,055 [+0,020; +0,094] | +0,047 [+0,018; +0,076] | 2 → 2 |
| XGBoost | 0,683 | 0,564 | +0,119 [+0,059; +0,175] | +0,123 [+0,093; +0,153] | +0,046 [+0,004; +0,093] | +0,077 [+0,037; +0,115] | 1 → 4 |

- XGBoost đứng đầu khi chia ngẫu nhiên nhưng đứng thứ tư khi chia theo shop. Bốn mô hình cây cách nhau tối đa 0,024 khi chia theo shop và chưa được kiểm định với nhau, nên không tuyên bố mô hình nào thắng.
- KTC của "hơn OLS, theo shop" nằm trên 0 ở bốn mô hình cây. Kiểm định của bảng chính (nested CV, Nadeau–Bengio, có tính phụ thuộc giữa các fold, hiệu chỉnh Holm) lại **không** thấy khác biệt có ý nghĩa: p Holm nhỏ nhất là 0,078, ở Extra Trees. Không dùng bootstrap ở đây để nói mô hình cây hơn OLS có ý nghĩa.

## 4. B: sai số khi train có tin cùng shop

MAE log10(giá), trung bình theo shop, 22 shop. Số âm là sai số giảm so với k = 0.

| Mô hình | MAE k = 0 | Đổi, k = 1 | k = 2 | k = 5 | k = 10 | k = 10, % |
|---|---|---|---|---|---|---|
| OLS | 0,2008 | −0,0013 [−0,0025; −0,0005] | −0,0026 [−0,0042; −0,0012] | −0,0058 [−0,0098; −0,0024] | −0,0093 [−0,0157; −0,0038] | −4,6 |
| Ridge | 0,1982 | −0,0012 [−0,0023; −0,0003] | −0,0023 [−0,0038; −0,0009] | −0,0052 [−0,0089; −0,0019] | −0,0083 [−0,0142; −0,0031] | −4,2 |
| SVR-RBF | 0,1706 | −0,0012 [−0,0026; −0,0001] | −0,0028 [−0,0050; −0,0009] | −0,0062 [−0,0116; −0,0018] | −0,0112 [−0,0207; −0,0038] | −6,6 |
| Random Forest | 0,1851 | −0,0033 [−0,0064; −0,0006] | −0,0075 [−0,0134; −0,0026] | −0,0144 [−0,0247; −0,0058] | −0,0231 [−0,0373; −0,0106] | −12,5 |
| Extra Trees | 0,1811 | −0,0019 [−0,0046; +0,0000] | −0,0051 [−0,0104; −0,0006] | −0,0118 [−0,0209; −0,0048] | −0,0198 [−0,0351; −0,0076] | −10,9 |
| Gradient Boosting | 0,1809 | −0,0023 [−0,0059; +0,0010] | −0,0048 [−0,0094; −0,0007] | −0,0136 [−0,0226; −0,0062] | −0,0191 [−0,0302; −0,0093] | −10,5 |
| XGBoost | 0,1796 | −0,0030 [−0,0068; +0,0007] | −0,0068 [−0,0129; −0,0015] | −0,0161 [−0,0277; −0,0065] | −0,0241 [−0,0394; −0,0110] | −13,4 |

Mức đổi tại k = 10 trừ mức đổi của OLS; số âm là hưởng lợi nhiều hơn OLS:

| Mô hình | 22 shop | 15 shop có từ 15 tin | 21 shop, bỏ shop lớn nhất |
|---|---|---|---|
| Ridge | +0,0010 [+0,0001; +0,0020] | +0,0001 [−0,0004; +0,0008] | +0,0010 [+0,0001; +0,0020] |
| SVR-RBF | −0,0019 [−0,0091; +0,0043] | −0,0022 [−0,0068; +0,0016] | −0,0021 [−0,0094; +0,0043] |
| Random Forest | −0,0138 [−0,0272; −0,0023] | −0,0068 [−0,0160; +0,0004] | −0,0150 [−0,0287; −0,0034] |
| Extra Trees | −0,0105 [−0,0248; +0,0005] | −0,0087 [−0,0226; −0,0002] | −0,0111 [−0,0261; +0,0003] |
| Gradient Boosting | −0,0098 [−0,0198; −0,0019] | −0,0053 [−0,0104; −0,0009] | −0,0102 [−0,0205; −0,0019] |
| XGBoost | −0,0148 [−0,0273; −0,0040] | −0,0074 [−0,0158; −0,0007] | −0,0158 [−0,0287; −0,0046] |

- Với k = 10, sai số giảm ở mọi mô hình và KTC không chứa 0. Với k = 1, mức giảm rất nhỏ; KTC của GB và XGBoost chứa 0, của Extra Trees chạm 0.
- XGBoost và Gradient Boosting hưởng lợi nhiều hơn OLS ở cả ba nhóm shop. Random Forest và Extra Trees đổi kết luận theo nhóm shop. SVR không kết luận được.
- OLS cũng giảm, nên lợi ích từ tin cùng shop không riêng gì mô hình cây.
- Tập chấm và cỡ train giữ nguyên, nên mức giảm này không thể do shop mới bán hàng khác. Dù vậy, tin cùng shop vừa mang dấu hiệu của shop vừa là sản phẩm giống tin được chấm; thiết kế không tách được hai phần. Không viết "mô hình ghi nhớ shop" như điều đã chứng minh.

## 5. C: bỏ shop lớn nhất (1220 tin, 332 shop)

| Mô hình | R² ngẫu nhiên | R² theo shop | Khoảng chênh | Hơn OLS, ngẫu nhiên | Hơn OLS, theo shop | Lợi thế giảm | Hạng |
|---|---|---|---|---|---|---|---|
| OLS | 0,587 | 0,550 | +0,037 [+0,023; +0,053] | – | – | – | 7 → 7 |
| Ridge | 0,588 | 0,554 | +0,035 [+0,021; +0,050] | +0,001 [−0,004; +0,006] | +0,003 [−0,002; +0,010] | −0,002 [−0,004; −0,001] | 6 → 6 |
| SVR-RBF | 0,638 | 0,594 | +0,044 [+0,026; +0,064] | +0,051 [+0,024; +0,081] | +0,044 [+0,013; +0,078] | +0,007 [−0,003; +0,018] | 5 → 4 |
| Random Forest | 0,672 | 0,594 | +0,078 [+0,044; +0,122] | +0,085 [+0,052; +0,117] | +0,043 [−0,005; +0,087] | +0,041 [+0,015; +0,078] | 4 → 5 |
| Extra Trees | 0,679 | 0,620 | +0,058 [+0,038; +0,083] | +0,091 [+0,061; +0,122] | +0,070 [+0,029; +0,110] | +0,021 [+0,001; +0,044] | 3 → 1 |
| Gradient Boosting | 0,686 | 0,607 | +0,079 [+0,039; +0,129] | +0,098 [+0,070; +0,128] | +0,057 [+0,009; +0,101] | +0,042 [+0,011; +0,082] | 2 → 2 |
| XGBoost | 0,704 | 0,598 | +0,106 [+0,048; +0,175] | +0,117 [+0,085; +0,149] | +0,048 [−0,011; +0,104] | +0,069 [+0,022; +0,126] | 1 → 3 |

- Khoảng chênh nhỏ hơn một chút nhưng vẫn trên 0 ở mọi mô hình, nên không phải do một shop tạo ra.
- Theo CV shop, Extra Trees vẫn thứ nhất và Gradient Boosting thứ hai. SVR lên thứ tư, Random Forest xuống thứ năm. XGBoost từ thứ tư lên thứ ba.
- Lợi thế theo shop của Random Forest và XGBoost có KTC chứa 0: không kết luận hai mô hình này hơn OLS khi bỏ shop lớn nhất.

## 6. Hạn chế

- Siêu tham số chọn bằng CV theo shop trên chính 1498 tin này. R² tuyệt đối vì thế có thể hơi lạc quan, và cấu hình không được tối ưu riêng cho CV ngẫu nhiên. C dùng lại cấu hình đó, không chọn lại.
- B chỉ có 22 shop từ 12 tin trở lên, không đại diện cho 311 shop nhỏ hơn. Shop nhỏ chỉ có 2–5 tin chấm mỗi lượt. KTC bootstrap với ít cụm thường hẹp hơn mức danh nghĩa.
- Các KTC chưa hiệu chỉnh cho nhiều so sánh.
- CV ngẫu nhiên không sai nếu mục tiêu là tin mới của shop đã có trong dữ liệu; nó chỉ quá lạc quan cho shop chưa gặp.
- Một sàn, một loại hàng, một đợt dữ liệu.

## 7. Chạy lại

```
python -X utf8 tools/phan_tich_bo_sung_paper.py            # khoảng 6 phút, 4 tiến trình
python -X utf8 tools/phan_tich_bo_sung_paper.py --chi-ve   # chỉ vẽ lại hình 7
```

Cần Python 3.13 và `bang_so_sanh_tung_fold.csv`, `bang_so_sanh_mo_hinh_r2_bo_phi_ship.csv` (do script tuning tạo). Kết quả ở `bang/bang_bo_sung_*.csv`; tên shop được thay bằng mã S01–S22.
