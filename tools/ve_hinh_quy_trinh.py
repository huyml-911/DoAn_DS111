"""Vẽ hình quy trình phân tích cho báo cáo (mục 3) -> bao_cao/hinh/hinh_00_quy_trinh.png.

Chạy: python tools/ve_hinh_quy_trinh.py
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

sys.stdout.reconfigure(encoding="utf-8")

GOC = Path(__file__).resolve().parents[1]
RA = GOC / "bao_cao" / "hinh" / "hinh_00_quy_trinh.png"

plt.rcParams["font.family"] = "DejaVu Sans"

MAU = {
    "du_lieu": ("#E8F1FB", "#2E6DB4"),
    "phan_tich": ("#EAF6EC", "#2E8B47"),
    "mo_hinh": ("#FDF1E3", "#C46A10"),
    "ung_dung": ("#F1ECF8", "#6A47A8"),
}

W, H = 3.0, 1.55  # kích thước mỗi khung


def khung(ax, x, y, tieu_de, noi_dung, loai, w=W, h=H):
    nen, vien = MAU[loai]
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=nen, ec=vien, lw=1.6))
    ax.text(x, y + h / 2 - 0.25, tieu_de, ha="center", va="center",
            fontsize=9.8, fontweight="bold", color=vien)
    ax.text(x, y - 0.12, noi_dung, ha="center", va="center",
            fontsize=8.3, color="#222222", linespacing=1.35)


def mui_ten(ax, p1, p2, cong=0.0):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=14,
                                 lw=1.4, color="#555555",
                                 connectionstyle=f"arc3,rad={cong}"))


fig, ax = plt.subplots(figsize=(13, 6.2))
ax.set_xlim(0, 16.2)
ax.set_ylim(0.7, 7.3)
ax.axis("off")

# Hàng trên: dữ liệu -> EDA ∥ kiểm định -> chốt biến
y1 = 5.6
khung(ax, 1.8, y1, "1. Thu thập",
      "Lazada.vn, 2 đợt\n13/11 và 19/11/2026\n5 từ khóa, Chrome thật\n1550 dòng × 80 cột", "du_lieu")
khung(ax, 5.4, y1, "2. Làm sạch",
      "loại 51 dòng (trùng, thiếu\nchi tiết, không phải tai nghe)\nđánh giá 6 tiêu chí chất lượng\n1499 dòng × 66 cột", "du_lieu")
khung(ax, 9.0, y1 + 0.95, "3a. Thăm dò (EDA)",
      "đơn biến → hai biến\n→ nhiều biến\n9 phát hiện có số liệu", "phan_tich", h=1.45)
khung(ax, 9.0, y1 - 0.95, "3b. Kiểm định",
      "Pearson, Spearman, Kendall\nANOVA 1 và 2 yếu tố", "phan_tich", h=1.45)
khung(ax, 12.6, y1, "4. Chốt biến",
      "góc nhìn người mua\n(chỉ bỏ giá gốc)\nbảng đặc trưng (ABT)\nchia train / test cố định", "phan_tich")

mui_ten(ax, (3.3, y1), (3.9, y1))
mui_ten(ax, (6.9, y1 + 0.2), (7.5, y1 + 0.85))
mui_ten(ax, (6.9, y1 - 0.2), (7.5, y1 - 0.85))
mui_ten(ax, (10.5, y1 + 0.85), (11.1, y1 + 0.2))
mui_ten(ax, (10.5, y1 - 0.85), (11.1, y1 - 0.2))

# Hàng dưới: mô hình -> kiểm chứng -> test -> ứng dụng
y2 = 1.75
khung(ax, 1.8, y2, "5. Mô hình OLS",
      "khung hướng đối tượng\ncông thức lưu JSON\nchọn M2c bằng CV theo shop", "mo_hinh")
khung(ax, 5.4, y2, "6. Hộp đen kiểm chứng",
      "Random Forest, cây quyết định,\nGradient Boosting\ncùng biến, so R² CV theo shop", "mo_hinh")
khung(ax, 9.0, y2, "7. Đánh giá trên test",
      "chạy một lần duy nhất\nR² 0,551 (test)\nR² 0,523 (shop mới)", "mo_hinh")
khung(ax, 12.6, y2, "8. Ứng dụng",
      "giá này có hợp lý không?\n177 tin đắt, 155 tin rẻ hơn hẳn\ndashboard Power BI 3 trang\nworkbook Excel", "ung_dung")

mui_ten(ax, (3.3, y2), (3.9, y2))
mui_ten(ax, (6.9, y2), (7.5, y2))
mui_ten(ax, (10.5, y2), (11.1, y2))
# từ bước 4 xuống bước 5
y_giua = (y1 - H / 2 + y2 + H / 2) / 2
ax.plot([12.6, 12.6, 1.8], [y1 - H / 2, y_giua, y_giua], color="#555555", lw=1.4)
mui_ten(ax, (1.8, y_giua), (1.8, y2 + H / 2))

# Chú thích
cx = 14.55
for i, (loai, nhan) in enumerate([("du_lieu", "Dữ liệu"), ("phan_tich", "Phân tích"),
                                  ("mo_hinh", "Mô hình"), ("ung_dung", "Ứng dụng")]):
    nen, vien = MAU[loai]
    yy = 4.3 - i * 0.5
    ax.add_patch(FancyBboxPatch((cx, yy - 0.15), 0.35, 0.3, boxstyle="round,pad=0.01",
                                fc=nen, ec=vien, lw=1.3))
    ax.text(cx + 0.5, yy, nhan, va="center", fontsize=9)

fig.savefig(RA, dpi=200, bbox_inches="tight", facecolor="white")
print("Đã lưu", RA.relative_to(GOC))
