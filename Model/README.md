# Thư mục `Model/` – Lưu trọng số mô hình sau khi huấn luyện

Thư mục này lưu lại **trọng số (hệ số hồi quy) và cấu hình của mô hình cuối cùng** sau khi chạy xong `notebooks/05_mo_hinh.ipynb` (Mục 7 – KB-M5):

- `ols_M2c_gon_chan_ship_v1.json`: toàn bộ công thức, hệ số OLS (trọng số), p-value HC3, trung vị điền khuyết và chỉ số đánh giá (dùng `HoiQuyTuyenTinh.tai(...)` để nạp lại dự đoán).
- `trong_so_ols_M2c_v1.csv`: bảng trọng số đầy đủ (hệ số, sai số chuẩn HC3, t, p-value, khoảng tin cậy 95%, % thay đổi giá) dễ mở bằng Excel / đọc trong báo cáo.
- `hopden_M2c_gon_chan_ship_v1.joblib` & `.json` *(tùy chọn)*: mô hình Random Forest kiểm chứng trên cùng công thức.
