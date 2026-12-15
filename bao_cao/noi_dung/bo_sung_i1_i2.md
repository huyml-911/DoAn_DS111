> Ghi chú: Trí Đào làm thay Trí Phan; đoạn tùy chọn, có thể đưa vào mục 5.1/5.2 hoặc phụ lục. Số liệu lấy từ `notebooks/07_bo_sung_sai_so_va_bonferroni.ipynb` (bảng `bao_cao/bang/nb07_*.csv`).

# Bổ sung: độ tin cậy của kết quả kiểm định và sai số mô hình theo nhóm

**Nhiều kiểm định cùng lúc.** Mười kiểm định ANOVA ở mục 5.1 được hiệu chỉnh Bonferroni (p × 10, so với 0,05) và Holm. Không kết luận nào thay đổi: p gốc lớn nhất trong 9 kiểm định "có khác biệt" là 6,7·10⁻⁴ (H3), vẫn nhỏ hơn ngưỡng 0,005; H5 (lượt bán giữa LazMall và shop thường) vẫn không khác biệt (p = 0,339).

**Khoảng tin cậy 95% của hệ số tương quan** (Fisher z; với Spearman đối chiếu thêm bằng bootstrap 2000 lần, hai cách chênh nhau tối đa 0,009). Trong 13 cặp, chỉ khoảng tin cậy của ρ giữa log tổng bán của shop và log lượt bán chứa 0 (ρ = 0,034; −0,023 đến 0,091). Khoảng hẹp nhất là log số đánh giá – log lượt bán (ρ = 0,841; 0,822 đến 0,858), rộng nhất là log giá – giờ pin (ρ = 0,529; 0,453 đến 0,598) do chỉ 438 sản phẩm khai giờ pin. Tương quan giá – bảo hành theo Spearman (ρ = −0,056; −0,107 đến −0,005) tuy khác 0 nhưng rất yếu.

**Sai số của OLS M2c theo nhóm trên tập test** (chạy lại đúng R² = 0,562, sai số trung vị 45,7%). Mô hình đoán kém nhất ở hai đầu giá: nhóm trên 455 nghìn sai trung vị 68,2% (n = 76) và thường đoán thấp hơn giá thật; nhóm dưới 124 nghìn sai 52,8% (n = 79) và thường đoán cao hơn; nhóm 124–223 nghìn chỉ sai 30,3% (n = 66). Khi thử trên shop mới, hai đầu giá vẫn kém nhất (69,4% và 64,8%). Theo nhóm thương hiệu, chênh lệch không ổn định giữa hai cách chia (cách chia ngẫu nhiên: 37,0% / 52,8% / 45,5% cho không thương hiệu / nhỏ / lớn), nên không kết luận nhóm thương hiệu nào khó đoán hơn.
