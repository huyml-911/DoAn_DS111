# -*- coding: utf-8 -*-
"""Kiểm tra nhanh tình trạng đồ án DS111 (harness).

Chạy:  python tools/kiem_tra_tien_do.py      (từ thư mục DoAn_DS111, hoặc đường dẫn đầy đủ)

Kiểm tra:
  1. Tập dữ liệu sạch: có tồn tại, kích thước, số cột có ô trống.
  2. Từng notebook: đã chạy hết chưa, có ô lỗi không, có cũ hơn tập sạch không
     (cũ hơn = số liệu trong notebook có thể không còn đúng → cần chạy lại).
  3. Các đầu ra còn thiếu theo PIPELINE_DO_AN.md (notebook 04, dashboard, báo cáo).
Không sửa file nào. Mã thoát 1 nếu có notebook lỗi hoặc cần chạy lại.
"""
import glob
import json
import os
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")
GOC = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SACH = os.path.join(GOC, "data", "clean", "lazada_tai_nghe_clean.csv")
CAN_CO = {
    "notebooks/01_lam_sach_du_lieu.ipynb": "GĐ2–3 làm sạch",
    "notebooks/02_eda.ipynb": "GĐ4 EDA",
    "notebooks/03_tuong_quan_anova.ipynb": "GĐ5 tương quan + ANOVA",
    "notebooks/04_chuan_bi_dac_trung.ipynb": "GĐ6a chuẩn bị đặc trưng",
    "notebooks/05_mo_hinh.ipynb": "GĐ6b mô hình dự đoán giá",
    "notebooks/06_so_sanh_mo_hinh.ipynb": "GĐ6c so sánh 3 kiểu mô hình",
    "dashboard/*.pbix": "GĐ7 dashboard",
    "bao_cao/*_Bao_cao.docx": "GĐ8 báo cáo (docx)",
    "bao_cao/*_Slide.pptx": "GĐ8 slide",
}


def tg(p):
    return datetime.fromtimestamp(os.path.getmtime(p)).strftime("%d/%m %H:%M")


def kiem_notebook(p):
    nb = json.load(open(p, encoding="utf-8"))
    code = [c for c in nb["cells"] if c["cell_type"] == "code"]
    chua_chay = sum(1 for c in code if c.get("execution_count") is None)
    loi = sum(1 for c in code for o in c.get("outputs", []) if o.get("output_type") == "error")
    return len(code), chua_chay, loi


NAM_HAN = 2026   # năm của các mốc "Hạn: dd/mm" trong CHECKLIST.md


def kiem_checklist():
    """Đọc CHECKLIST.md: so ô đã tick với file "Bằng chứng". Trả về số dòng '!!' (đã tick mà thiếu file)."""
    p = os.path.join(GOC, "CHECKLIST.md")
    if not os.path.exists(p):
        print("   (chưa có CHECKLIST.md)")
        return 0
    import re
    xong = tong = loi = qua_han = 0
    for dong in open(p, encoding="utf-8"):
        m = re.match(r"\s*- \[( |x|X)\] \*\*(\w+)\*\* (.*)", dong)
        if not m:
            continue
        tick, ma, noi_dung = m.group(1).lower() == "x", m.group(2), m.group(3)
        tong += 1; xong += tick
        bang_chung = []
        if "Bằng chứng:" in noi_dung:
            bang_chung = re.findall(r"`([^`]+)`", noi_dung.split("Bằng chứng:", 1)[1])
        co_file = all(glob.glob(os.path.join(GOC, b)) for b in bang_chung) if bang_chung else None
        ten = re.split(r" — ", noi_dung)[0][:60]
        han = re.search(r"Hạn: (\d{1,2})/(\d{1,2})", noi_dung)
        tre = ""
        if han and not tick:
            import datetime
            ngay_han = datetime.date(NAM_HAN, int(han.group(2)), int(han.group(1)))
            con = (ngay_han - datetime.date.today()).days
            tre = f"QUÁ HẠN {-con} ngày ({han.group(0)[5:]})" if con < 0 else ("HẠN HÔM NAY" if con == 0 else "")
            if con < 0:
                qua_han += 1
        if tick and co_file is False:
            nhan = "!! "; loi += 1; them = "đã tick nhưng THIẾU file: " + ", ".join(b for b in bang_chung if not glob.glob(os.path.join(GOC, b)))
        elif not tick and co_file:
            nhan = "?? "; them = "đã có file, nhớ tick"
        else:
            nhan = "[x]" if tick else "[ ]"; them = ""
        print(f"   {nhan} {ma:4s} {ten:60s} {them} {tre}".rstrip())
    print(f"   → Xong {xong}/{tong} việc" + (f"; {qua_han} việc QUÁ HẠN" if qua_han else ""))
    return loi


def main():
    van_de = 0
    print(f"Đồ án: {GOC}\n")
    print("1. Tập dữ liệu sạch")
    t_sach = None
    if os.path.exists(SACH):
        import pandas as pd
        d = pd.read_csv(SACH)
        t_sach = os.path.getmtime(SACH)
        print(f"   {os.path.relpath(SACH, GOC)}: {d.shape[0]} dòng × {d.shape[1]} cột, "
              f"{int((d.isna().sum() > 0).sum())} cột có ô trống (cố ý, xem HANDOFF), cập nhật {tg(SACH)}")
    else:
        print("   CHƯA CÓ tập sạch → chạy notebook 01"); van_de += 1

    print("\n2. Notebook")
    for p in sorted(glob.glob(os.path.join(GOC, "notebooks", "*.ipynb"))):
        n, chua, loi = kiem_notebook(p)
        ghi_chu = []
        if chua: ghi_chu.append(f"{chua}/{n} ô chưa chạy")
        if loi: ghi_chu.append(f"{loi} ô LỖI")
        if t_sach and not os.path.basename(p).startswith("01") and os.path.getmtime(p) < t_sach:
            ghi_chu.append("CŨ HƠN tập sạch → cần chạy lại, sửa số liệu trong phần chữ")
        if ghi_chu: van_de += 1
        print(f"   {'OK ' if not ghi_chu else '!! '} {os.path.basename(p):32s} {n:3d} ô code, sửa {tg(p)}  {'; '.join(ghi_chu)}")

    print("\n3. Đầu ra theo pipeline")
    for mau, ten in CAN_CO.items():
        co = glob.glob(os.path.join(GOC, mau))
        print(f"   {'[x]' if co else '[ ]'} {ten:26s} {mau}")
    print("\n4. Checklist nộp bài (CHECKLIST.md)")
    van_de += kiem_checklist()
    print("\nKết luận:", "không có vấn đề" if not van_de else f"{van_de} vấn đề cần xử lý (dòng có '!!')")
    return 1 if van_de else 0


if __name__ == "__main__":
    sys.exit(main())
