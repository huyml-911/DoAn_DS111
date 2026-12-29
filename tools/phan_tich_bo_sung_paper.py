# -*- coding: utf-8 -*-
"""
phan_tich_bo_sung_paper.py – Ba phân tích bổ sung cho bài báo (mục 6 của paper/DE_CUONG_PAPER.md), trên bộ 20 biến.

    python -X utf8 tools/phan_tich_bo_sung_paper.py              tính A, B, C rồi vẽ fig_07 (4 tiến trình)
    python -X utf8 tools/phan_tich_bo_sung_paper.py --chi-ve     chỉ vẽ lại fig_07 từ CSV
    python -X utf8 tools/phan_tich_bo_sung_paper.py --do-thu     chỉ đo thời gian vài lượt học rồi dừng

A. Khoảng chênh R² giữa CV ngẫu nhiên và CV theo shop trên 1498 tin, 5 fold × 5 lần. Fold theo shop là fold ngoài của
   script tuning; fold ngẫu nhiên là hoán vị nhãn fold đó nên cỡ fold bằng nhau tuyệt đối.
   KTC 95%: bootstrap theo shop trên dự đoán ngoài mẫu, KHÔNG học lại mô hình.
B. Sai số trên cùng tập tin khi train có k = 0, 1, 2, 5, 10 tin cùng shop. Mỗi lượt chỉ xét một shop; thêm k tin cùng shop
   thì bớt k tin của shop khác nên cỡ train không đổi. Tập k lồng nhau.
C. Lặp lại A khi bỏ shop lớn nhất.
Siêu tham số cố định = cấu hình được chọn nhiều nhất qua 25 fold ngoài của bo_ship_20 (hòa thì lấy cấu hình gặp trước).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(GOC / "tools"), str(GOC / "src")]
import tuning_va_so_sanh_r2_paper as T  # noqa: E402  (phải nhập trước numpy: module này đặt số luồng BLAS = 1)

import joblib  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.metrics import r2_score  # noqa: E402
from sklearn.model_selection import GroupKFold  # noqa: E402

BANG, HINH, BO = T.BANG, GOC / "paper" / "hinh", "bo_ship_20"
MO_HINH = ["OLS", "Ridge", "SVR", "RF", "ET", "GB", "XGB"]
CHINH = ["OLS", "RF", "ET", "GB", "XGB"]        # các mô hình trong đề bài; Ridge, SVR thêm vì rẻ
SO_BOOT, SEED = 10000, 42
K_CUNG_SHOP, N_TOI_THIEU, TRAN_CHAM, LAP_B = [0, 1, 2, 5, 10], 12, 20, 5


# ------------------------------------------------------------------ siêu tham số và học
def tham_so_co_dinh():
    f = pd.read_csv(BANG / "bang_so_sanh_tung_fold.csv")
    f = f[(f.giao_thuc == "long_cv") & (f.bo_bien == BO) & (f.cau_hinh == "tuned")].sort_values(["lap", "fold"])
    ts, dong = {"OLS": None}, []
    for ma in MO_HINH[1:]:
        g = f[f.ma == ma].tham_so
        assert len(g) == 25
        dem = g.value_counts(sort=False)
        chon = next(x for x in g if dem[x] == dem.max())
        ts[ma] = json.loads(chon)
        dong.append({"ma": ma, "so_fold_chon": int(dem.max()), "so_cau_hinh_hoa": int((dem == dem.max()).sum()), "tham_so": chon})
    return ts, pd.DataFrame(dong)


def du_doan(tr, te, ts):
    """Dự đoán của mọi mô hình trên te; tiền xử lý học trên tr."""
    X = {ch: T.bien_doi(tr, te, BO, ch) for ch in (True, False)}
    ra = {}
    for ma in ts:
        a, b = X[T.MO_HINH[ma][2]]
        ra[ma] = T.tao(ma, ts[ma]).fit(a, tr.log_price).predict(b)
    return ra


# ------------------------------------------------------------------ A và C
def nhan_fold(d):
    """{(cách chia, lần lặp): nhãn fold}. Nhãn ngẫu nhiên là hoán vị của nhãn theo shop: cùng cỡ fold."""
    nhan = {}
    for r in range(T.SO_LAP):
        v = np.empty(len(d), int)
        for f, (_, j) in enumerate(GroupKFold(T.K_NGOAI, shuffle=True, random_state=r).split(d, groups=d.seller_name)):
            v[j] = f
        nhan["shop", r], nhan["ngau_nhien", r] = v, np.random.default_rng(SEED + r).permutation(v)
    return nhan


def viec_cv(d, nhan, cach, r, f, ts):
    te = nhan == f
    if cach == "shop":
        T.khong_trung_shop(d[~te], d[te])
    return cach, r, te, du_doan(d[~te], d[te], ts)


def chay_cv(d, ts, song_song):
    nhan = nhan_fold(d)
    kq = song_song(joblib.delayed(viec_cv)(d, v, c, r, f, ts) for (c, r), v in nhan.items() for f in range(T.K_NGOAI))
    P = {(c, ma): np.full((T.SO_LAP, len(d)), np.nan) for c in ("ngau_nhien", "shop") for ma in ts}
    for c, r, te, p in kq:
        for ma, v in p.items():
            P[c, ma][r, te] = v
    assert all(np.isfinite(v).all() for v in P.values())
    lo = {r: np.mean([d.seller_name[nhan["ngau_nhien", r] == f].isin(d.seller_name[nhan["ngau_nhien", r] != f]).mean() for f in range(5)])
          for r in range(T.SO_LAP)}
    print(f"  chia ngẫu nhiên: {100 * np.mean(list(lo.values())):.1f}% tin chấm có shop nằm trong train")
    return P


def r2_boot(d, P):
    """R² gộp (trung bình 5 lần lặp) ở mẫu gốc (cột 0) và SO_BOOT mẫu lấy lại shop; mọi cấu hình dùng chung các lần lấy."""
    y, g = d.log_price.values, pd.factorize(d.seller_name)[0]
    S = g.max() + 1
    tong = lambda v: np.bincount(g, v, S)
    W = np.vstack([np.ones(S), np.random.default_rng(SEED).multinomial(S, np.full(S, 1 / S), SO_BOOT)])
    n, sy, sy2 = W @ tong(np.ones(len(y))), W @ tong(y), W @ tong(y * y)
    sst = sy2 - sy ** 2 / n
    R = {k: 1 - W @ tong(((y - p) ** 2).mean(0)) / sst for k, p in P.items()}
    k0 = ("shop", "OLS")
    assert np.isclose(R[k0][0], np.mean([r2_score(y, p) for p in P[k0]]))
    return R


def ktc(v):
    lo, hi = np.quantile(v[1:], [.025, .975])
    return v[0], lo, hi


def tom_tat_cv(d, P, mau):
    R, dong = r2_boot(d, P), []
    for ma in MO_HINH:
        nn, sh = R["ngau_nhien", ma], R["shop", ma]
        a, b = nn - R["ngau_nhien", "OLS"], sh - R["shop", "OLS"]
        q = {"mau": mau, "so_tin": len(d), "so_shop": d.seller_name.nunique(), "ma": ma, "mo_hinh": T.MO_HINH[ma][0]}
        for ten, v in [("r2_ngau_nhien", nn), ("r2_shop", sh), ("chenh", nn - sh), ("hon_ols_ngau_nhien", a), ("hon_ols_shop", b), ("giam_loi_the", a - b)]:
            q[ten], q[ten + "_duoi"], q[ten + "_tren"] = ktc(v)
        dong.append(q)
    b = pd.DataFrame(dong)
    b["hang_ngau_nhien"], b["hang_shop"] = (b[c].rank(ascending=False).astype(int) for c in ("r2_ngau_nhien", "r2_shop"))
    return b


# ------------------------------------------------------------------ B
def viec_b(shop, lap, ts):
    A = T.ABT
    rng = np.random.default_rng([SEED, lap, int(np.flatnonzero(A.seller_name.unique() == shop)[0])])
    cung, khac = rng.permutation(np.flatnonzero(A.seller_name == shop)), rng.permutation(np.flatnonzero(A.seller_name != shop))
    kmax = max(K_CUNG_SHOP)
    cham, kho = cung[kmax:kmax + TRAN_CHAM], cung[:kmax]
    te, dong = A.iloc[cham], []
    for k in K_CUNG_SHOP:
        hoc = np.r_[khac[k:], kho[:k]]
        tr = A.iloc[hoc]
        # tự kiểm thiết kế
        assert (tr.seller_name == shop).sum() == k and len(tr) == len(khac) and len(set(hoc)) == len(hoc) and not set(hoc) & set(cham)
        for ma, p in du_doan(tr, te, ts).items():
            e = te.log_price.values - p
            dong.append({"shop": shop, "so_tin_shop": len(cung), "lap": lap, "k": k, "ma": ma, "n_train": len(tr), "n_cham": len(te),
                         "mae_log10": np.abs(e).mean(), "rmse_log10": np.sqrt((e ** 2).mean()), "lech_tb": e.mean()})
    return dong


def tom_tat_b(b):
    """Trung bình theo shop, mỗi shop một trọng số; KTC bootstrap theo shop (cùng các lần lấy cho mọi mô hình và mọi k)."""
    co = b.groupby("shop").so_tin_shop.first()
    dong = []
    for nhom, ds in [("chinh", co.index), ("shop_tu_15_tin", co.index[co >= 15]), ("bo_shop_lon_nhat", co.index[co.index != T.dt.SHOP_LON])]:
        W = np.vstack([np.ones(len(ds)), np.random.default_rng(SEED).multinomial(len(ds), np.full(len(ds), 1 / len(ds)), SO_BOOT)]) / len(ds)
        for cs in ("mae_log10", "rmse_log10"):
            M = b.pivot_table(index="shop", columns=["ma", "k"], values=cs).loc[ds]      # trung bình qua các lần lặp
            for ma in MO_HINH:
                for k in K_CUNG_SHOP:
                    v, v0 = W @ M[ma, k].values, W @ M[ma, 0].values
                    o = W @ (M["OLS", k] - M["OLS", 0]).values
                    q = {"nhom_shop": nhom, "so_shop": len(ds), "chi_so": cs, "ma": ma, "mo_hinh": T.MO_HINH[ma][0], "k": k}
                    for ten, x in [("sai_so", v), ("doi_so_k0", v - v0), ("doi_pct", 100 * (v / v0 - 1)), ("doi_tru_doi_ols", v - v0 - o)]:
                        q[ten], q[ten + "_duoi"], q[ten + "_tren"] = ktc(x)
                    q["so_shop_giam"] = int((M[ma, k] < M[ma, 0]).sum())
                    dong.append(q)
    return pd.DataFrame(dong)


# ------------------------------------------------------------------ hình 7
CHU = {"vi": {"a": "(a) R² ngẫu nhiên trừ R² theo shop", "b": "(b) Sai số khi train có tin cùng shop", "du": "Đủ {} tin, {} shop", "bo": "Bỏ shop lớn nhất: {} tin, {} shop",
              "xa": "Khoảng chênh R² (KTC 95%)", "xb": "Số tin cùng shop trong train (k)", "yb": "Thay đổi MAE log10(giá) so với k = 0"},
       "en": {"a": "(a) Random minus seller-grouped R²", "b": "(b) Error when training includes the seller", "du": "All {} listings, {} sellers",
              "bo": "Largest seller removed: {} listings, {} sellers", "xa": "R² gap (95% CI)", "xb": "Same-seller listings in training (k)",
              "yb": "Change in MAE of log10(price) vs. k = 0"}}


def ve():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter, MultipleLocator
    from academic_style import DOUBLE_COL_WIDTH, OKABE_ITO as O, apply_academic_rcparams, save_academic_figure
    apply_academic_rcparams(9, font="Arial")
    c = pd.concat([pd.read_csv(BANG / f"bang_bo_sung_{t}.csv") for t in ("khoang_chenh", "bo_shop_lon_nhat")])
    b = pd.read_csv(BANG / "bang_bo_sung_co_che_k.csv")
    b = b[(b.nhom_shop == "chinh") & (b.chi_so == "mae_log10")]
    thu_tu = c[c.mau == "du"].sort_values("chenh").ma.tolist()
    kieu = {"OLS": ("blue", "o", "-"), "RF": ("bluish_green", "s", "--"), "ET": ("orange", "^", "-."), "GB": ("vermilion", "D", ":"), "XGB": ("reddish_purple", "v", (0, (5, 1, 1, 1, 1, 1)))}
    for nn, t in CHU.items():
        so = FuncFormatter(lambda v, _: f"{v + 0.0:.2f}".replace("-0.00", "0.00").replace("-", "−").replace(".", "," if nn == "vi" else "."))
        fig, (x, z) = plt.subplots(1, 2, figsize=(DOUBLE_COL_WIDTH, 3.6), width_ratios=[1, 1.05])
        for mau, lech, mk, m, fc in [("du", .15, "o", O["blue"], O["blue"]), ("bo", -.17, "s", O["vermilion"], "white")]:
            g = c[c.mau == mau].set_index("ma").loc[thu_tu]
            x.errorbar(g.chenh, np.arange(len(g)) + lech, xerr=[g.chenh - g.chenh_duoi, g.chenh_tren - g.chenh], fmt=mk, ms=5, capsize=2.5, lw=1.3, color=m,
                       mfc=fc, label=t[mau].format(g.so_tin.iloc[0], g.so_shop.iloc[0]))
        x.axvline(0, color="#222222", lw=.9)
        x.set_yticks(range(len(thu_tu)), [T.MO_HINH[m][0] for m in thu_tu])
        x.grid(axis="y", visible=False)
        x.set_xlabel(t["xa"])
        x.xaxis.set_major_formatter(so)
        for i, ma in enumerate(CHINH):
            g = b[b.ma == ma].sort_values("k")
            m, mk, ls = kieu[ma]
            y = g.doi_so_k0
            z.errorbar(np.arange(len(g)) + (i - 2) * .11, y, yerr=[y - g.doi_so_k0_duoi, g.doi_so_k0_tren - y], marker=mk, ms=4.2, ls=ls, lw=1.2, elinewidth=.9,
                       capsize=1.8, color=O[m], label=T.MO_HINH[ma][0])
        z.axhline(0, color="#222222", lw=.9)
        z.set_xticks(range(len(K_CUNG_SHOP)), K_CUNG_SHOP)
        z.set_xlabel(t["xb"])
        z.set_ylabel(t["yb"])
        z.yaxis.set_major_locator(MultipleLocator(.01))
        z.yaxis.set_major_formatter(so)
        x.legend(loc="upper center", bbox_to_anchor=(.35, -.17), frameon=False, fontsize=8)
        z.legend(loc="upper center", bbox_to_anchor=(.45, -.17), ncol=3, frameon=False, fontsize=8, columnspacing=1.2, handlelength=2.4)
        for ax, k in ((x, "a"), (z, "b")):
            ax.set_title(t[k], fontsize=9, loc="left")
        fig.tight_layout(w_pad=1.2)
        save_academic_figure(fig, HINH / f"fig_07_seller_leakage_gap_{nn}", tight=False)
        plt.close(fig)


# ------------------------------------------------------------------ chạy
def main():
    p = argparse.ArgumentParser()
    p.add_argument("--n-jobs", type=int, default=4)
    p.add_argument("--chi-ve", action="store_true")
    p.add_argument("--do-thu", action="store_true")
    a = p.parse_args()
    if a.chi_ve:
        return ve()
    ghi = lambda b, ten: b.to_csv(BANG / f"bang_bo_sung_{ten}.csv", index=False, encoding="utf-8-sig", float_format="%.6f")
    ts, bang_ts = tham_so_co_dinh()
    A, t0 = T.ABT, time.time()
    dem = A.seller_name.value_counts()
    ds = dem.index[dem >= N_TOI_THIEU]
    if a.do_thu:
        for ma in ts:
            t = time.time(); du_doan(A[:1200], A[1200:], {ma: ts[ma]}); print(ma, round(time.time() - t, 2), "giây/lượt học")
        print("số lượt học mỗi mô hình:", 100 + len(ds) * LAP_B * len(K_CUNG_SHOP))
        return
    ghi(bang_ts, "sieu_tham_so_co_dinh")
    song_song = joblib.Parallel(n_jobs=min(a.n_jobs, 4))

    P = chay_cv(A, ts, song_song)
    cu = pd.read_csv(BANG / "bang_so_sanh_mo_hinh_r2_bo_phi_ship.csv").set_index("ma").r2_gop_oof
    kA = tom_tat_cv(A, P, "du")
    assert abs(kA.set_index("ma").r2_shop["OLS"] - cu["OLS"]) < 1e-4, "OLS không khớp R² gộp của bảng chính"
    ghi(kA, "khoang_chenh")
    print(kA.round(3).T.to_string(), f"\nA xong {time.time() - t0:.0f} giây")

    A2 = A[A.seller_name != T.dt.SHOP_LON].reset_index(drop=True)
    assert len(A2) == 1220 and A2.seller_name.nunique() == 332
    kC = tom_tat_cv(A2, chay_cv(A2, ts, song_song), "bo")
    ghi(kC, "bo_shop_lon_nhat")
    print(kC.round(3).T.to_string(), f"\nC xong {time.time() - t0:.0f} giây")

    b = pd.DataFrame([d for v in song_song(joblib.delayed(viec_b)(s, r, ts) for s in ds for r in range(LAP_B)) for d in v])
    ma_shop = {s: f"S{i + 1:02d}" for i, s in enumerate(ds)}
    ghi(b.assign(shop=b.shop.map(ma_shop)), "co_che_k_tung_shop")      # ẩn tên shop
    kB = tom_tat_b(b)
    ghi(kB, "co_che_k")
    print(kB[(kB.chi_so == "mae_log10")].round(4).drop(columns=["chi_so", "mo_hinh"]).to_string(), f"\nB xong {time.time() - t0:.0f} giây; {len(ds)} shop")
    ve()


if __name__ == "__main__":
    main()
