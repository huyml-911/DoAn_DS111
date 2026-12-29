# Bổ sung đồ án DS111 theo góp ý của thầy

Nhóm 30: Đào Xuân Minh Trí, Phan Minh Trí, Lê Minh Huy. Bản nháp ngày 29/12/2026, do AI hỗ trợ soạn. Từng người còn phải kiểm lại phần của mình trước khi gửi thầy.

## 1. Thầy góp ý gì, nhóm đã bổ sung gì

| Góp ý | Đã bổ sung | Xem ở |
|---|---|---|
| Mô tả lại quy trình thu thập bằng diagram học thuật | Vẽ lại quy trình hai đợt và bốn bước sàng lọc; viết lại mục thu thập dữ liệu, có bảng nguồn cho từng con số | Hình 1, `MUC_THU_THAP_DU_LIEU_HOC_THUAT.md` |
| Thiết kế diagram theo phong cách học thuật | Quy ước hình khối, cỡ chữ, khổ in; hình khung đánh giá mô hình | Hình 2, `CHUAN_DIAGRAM_VA_MAU_PAPER.md` |
| Chuẩn màu để đăng paper | Bảng màu Okabe–Ito kèm ký hiệu và gạch nền để đọc được khi in đen trắng | `hinh/fig_00_color_palette_grayscale_check.png` |
| Đưa các mô hình lên thang R², thêm tham số tuning | 11 mô hình và 2 mốc trên cùng 25 fold; công khai không gian tìm và giá trị được chọn | Hình 3, Hình 4, `KET_QUA_MO_HINH_R2_TUNING.md` |
| Minh bạch kết quả, giải thích biến | Đường đi của biến 80 → 66 → 42 cột, 28 → 21 biến; bỏ thêm phí ship còn 20 biến; ý nghĩa, hệ số và khoảng tin cậy; sai số theo phân khúc | Hình 5, Hình 6, `MINH_BACH_BIEN_VA_KET_QUA.md` |

## 2. Quy trình thu thập

![Hình 1](hinh/fig_01_data_collection_pipeline_vi.png)

**Hình 1.** Thu thập và sàng lọc dữ liệu: 1550 tin thô còn 1498 tin của 333 shop.

## 3. Các mô hình trên thang R²

R² tính trên log10(giá), bằng nested cross-validation chia theo shop. Vòng trong chọn tham số trong 30 cấu hình, vòng ngoài chấm điểm trên shop chưa gặp, tổng cộng 25 lượt chấm.

Kết quả chính dùng 20 biến. Nhóm bỏ phí ship khỏi 21 biến của đồ án vì ở shop lớn nhất biến này gần như cho biết giá (mục 5). Quyết định đưa ra sau khi đã có số của cả hai bộ, nên cả hai đều được trình bày.

![Hình 2](hinh/fig_02_methodology_framework_vi.png)

**Hình 2.** Khung đánh giá mô hình.

| Mô hình | R², 20 biến (chính) | Hơn OLS | R², 21 biến (đối chiếu) | Hơn OLS |
|---|---:|---:|---:|---:|
| Extra Trees | **0,593** | +0,075 | 0,617 | +0,055 |
| Random Forest | 0,570 | +0,052 | 0,589 | +0,028 |
| Gradient Boosting | 0,564 | +0,047 | 0,606 | +0,045 |
| XGBoost | 0,563 | +0,045 | 0,599 | +0,038 |
| HistGradientBoosting | 0,552 | +0,034 | 0,583 | +0,021 |
| SVR-RBF | 0,550 | +0,032 | 0,592 | +0,031 |
| Ridge | 0,521 | +0,003 | 0,564 | +0,003 |
| ElasticNet | 0,519 | +0,001 | 0,565 | +0,004 |
| Lasso | 0,519 | +0,001 | 0,562 | +0,001 |
| OLS | 0,518 | – | 0,561 | – |
| Cây quyết định | 0,460 | −0,058 | 0,445 | −0,116 |
| Mốc: chỉ nhóm thương hiệu | 0,299 |  | 0,299 |  |
| Mốc: giá trung bình | −0,050 |  | −0,050 |  |

![Hình 3](hinh/fig_03_unified_r2_comparison_bo_phi_ship_vi.png)

**Hình 3.** Các mô hình trên cùng một thang R² (20 biến).

- **Extra Trees dự đoán tốt nhất**, OLS vẫn dùng để giải thích vì đọc được từng hệ số.
- **Chưa đủ bằng chứng thống kê để nói mô hình nào hơn OLS.** Sau hiệu chỉnh Holm, Extra Trees có p = 0,078 với 20 biến và 0,575 với 21 biến.
- **Tuning lợi ít với mô hình tổ hợp**: +0,017 đến +0,045 R² với 20 biến (+0,009 đến +0,033 với 21 biến).
- **Chia ngẫu nhiên làm mô hình cây trông tốt hơn thực tế.** Trên tập train cũ, Random Forest hơn OLS 0,070 khi chia ngẫu nhiên nhưng chỉ 0,036 khi chia theo shop (21 biến: 0,094 và 0,003).

![Hình 4](hinh/fig_04_hyperparameter_tuning_curves_bo_phi_ship_vi.png)

**Hình 4.** R² thay đổi theo tham số tuning (20 biến).

**Chia ngẫu nhiên lạc quan tới mức nào?** R² khi chia ngẫu nhiên cao hơn khi chia theo shop 0,042 ở OLS (KTC 95%: 0,019–0,063) và 0,119 ở XGBoost (0,059–0,175). Kết quả vẫn vậy khi bỏ shop lớn nhất. Sai số cũng giảm khi dữ liệu học có thêm tin của chính shop đó, nhưng nhóm chưa tách được đó là do dấu hiệu của shop hay do sản phẩm giống nhau.

![Hình 7](hinh/fig_07_seller_leakage_gap_vi.png)

**Hình 7.** (a) Khoảng chênh R² giữa hai cách chia; (b) sai số khi dữ liệu học có k tin cùng shop. Chi tiết: `PHAN_TICH_BO_SUNG.md`.

## 4. Các biến đưa vào mô hình

![Hình 5](hinh/fig_05_ols_hc3_forest_plot_academic_bo_phi_ship_vi.png)

**Hình 5.** Giá thay đổi bao nhiêu phần trăm theo từng biến, các biến khác giữ nguyên (20 biến).

Bốn liên hệ giữ dấu ở mọi phép thử, với cả 20 và 21 biến: thương hiệu lớn, hàng không thương hiệu mượn tên hãng lớn, bảo hành từ 12 tháng, và % đánh giá tích cực của shop. Đây là liên hệ, không phải quan hệ nhân quả.

![Hình 6](hinh/fig_06_feature_importance_and_error_audit_bo_phi_ship_vi.png)

**Hình 6.** (a) Độ quan trọng của biến; (b) sai số theo phân khúc (20 biến). Mô hình yếu nhất ở hàng đắt: tin trên 455 nghìn đồng có sai số trung vị 75%.

## 5. Khác gì so với báo cáo đã nộp

| Báo cáo đã nộp | Kết quả kiểm lại |
|---|---|
| Giữ OLS vì không mô hình nào hơn từ 0,03 R² | Có mô hình vượt ngưỡng này: 6 mô hình với 20 biến, 4 mô hình với 21 biến. Đánh giá mới dùng cả 1498 tin và thử nhiều mô hình hơn |
| Phí ship là biến bình thường | Ở shop lớn nhất (278 tin), phí ship gần như cho biết giá. Bỏ biến này, CV theo shop của OLS giảm từ 0,573 xuống 0,532. Paper bỏ biến này khỏi bộ chính |
| Thương hiệu nhỏ có ý nghĩa thống kê | Không chắc khi tính đến việc các tin cùng shop không độc lập: p = 0,062 với 21 biến, 0,019 với 20 biến, và 0,059 với 20 biến khi dùng wild bootstrap |
| Lấy lại được 116 trong 149 trang | Đếm từ dữ liệu là 117 |
| Chỉ nói đợt 1 không gặp CAPTCHA ở trang chi tiết | Đợt 2 dừng bốn lần vì CAPTCHA |

## 6. Hạn chế

- Một sàn, một loại hàng, hai ngày thu thập; mẫu lấy từ kết quả tìm kiếm nên không đại diện cho thị trường.
- Các biến được chọn trên phần lớn dữ liệu dùng để chấm, nên R² có thể hơi lạc quan. Việc bỏ phí ship được chốt sau khi thấy kết quả.
- Hai tập test đã được xem trong đồ án, nên chỉ dùng để tham khảo.
- Dữ liệu không có dòng sản phẩm cụ thể, nên mô hình không phân biệt được hàng cao cấp.

## 7. Nhóm xin ý kiến thầy

1. Điều khoản hiện hành của Lazada cấm thu thập tự động và dùng nội dung để huấn luyện mô hình khi chưa có phép bằng văn bản. Nhóm có được dùng bộ dữ liệu này để công bố không, và có nên đóng quyền xem dữ liệu thô không?
2. Bản nộp ngày 12/01 cần ở dạng nào: báo cáo sửa lại, phụ lục, hay bản thảo paper?
3. Nên nhắm hội nghị hay tạp chí nào, viết tiếng Việt hay tiếng Anh?
4. Thầy có tham gia đứng tên tác giả không?
5. Trọng tâm bài nên là giải thích giá, hay cách đánh giá mô hình theo shop?

Khung bản thảo paper: `BAN_THAO_PAPER.md`. Kiểm lại số trong mục 3: `notebooks/09_paper_tuning_r2_minh_bach.ipynb`.
