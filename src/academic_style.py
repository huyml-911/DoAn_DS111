# -*- coding: utf-8 -*-
"""
academic_style.py – Quy chuẩn bảng màu, kiểu chữ và xuất hình công bố khoa học (Paper).

Áp dụng cho giai đoạn phát triển bài báo khoa học từ đồ án DS111:
  1. Hệ màu Okabe–Ito (2008; Wong 2011, Nature Methods): chọn để người mù màu đỏ–lục phân biệt được.
     Hệ này KHÔNG tự động tách nhau khi in xám: vermilion và xám trung tính gần như cùng độ sáng.
  2. Mã hóa kép: màu luôn đi kèm marker, hatch hoặc kiểu nét, để bản in xám vẫn đọc được.
  3. Xuất PDF (font TrueType, Type 42), SVG và PNG từ 300 DPI.
Nguồn của các quy định: paper/CHUAN_DIAGRAM_VA_MAU_PAPER.md.
"""
from __future__ import annotations

from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------------------------
# 1. Bảng màu Okabe–Ito
# ---------------------------------------------------------------------------
OKABE_ITO: dict[str, str] = {
    "blue": "#0072B2",            # Mô hình chính (OLS) / Dữ liệu / Đường chuẩn
    "vermilion": "#D55E00",       # Nhấn mạnh / Có ý nghĩa thống kê (p < 0.05) / Group-CV
    "bluish_green": "#009E73",    # Tổ hợp cây (RF, GBDT) / Làm sạch / Hợp lệ
    "orange": "#E69F00",          # Cây quyết định / Cảnh báo trung bình
    "sky_blue": "#56B4E9",        # Hồi quy điều chuẩn (Ridge/Lasso) / KTC 95%
    "reddish_purple": "#CC79A7",  # Phi tuyến hạt nhân (SVR) / Ứng dụng
    "yellow": "#F0E442",          # Chỉ dùng làm màu tô có viền đậm #222222
    "charcoal": "#222222",        # Mực chính / Đường tham chiếu
    "neutral_gray": "#7F7F7F",    # Không có ý nghĩa (p >= 0.05) / Mốc M0
}

# Thứ tự chuỗi màu mặc định cho biểu đồ nhiều nhóm (tránh dùng vàng sáng đứng một mình)
ACADEMIC_CYCLE: list[str] = [
    OKABE_ITO["blue"],
    OKABE_ITO["vermilion"],
    OKABE_ITO["bluish_green"],
    OKABE_ITO["orange"],
    OKABE_ITO["reddish_purple"],
    OKABE_ITO["sky_blue"],
    OKABE_ITO["neutral_gray"],
]

# Bảng màu cũ của đồ án môn học (chỉ giữ để đối chiếu kiểm chứng)
LEGACY_DS111_PALETTE: dict[str, str] = {
    "legacy_blue": "#2A78D6",
    "legacy_orange": "#EB6834",
    "legacy_green": "#2E9E6A",
    "legacy_red": "#D62728",
    "legacy_purple": "#6A47A8",
}

# Mã hóa kép cho bản in đen trắng
HATCH_PATTERNS: list[str] = ["", "//", "\\\\", "..", "xx", "++", "--"]
MARKER_STYLES: list[str] = ["o", "s", "^", "D", "v", "P", "X"]
LINE_STYLES: list[str] = ["-", "--", "-.", ":"]

# Phong cách ô khối cho Diagram học thuật (nền nhạt độ sáng cao + viền tương phản mạnh)
DIAGRAM_BOX_STYLES: dict[str, dict[str, object]] = {
    "acquisition": {"fc": "#EBF3FA", "ec": "#0072B2", "ls": "-", "lw": 1.3, "title": "#004E7A"},
    "harmonization": {"fc": "#EDF7F4", "ec": "#009E73", "ls": "-", "lw": 1.3, "title": "#006B4E"},
    "statistical": {"fc": "#FFF6E5", "ec": "#B27800", "ls": "-", "lw": 1.3, "title": "#7F5500"},
    "modeling": {"fc": "#FCEEE8", "ec": "#D55E00", "ls": "-", "lw": 1.4, "title": "#9C4100"},
    "artifact": {"fc": "#F3EFFA", "ec": "#5A3E85", "ls": "-", "lw": 1.5, "title": "#3F2A60"},
    "exclusion": {"fc": "#F6F6F6", "ec": "#555555", "ls": "--", "lw": 1.1, "title": "#333333"},
    "swimlane": {"fc": "#FAFAFA", "ec": "#8A8A8A", "ls": "--", "lw": 0.9, "title": "#222222"},
}

# Colormap
CMAP_SEQUENTIAL = "cividis"   # Tuần tự đồng đều nhận thức (perceptually uniform)
CMAP_DIVERGING = "RdBu_r"     # Phân kỳ tương quan [-1, +1] an toàn cho mù màu đỏ-lục

# Kích thước khổ giấy chuẩn tạp chí (đơn vị inch; 1 inch = 25.4 mm)
SINGLE_COL_WIDTH = 3.5        # 88.9 mm (một cột IEEE; Elsevier 90 mm)
DOUBLE_COL_WIDTH = 7.16       # 182 mm (hai cột IEEE; Elsevier 190 mm; Springer 174 mm)


# ---------------------------------------------------------------------------
# 2. Thiết lập Matplotlib rcParams chuẩn bài báo khoa học
# ---------------------------------------------------------------------------
def apply_academic_rcparams(base_fontsize: float = 9.5, font: str | None = None) -> None:
    """Cấu hình Matplotlib cho hình bài báo, hỗ trợ tiếng Việt.

    font: đặt font này lên đầu danh sách (ví dụ "Arial", nằm trong danh sách IEEE khuyến nghị).
    Để None thì giữ thứ tự cũ (DejaVu Sans trước).
    """
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "font.size": base_fontsize,
        "axes.titlesize": base_fontsize + 1.0,
        "axes.titleweight": "bold",
        "axes.labelsize": base_fontsize,
        "axes.labelweight": "normal",
        "axes.edgecolor": "#333333",
        "axes.linewidth": 0.8,
        "axes.grid": True,
        "axes.axisbelow": True,
        "axes.prop_cycle": mpl.cycler(color=ACADEMIC_CYCLE),
        "grid.color": "#E6E6E6",
        "grid.linestyle": "-",
        "grid.linewidth": 0.6,
        "xtick.labelsize": base_fontsize - 0.8,
        "ytick.labelsize": base_fontsize - 0.8,
        "xtick.direction": "out",
        "ytick.direction": "out",
        "xtick.color": "#222222",
        "ytick.color": "#222222",
        "legend.fontsize": base_fontsize - 0.8,
        "legend.frameon": True,
        "legend.facecolor": "#FFFFFF",
        "legend.edgecolor": "#CCCCCC",
        "legend.framealpha": 0.95,
        "figure.facecolor": "#FFFFFF",
        "savefig.facecolor": "#FFFFFF",
        "savefig.dpi": 300,
        # Nhúng font TrueType (Type 42) thay cho mặc định Type 3 của Matplotlib
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
    })
    if font:
        mpl.rcParams["font.sans-serif"] = [font] + [f for f in mpl.rcParams["font.sans-serif"] if f != font]


def save_academic_figure(
    fig: plt.Figure,
    base_path: str | Path,
    dpi: int = 300,
    formats: tuple[str, ...] = ("pdf", "svg", "png"),
    tight: bool = True,
) -> list[Path]:
    """Lưu hình ở PDF, SVG và PNG.

    tight=True (mặc định) cắt sát nội dung nên khổ file KHÁC figsize: chèn vào cột 7,16 inch thì cỡ chữ
    đổi theo tỉ lệ. tight=False giữ đúng figsize, cỡ chữ khai báo chính là cỡ chữ khi in.
    """
    base = Path(base_path)
    if base.suffix.lower() in {".png", ".pdf", ".svg", ".eps"}:
        base = base.with_suffix("")
    base.parent.mkdir(parents=True, exist_ok=True)
    saved: list[Path] = []
    for ext in formats:
        out = base.with_suffix(f".{ext}")
        kwargs = {"facecolor": "white"}
        if tight:
            kwargs.update(bbox_inches="tight", pad_inches=0.06)
        if ext.lower() in {"png", "jpg", "jpeg", "tiff"}:
            kwargs["dpi"] = dpi
        fig.savefig(out, **kwargs)
        saved.append(out)
    return saved


# ---------------------------------------------------------------------------
# 3. Công cụ đo độ sáng, tương phản WCAG 2.1 và mô phỏng mù màu / in thang xám
# ---------------------------------------------------------------------------
def hex_to_rgb01(hex_color: str) -> np.ndarray:
    """Chuyển mã hex '#RRGGBB' sang mảng numpy RGB trong [0, 1]."""
    h = hex_color.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)], dtype=float)


def rgb01_to_hex(rgb: np.ndarray) -> str:
    """Chuyển mảng RGB [0, 1] về mã hex '#RRGGBB'."""
    c = np.clip(np.round(rgb * 255.0), 0, 255).astype(int)
    return f"#{c[0]:02X}{c[1]:02X}{c[2]:02X}"


def hex_to_cmyk_pct(hex_color: str) -> tuple[int, int, int, int]:
    """Ước tính thông số hệ màu in ấn CMYK (%) từ mã màu sRGB."""
    r, g, b = hex_to_rgb01(hex_color)
    k = 1.0 - max(r, g, b)
    if k >= 1.0 - 1e-9:
        return (0, 0, 0, 100)
    c = (1.0 - r - k) / (1.0 - k)
    m = (1.0 - g - k) / (1.0 - k)
    y = (1.0 - b - k) / (1.0 - k)
    return (round(c * 100), round(m * 100), round(y * 100), round(k * 100))


def _srgb_to_linear(c: np.ndarray) -> np.ndarray:
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def _linear_to_srgb(c: np.ndarray) -> np.ndarray:
    c = np.clip(c, 0.0, 1.0)
    return np.where(c <= 0.0031308, 12.92 * c, 1.055 * (c ** (1.0 / 2.4)) - 0.055)


def relative_luminance(hex_color: str) -> float:
    """Độ sáng tương đối ITU-R BT.709 / WCAG 2.1: Y = 0.2126*R + 0.7152*G + 0.0722*B."""
    lin = _srgb_to_linear(hex_to_rgb01(hex_color))
    return float(0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2])


def wcag_contrast_ratio(hex1: str, hex2: str = "#FFFFFF") -> float:
    """Tỉ lệ tương phản WCAG 2.1 giữa hai màu (mặc định so với nền giấy trắng)."""
    l1, l2 = relative_luminance(hex1), relative_luminance(hex2)
    hi, lo = max(l1, l2), min(l1, l2)
    return float((hi + 0.05) / (lo + 0.05))


# Ma trận của Machado, Oliveira & Fernandes (2009, IEEE TVCG 15(6):1291–1298), mức độ (severity) 1,0,
# đã đối chiếu từng số với bảng của tác giả: https://www.inf.ufrgs.br/~oliveira/pubs_files/CVD_Simulation/CVD_Simulation.html
# Ở đây áp trên RGB tuyến tính.
_MAT_DEUTERANOPIA = np.array([
    [0.367322, 0.860646, -0.227968],
    [0.280085, 0.672501, 0.047413],
    [-0.011820, 0.042940, 0.968881],
])

_MAT_PROTANOPIA = np.array([
    [0.152286, 1.052583, -0.204868],
    [0.114503, 0.786281, 0.099216],
    [-0.003882, -0.048116, 1.051998],
])


def simulate_cvd_hex(hex_color: str, mode: str = "deuteranopia") -> str:
    """Mô phỏng màu sắc dưới góc nhìn mù màu ('deuteranopia', 'protanopia') hoặc in đen trắng ('grayscale')."""
    lin = _srgb_to_linear(hex_to_rgb01(hex_color))
    if mode == "deuteranopia":
        out_lin = _MAT_DEUTERANOPIA @ lin
    elif mode == "protanopia":
        out_lin = _MAT_PROTANOPIA @ lin
    elif mode == "grayscale":
        y = 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
        out_lin = np.array([y, y, y])
    else:
        raise ValueError(f"Chế độ không hợp lệ: {mode}")
    return rgb01_to_hex(_linear_to_srgb(out_lin))


def lightness_lab(hex_color: str) -> float:
    """Độ sáng cảm nhận L* (CIE 1976, 0–100) tính từ Y. Hai màu có L* sát nhau thì in xám sẽ lẫn."""
    y = relative_luminance(hex_color)
    return float(116 * np.cbrt(y) - 16) if y > (6 / 29) ** 3 else float(y * (29 / 3) ** 3)


# ---------------------------------------------------------------------------
# 4. Khối dựng sơ đồ: vẽ trên trục có đơn vị là INCH, bằng đúng khổ in
# ---------------------------------------------------------------------------
INK = "#222222"
DIAGRAM_SHAPES: dict[str, dict[str, object]] = {
    "process": {"fc": "#FFFFFF", "ec": INK, "ls": "-", "lw": 0.9},        # chữ nhật: xử lý
    "data": {"fc": "#E3EFF7", "ec": "#0072B2", "ls": "-", "lw": 0.9},     # bình hành: dữ liệu vào/ra
    "store": {"fc": "#E3EFF7", "ec": "#0072B2", "ls": "-", "lw": 1.1},    # trụ: tập dữ liệu lưu trữ
    "decision": {"fc": "#FFFFFF", "ec": INK, "ls": "-", "lw": 0.9},       # thoi: quyết định
    "exclusion": {"fc": "#F4F4F4", "ec": "#555555", "ls": "--", "lw": 0.9},  # nét đứt: bản ghi bị loại
}


def diagram_canvas(width: float, height: float):
    """Hình đúng khổ in; tọa độ trên trục là inch, gốc ở góc dưới trái."""
    fig = plt.figure(figsize=(width, height))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.axis("off")
    fig._khoi = []
    return fig, ax


def diagram_text(ax, x, y, lines, fontsize=8.0, ha="center", color=INK, spacing=1.28):
    """Viết nhiều dòng, tâm dọc tại y. Dòng bắt đầu bằng '**' được in đậm."""
    dong = [lines] if isinstance(lines, str) else list(lines)
    buoc = fontsize * spacing / 72
    out = []
    for i, d in enumerate(dong):
        dam = d.startswith("**")
        out.append(ax.text(x, y + buoc * ((len(dong) - 1) / 2 - i) - 0.36 * fontsize / 72, d[2:] if dam else d, fontsize=fontsize, ha=ha,
                           va="baseline", color=color, fontweight="bold" if dam else "normal", zorder=5))
    return out


def diagram_node(ax, kind, cx, cy, w, h, lines, fontsize=8.0, **style):
    """Vẽ một khối tâm (cx, cy) và chữ bên trong. Chữ được check_diagram() kiểm tra không tràn khối."""
    from matplotlib.patches import Ellipse, Polygon, Rectangle
    st = {**DIAGRAM_SHAPES[kind], **style}
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    kw = {"facecolor": st["fc"], "edgecolor": st["ec"], "linewidth": st["lw"], "linestyle": st["ls"], "zorder": 3}
    le, dy = 0.04, 0.0
    if kind == "data":
        s = 0.12
        ax.add_patch(Polygon([(x0, y0), (x1 - s, y0), (x1, y1), (x0 + s, y1)], **kw))
        le = 0.10
    elif kind == "decision":
        ax.add_patch(Polygon([(x0, cy), (cx, y1), (x1, cy), (cx, y0)], **kw))
        le = w * 0.14
    elif kind == "store":
        e = 0.13
        ax.add_patch(Ellipse((cx, y0 + e / 2), w, e, **kw))
        ax.add_patch(Rectangle((x0, y0 + e / 2), w, h - e, facecolor=st["fc"], edgecolor="none", zorder=3))
        for x in (x0, x1):
            ax.plot([x, x], [y0 + e / 2, y1 - e / 2], color=st["ec"], lw=st["lw"], zorder=3, solid_capstyle="butt")
        ax.add_patch(Ellipse((cx, y1 - e / 2), w, e, **kw))
        dy = -e / 2
    else:
        ax.add_patch(Rectangle((x0, y0), w, h, **kw))
    t = diagram_text(ax, cx, cy + dy, lines, fontsize)
    ax.figure._khoi.append((t, (x0 + le, y0 + 0.02, x1 - le, y1 - 0.02 + 2 * min(dy, 0))))
    return {"top": (cx, y1), "bottom": (cx, y0), "left": (x0, cy), "right": (x1, cy)}


def diagram_arrow(ax, *points, lw=1.0, color=INK, head=True):
    """Mũi tên gấp khúc vuông góc qua các điểm. Báo lỗi nếu có đoạn chéo."""
    from matplotlib.patches import Polygon
    for (xa, ya), (xb, yb) in zip(points, points[1:]):
        if abs(xa - xb) > 1e-6 and abs(ya - yb) > 1e-6:
            raise ValueError(f"Đoạn chéo: {(xa, ya)} -> {(xb, yb)}")
    p = [np.array(q, float) for q in points]
    if head:
        u = (p[-1] - p[-2]) / np.linalg.norm(p[-1] - p[-2])
        n, goc = np.array([-u[1], u[0]]), p[-1] - 0.085 * u
        ax.add_patch(Polygon([p[-1], goc + 0.034 * n, goc - 0.034 * n], closed=True, facecolor=color, edgecolor="none", zorder=4))
        p[-1] = goc
    ax.plot([q[0] for q in p], [q[1] for q in p], color=color, lw=lw, zorder=2, solid_joinstyle="miter", solid_capstyle="butt")


def check_diagram(fig, min_pt: float = 7.0) -> float:
    """Báo lỗi nếu chữ tràn khối, chữ chồng chữ, chữ ra ngoài hình hoặc nhỏ hơn min_pt. Trả về cỡ chữ nhỏ nhất."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    d = fig.dpi
    hop = lambda t: np.array(t.get_window_extent(r).extents) / d
    for chu, (x0, y0, x1, y1) in getattr(fig, "_khoi", []):
        for t in chu:
            a = hop(t)
            if a[0] < x0 or a[2] > x1 or a[1] < y0 - 0.01 or a[3] > y1 + 0.01:
                raise ValueError(f"Chữ tràn khối: {t.get_text()!r} {a.round(2)} / {np.round((x0, y0, x1, y1), 2)}")
    moi = [t for t in fig.findobj(mpl.text.Text) if t.get_text().strip() and t.get_visible()]
    W, H = fig.get_size_inches()
    o = [hop(t) for t in moi]
    for i, a in enumerate(o):
        if a[0] < 0 or a[1] < 0 or a[2] > W or a[3] > H:
            raise ValueError(f"Chữ ra ngoài hình: {moi[i].get_text()!r}")
        for j in range(i):
            b = o[j]
            if min(a[2], b[2]) - max(a[0], b[0]) > 0.01 and min(a[3], b[3]) - max(a[1], b[1]) > 0.035:
                raise ValueError(f"Chữ chồng nhau: {moi[i].get_text()!r} / {moi[j].get_text()!r}")
    nho = min(t.get_fontsize() for t in moi)
    if nho < min_pt:
        raise ValueError(f"Cỡ chữ nhỏ nhất {nho} pt < {min_pt} pt")
    return nho
