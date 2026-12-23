# Ôn cấp tốc slide 15–23 (2 tiếng)

Số trong file lấy từ output notebook và bảng kết quả của nhóm. Tìm code bằng **Ctrl+F** với chuỗi ghi ở mỗi slide.

## Lịch 2 tiếng

| Phút | Việc |
|---|---|
| 0–10 | Đọc "Câu chuyện chung" và "10 con số" |
| 10–40 | Slide 15, 16 (ANOVA): đọc, rồi nói thành tiếng 2 lần |
| 40–80 | Slide 18, 19 (mô hình): **phần dễ bị hỏi nhất** |
| 80–95 | Slide 21, 22 |
| 95–105 | Mở sẵn và chạy thử demo (slide 23) |
| 105–120 | Bấm giờ nói hết slide 15–22 một lượt, rồi che đáp án tự hỏi 6 câu có ⭐ |

Thiếu giờ thì bỏ các câu không có ⭐. Đừng bỏ phần nói thành tiếng.

## Câu chuyện chung (nhớ cái này trước)

1. **Slide 15:** thương hiệu là yếu tố đi cùng giá mạnh nhất.
2. **Slide 16:** LazMall không phải lúc nào cũng đắt hơn, còn tùy thương hiệu.
3. **Slide 18:** gom 21 yếu tố vào một công thức để ước lượng giá.
4. **Slide 19:** so với mô hình phức tạp hơn, vẫn giữ công thức này vì giải thích được.
5. **Slide 21:** đưa giá ước lượng lên dashboard để người mua kiểm tra tin đăng.
6. **Slide 22:** kết luận, lời khuyên, hạn chế. **Slide 23:** demo.

## 10 con số phải thuộc

| Số | Nghĩa |
|---|---|
| **1.498** | số tin sau làm sạch |
| **0,344** | η²: nhóm thương hiệu giải thích khoảng 34% khác biệt của log giá |
| **21** | số biến của mô hình M2c |
| **+131,4%** | thương hiệu lớn so với không thương hiệu, các yếu tố khác như nhau (khoảng 2,3 lần) |
| **0,573** | R² của OLS khi kiểm tra chéo theo shop |
| **0,562** | R² của OLS trên tập test |
| **0,478** | R² của OLS với shop mới |
| **0,025 < 0,03** | Gradient Boosting hơn OLS, chưa tới ngưỡng thay |
| **181 / 155** | tin đắt hơn hẳn / rẻ hơn hẳn |
| **72/72** | số Power BI khớp với Python |

---

## Slide 15 – ANOVA một yếu tố: thương hiệu quyết định mặt bằng giá

**Nói (khoảng 45 giây):**
> "Nhóm dùng ANOVA một yếu tố để xem trung bình giữa các nhóm có khác nhau không, tổng cộng 10 kiểm định. Kết quả mạnh nhất là thương hiệu với giá: η² bằng 0,344, tức nhóm thương hiệu giải thích khoảng 34% khác biệt của log giá. LazMall chỉ 6,8%. Với lượt bán, mức giảm giá có vẻ mạnh, 0,137, nhưng bỏ một shop lớn thì chỉ còn 0,051, nên nhóm không kết luận giảm giá giúp bán chạy. Kruskal–Wallis cho cùng kết luận ở cả 10 kiểm định, và hiệu chỉnh Bonferroni cũng không đổi kết luận nào."

**Hiểu nhanh:**
- **H₀:** trung bình các nhóm bằng nhau. **p < 0,05** thì bác bỏ H₀.
- **F** = khác biệt giữa các nhóm / khác biệt trong từng nhóm. F lớn thì p nhỏ.
- **p** nói *có khác không*; **η²** nói *khác nhiều hay ít* (0,01 nhỏ; 0,06 trung bình; 0,14 lớn).
- Biểu đồ: trục ngang là −log10(p), thanh càng dài thì p càng nhỏ. **H5 (lượt bán theo LazMall) là kiểm định duy nhất không có ý nghĩa**, p = 0,34.

**Code:** `03_tuong_quan_anova.ipynb`, tìm `def anova_1`
```python
nhom = {k: v[y].values for k, v in d.groupby(g)}   # tách dữ liệu thành từng nhóm
F, p = stats.f_oneway(*nhom.values())              # chạy ANOVA
eta2 = (biến thiên giữa các nhóm) / (tổng biến thiên)
```
*(Dòng cuối là ý nghĩa; trong notebook viết bằng `sum(...)`.)*

**Hỏi – đáp:**
- ⭐ **p nhỏ rồi, cần η² làm gì?** Mẫu gần 1.500 dòng nên khác biệt rất nhỏ cũng ra p < 0,05. Ví dụ thương hiệu với lượt bán: p = 0,0004 nhưng η² chỉ 0,011, tức rất yếu.
- **ANOVA có giả định gì, dữ liệu có thỏa không?** Cần phân phối gần chuẩn và phương sai các nhóm bằng nhau. Nhóm lấy log cho bớt lệch. Kiểm định Levene cho thấy 6/10 trường hợp phương sai không đều, nên nhóm đối chiếu bằng Kruskal–Wallis, loại không cần phân phối chuẩn, và kết luận giống nhau.
- **Bonferroni là gì?** Làm 10 kiểm định thì dễ có cái "trúng" do may rủi. Bonferroni nhân mỗi p với 10 rồi mới so với 0,05. Kết luận vẫn giữ nguyên (notebook 07).
- **Sao bỏ một shop mà mức giảm giá tụt mạnh?** Prime Supply_Play Life có 278 tin (18,6% mẫu), hầu hết giảm 23% và phần lớn bán 0. Một shop đã kéo kết quả của cả nhóm.
- **ANOVA chỉ nói có khác, vậy nhóm nào khác nhóm nào?** Dùng Tukey HSD: cả 3 cặp thương hiệu đều khác nhau về giá.

---

## Slide 16 – ANOVA hai yếu tố: LazMall đổi chiều theo thương hiệu

**Nói (khoảng 40 giây):**
> "Slide trước xét từng yếu tố riêng, ở đây xét hai yếu tố cùng lúc. Tương tác giữa thương hiệu và LazMall có ý nghĩa, F bằng 20,1. Với hàng không thương hiệu, LazMall đắt hơn: 204 so với 125 nghìn. Với thương hiệu nhỏ thì rẻ hơn: 167 so với 203 nghìn. Với thương hiệu lớn thì không khác. Vậy không thể nói chung là LazMall đắt hơn. Tuy nhiên khi tách từng đợt, tương tác này chỉ có ý nghĩa ở đợt 1, nên nhóm đọc thận trọng."

**Hiểu nhanh:** **tương tác** nghĩa là ảnh hưởng của yếu tố A thay đổi tùy yếu tố B. Trên hình, hai đường **cắt nhau**. Nếu không có tương tác, hai đường gần song song.

**Code:** cùng notebook 03, tìm `C(brand_group) * C(loai_shop)`
```python
m2 = smf.ols('log_price ~ C(brand_group) * C(loai_shop)', data=df).fit()
a2 = sm.stats.anova_lm(m2, typ=2)
```
`C(...)` là biến phân loại; dấu `*` là lấy cả hai yếu tố **và** tương tác.

**Hỏi – đáp:**
- ⭐ **Tương tác nghĩa là gì?** Trả lời bằng ví dụ 204/125 rồi 167/203: cùng là LazMall nhưng chiều ngược nhau.
- **Sao dùng `typ=2`?** Số sản phẩm mỗi nhóm không bằng nhau, từ 75 đến 421. Loại II đánh giá mỗi yếu tố sau khi đã tính yếu tố kia.
- **Sao đợt 2 không còn ý nghĩa?** p đợt 1 là 0,021, đợt 2 là 0,078. Hai đợt khác từ khóa và khác thành phần sản phẩm, nên độ lớn của tương tác chưa chắc chắn.
- **Khai nhiều thông tin thì bán chạy hơn?** Chỉ là đi cùng nhau, rõ ở hàng trong nước (log lượt bán trung bình 1,29 → 1,58 → 2,00). Có thể do shop chuyên nghiệp vừa khai kỹ vừa bán giỏi.

---

## Slide 17 – Chuyển mục

> "Từ các yếu tố vừa kiểm định, nhóm đưa chúng vào một mô hình để ước lượng giá."

---

## Slide 18 – Mô hình OLS M2c: thương hiệu lớn đắt hơn 131,4%

**Nói (khoảng 55 giây):**
> "Mô hình chính là hồi quy tuyến tính trên log10 của giá, gồm 21 biến. Nhóm bắt đầu với 28 biến, bỏ các biến không có ý nghĩa, rồi chặn phí ship ở 100 nghìn để tránh dự đoán vô lý. Khi các yếu tố khác như nhau, thương hiệu lớn đắt hơn không thương hiệu 131,4%, tức khoảng 2,3 lần. Tin mượn tên hãng lớn cao hơn 116%, bảo hành từ 12 tháng cao hơn 57%. Vì sai số không đều giữa các mức giá, nhóm dùng sai số chuẩn HC3 để p-value đáng tin hơn. VIF lớn nhất 2,44, nên không lo các biến trùng thông tin."

**Hiểu nhanh:**
- Công thức: `log10(giá) = hệ số chặn + b1·biến1 + b2·biến2 + ...`
- **Đổi hệ số ra %:** (10^b − 1) × 100. Thương hiệu lớn b = 0,364, và 10^0,364 ≈ 2,31, tức **+131%**.
- Hình: chấm là ước lượng, thanh ngang là khoảng tin cậy 95%. Màu cam là p < 0,05; thanh xám cắt vạch 0 là không có ý nghĩa.
- **Bluetooth +20%** là khi tăng trọn 1 phiên bản, ví dụ 5.0 lên 6.0.

**Code:** `05_mo_hinh.ipynb`

| Tìm | Nó làm gì |
|---|---|
| `def loc_bien_hc3` | Chạy 28 biến, giữ biến có p < 0,05 → còn 21 |
| `phi_ship_chan` | Phí ship chặn trên ở 100 nghìn |
| `MA_CHON` | Tự chọn công thức: gần tốt nhất (kém không quá 0,01) thì lấy cái ít biến nhất |
| `bang_he_so('HC3')` | Bảng hệ số và % thay đổi giá |

Lõi mô hình nằm ở `src/mo_hinh_gia.py`, tìm `sm.OLS`:
```python
self.kq_ols = sm.OLS(y, X).fit()
```

**Hỏi – đáp:**
- ⭐ **Sao lúc thì 3,2 lần, lúc 3,8 lần, lúc 2,3 lần?** Ba cách đo khác nhau, đều là thương hiệu lớn so với không thương hiệu:
  - **3,2 lần:** tỉ số giá trung vị, 476 / 147 nghìn;
  - **3,8 lần:** chênh trung bình trên thang log (Tukey, 10^0,575);
  - **2,3 lần:** từ mô hình, sau khi giữ các yếu tố khác như nhau. Nhỏ hơn vì phần chênh do bảo hành, uy tín shop... đã tách riêng.
- ⭐ **Sao lấy log giá?** Giá lệch phải mạnh, trung bình 432 nghìn nhưng trung vị chỉ 223 nghìn. Lấy log bớt lệch và đọc được theo %.
- ⭐ **Sao chặn phí ship ở 100 nghìn?** Có tin phí ship 1,93 triệu làm mô hình đoán 10,8 triệu, trong khi giá thật 1,65 triệu. 90% tin có phí từ 37.700 đồng trở xuống, mức phổ biến kế tiếp là 529 nghìn, nên 100 nghìn nằm giữa khoảng trống. Sau khi chặn, dự đoán cao nhất trên train còn 2,9 triệu.
- **Trên hình, phí ship là thanh lớn nhất, sao không nói nó quan trọng nhất?** +314% là khi phí đi từ 0 lên 100 nghìn. Phí ship là dấu hiệu của loại shop (hàng nước ngoài, phí cao), không phải phí ship làm giá tăng.
- **HC3 là gì?** Cách tính sai số chuẩn chịu được việc sai số không đều. Hệ số giữ nguyên, chỉ p-value và khoảng tin cậy thay đổi. Kiểm định Breusch–Pagan cho thấy sai số đúng là không đều.
- **VIF là gì?** Đo mức một biến bị các biến khác giải thích thay. Trên 5 là đáng lo; ở đây lớn nhất 2,44.
- **F-test ở đây khác gì t-test?** Biến phân loại có nhiều nhóm nên có nhiều hệ số. F-test kiểm tra cả cụm một lần.
- **Độ nhạy trong hộp xanh là gì?** Chạy lại sau khi bỏ 15 tin giá ngoại lai, và chạy lại khi bỏ phí ship. 8 biến cốt lõi vẫn giữ dấu và vẫn có ý nghĩa.

---

## Slide 19 – Giữ OLS theo quy tắc đặt trước

**Nói (khoảng 55 giây):**
> "Nhóm so OLS với cây quyết định, Gradient Boosting và Random Forest trên cùng 21 biến. Quy tắc đặt trước là chỉ thay OLS nếu mô hình khác hơn ít nhất 0,03 R² ở kiểm tra chéo theo shop. Gradient Boosting cao nhất nhưng chỉ hơn 0,025, nên nhóm giữ OLS vì giải thích được từng hệ số. Với shop chưa gặp, OLS có R² cao nhất, 0,478. Nhưng nhóm cũng nói rõ điểm yếu: với shop mới, sai số trung vị của OLS là 61,3%, kém Random Forest 47,5%."

**Hiểu nhanh:**

| Cột | Nghĩa |
|---|---|
| **CV shop** | Kiểm tra chéo 5 phần trên train, cả shop nằm chung một phần, lặp 10 lần. **Dùng để chọn mô hình** |
| **Test** | 300 tin để riêng; 82% có shop đã gặp ở train |
| **Shop mới** | 307 tin của 72 shop hoàn toàn chưa gặp |

- **R²** = phần biến động log giá mô hình giải thích được. 1 là hoàn hảo, 0 là bằng đoán trung bình, **âm là tệ hơn đoán trung bình**.
- **Cây quyết định:** hỏi có/không liên tiếp. **Random Forest:** nhiều cây độc lập, lấy trung bình. **Gradient Boosting:** nhiều cây nhỏ nối tiếp, cây sau sửa lỗi cây trước.

**Code:** `06_so_sanh_mo_hinh.ipynb`

| Tìm | Nó làm gì |
|---|---|
| `def tao_mo_hinh` | Ghép điền khuyết, mã hóa và mô hình thành một Pipeline |
| `def cham_cv` | Chấm bằng CV ngẫu nhiên và CV theo shop |
| `chenh >= 0.03` | Quy tắc 0,03 nằm ngay trong code |
| `MO_HINH = ` | Chấm trên tập test |

Random Forest nằm ở **notebook 05**, mục 5 (tìm `HopDen(CT_CHON`).

**Hỏi – đáp:**
- ⭐ **Gradient Boosting test 0,707, hơn hẳn 0,562, sao vẫn giữ OLS?** Tập test đó có 82% tin thuộc shop đã gặp, nên mô hình cây được lợi vì nhận ra shop. Với shop mới, GB chỉ 0,425, thấp hơn OLS 0,478. Mục tiêu của nhóm là chấm tin bất kỳ và giải thích được vì sao. **Nếu chỉ cần đoán chính xác ở shop đã biết, GB là lựa chọn tốt hơn.**
- ⭐ **Sao phải CV theo shop?** Tin cùng shop rất giống nhau. Chia ngẫu nhiên thì mô hình thấy shop đó khi học rồi, điểm bị đẹp. Cây quyết định là ví dụ: 0,603 khi chia ngẫu nhiên, còn 0,430 theo shop.
- **Ngưỡng 0,03 ở đâu ra?** Là quy ước nhóm tự đặt, không phải chuẩn lý thuyết. Mức này cỡ dao động giữa các lần lặp (OLS từ 0,550 đến 0,596), nên chênh nhỏ hơn thì chưa đáng đổi lấy việc khó giải thích.
- **Sao R² của OLS cao nhất ở shop mới mà sai số trung vị lại tệ hơn?** R² phạt nặng các tin sai rất lớn, còn sai số trung vị chỉ nhìn tin điển hình. Mô hình cây sát hơn ở tin điển hình nhưng sai lớn hơn ở một số tin khó.
- **Sai số 45,7% có cao không?** Có. Mô hình phù hợp để cảnh báo tin lệch từ 2 lần trở lên, không phù hợp để định giá chính xác. Mốc đoán bằng trung bình sai 93,5%.
- **Có rò rỉ dữ liệu không?** Đã bỏ giá gốc, và điền khuyết chỉ học từ train. Còn hai điểm hở nhóm có ghi: công thức M2c được thêm sau khi đã thấy điểm test của lần chạy trước; danh sách biến được chọn trên phần train có chứa một số shop của tập "shop mới". Khi lọc biến lại trong từng phần (Nested CV), R² theo shop là 0,528 thay vì 0,573.

> Nếu thầy hỏi "test có thật sự chỉ dùng một lần?", **đừng trả lời "tuyệt đối"**. Nói đúng hai điểm hở ở trên.

---

## Slide 20 – Chuyển mục

> "Có mô hình rồi, nhóm đưa kết quả lên dashboard để người mua dùng được."

---

## Slide 21 – Dashboard: người mua tự kiểm tra giá

**Nói (khoảng 45 giây):**
> "Dashboard có 3 trang: thị trường, yếu tố đi cùng giá, và giá có hợp lý không. Trang này so giá thật với giá mô hình dự đoán. Mỗi tin được chấm bởi một mô hình không học chính tin đó. Có 181 tin cao từ gấp đôi dự đoán trở lên và 155 tin từ một nửa trở xuống. Đây là gợi ý để xem kỹ, không phải kết luận bán sai giá. Nhóm cho Power BI tính 9 chỉ số ở 8 bộ lọc rồi so với Python: khớp cả 72 số."

**Code:** `05_mo_hinh.ipynb`, tìm `du_doan_oof`
```python
for tr_i, te_i in KFold(5, ...).split(abt):              # chia 5 phần
    m = HoiQuyTuyenTinh(CT_CHON).huan_luyen(abt.iloc[tr_i])   # học 4 phần
    p_ = m.du_doan(abt.iloc[te_i])                       # đoán phần còn lại
ty_so = abt.price / du_doan_oof                          # >= 2: đắt; <= 0.5: rẻ
```

**Hỏi – đáp:**
- ⭐ **Sao chọn ngưỡng 2 lần?** Mô hình đã sai trung vị khoảng 42%, nên chênh 20–50% là bình thường. Từ 2 lần trở lên mới đáng chú ý.
- **Tin đắt hơn hẳn là bán chặt chém?** Không. Đứng đầu là Bose Ultra Open (20,5 lần) và AirPods Max 2 (15,1 lần), hàng cao cấp thật. Mô hình chỉ biết "thương hiệu lớn", không biết dòng cao cấp.
- **Mô hình hình sao là gì?** Một bảng chính 1.498 sản phẩm ở giữa, nối với 8 bảng phân loại như thương hiệu, nơi gửi, khoảng giá. Lọc nhanh và rõ.
- **DAX là gì?** Ngôn ngữ công thức của Power BI.
- **Dashboard ghi thương hiệu lớn +126,9%, slide ghi +131,4%?** Slide là mô hình học trên 1.198 dòng train; dashboard là mô hình học lại trên cả 1.498 dòng.

---

## Slide 22 – Kết luận, khuyến nghị, hạn chế

**Nói (khoảng 50 giây):**
> "Kết luận: thương hiệu đi cùng mặt bằng giá rõ nhất, còn giá và phần trăm giảm hầu như không quyết định lượt bán. Mô hình giải thích khoảng 56% biến động log giá, với shop mới khoảng 48%. Với người mua, nhóm khuyên xem số lượt đánh giá chứ đừng chỉ nhìn 5 sao, cảnh giác tin mượn tên hãng lớn, và với thương hiệu lớn thì nên chọn LazMall vì giá gần bằng. Hạn chế là dữ liệu chỉ có 2 thời điểm, và kết quả là liên hệ chứ không phải nhân quả."

**Hỏi – đáp:**
- ⭐ **Slide 15 ghi mức giảm giá η² = 0,137, sao kết luận % giảm không quyết định lượt bán?** Kết quả đó không vững: bỏ một shop còn 0,051, và đợt 1 không có ý nghĩa (p = 0,23). Nên chưa đủ bằng chứng.
- **"Quyết định" có phải nguyên nhân không?** Không. Dữ liệu quan sát nên chỉ nói được là đi cùng nhau. Chữ trên slide nói gọn.
- **Giá và lượt bán liên quan thế nào?** Chung thì âm yếu, −0,168. Tách từng đợt thì gần 0 (+0,05 và −0,00), nên phần âm đến từ khác biệt giữa hai đợt.
- **Sao khuyên LazMall cho thương hiệu lớn?** Giá trung vị 490 so với 469 nghìn, không khác có ý nghĩa; lượt bán trung vị 32 so với 7. Đây là khuyến nghị dựa trên liên hệ, không chứng minh hàng tốt hơn.
- **Sao đừng tin 5 sao?** 76% tin có 1–9 đánh giá đạt tròn 5,0; từ 200 đánh giá chỉ còn 10%.
- **Nếu làm tiếp thì làm gì?** Thêm biến dòng sản phẩm (cao cấp/phổ thông) và thu thập nhiều thời điểm hơn.

---

## Slide 23 – Demo (5 phút)

Thư mục: `D:\MINHTRIHOCCODE\HOCKI5\DS111\Đồ án\DoAn_DS111_bao_cao`

**Mở sẵn trước giờ:** `dashboard\DS111_Lazada_TaiNghe.pbix` và `notebooks\08_demo_tin_moi.ipynb`. **Không bấm Refresh** trong Power BI.

| Phút | Làm | Nói |
|---|---|---|
| 0–2 | Notebook 08, phần A | "Đây là 10 tin mới, không có trong dữ liệu. Mô hình đọc từ file đã lưu, không học lại." Chỉ tin HUAWEI: thật 987 nghìn, đoán 893 nghìn |
| 2–3 | Power BI trang 1, bấm **Thương hiệu lớn** | 483 sản phẩm, giá trung vị 476.000 đ |
| 3–4 | Trang 3, bấm **đắt hơn hẳn** | 181 tin; nhắc lại là gợi ý để xem kỹ |
| 4–5 | Notebook 08, ô cuối (cần Power BI đang mở) | "Khớp 72/72" |

**Nói thật nếu bị hỏi:** 10 tin chỉ để minh họa. Sai số trung vị 46,3%, từng tin sai từ 7% đến 194%, và 7/10 tin thuộc shop đã có trong dữ liệu.

**Nếu Power BI treo:** mở ảnh `bao_cao\hinh\dashboard_trang1.png` đến `dashboard_trang3.png` và nói tiếp. Notebook 08 đã lưu sẵn kết quả, không cần chạy lại.

---

## Khi bị bí

1. Nói **kết luận** trước, kèm **một con số**, rồi mở đúng chỗ trong notebook.
2. Quên số: "Em xin mở notebook để đọc đúng số ạ." Đừng đoán.
3. Không biết: "Phần này em chưa kiểm chứng nên em không dám kết luận ạ."
4. Hỏi về AI: nhóm có dùng Claude hỗ trợ code, soạn nháp và đối chiếu số, đã ghi ở slide 4. Sau đó giải thích đoạn code thầy chỉ.
