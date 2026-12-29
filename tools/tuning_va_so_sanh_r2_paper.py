# -*- coding: utf-8 -*-
"""
tuning_va_so_sanh_r2_paper.py – Tinh chỉnh siêu tham số và so sánh các mô hình trên cùng một thang R².

Chạy lại toàn bộ (ở thư mục gốc repo):

    python -X utf8 tools/tuning_va_so_sanh_r2_paper.py --n-jobs 8
    python -X utf8 tools/ve_hinh_r2_paper.py

Tùy chọn:
    --mo-hinh RF GB      chỉ tính vài mô hình (kết quả vào cache; bảng CSV chỉ ghi khi đã đủ mọi mô hình)
    --cache THU_MUC      nơi lưu cache từng việc (mặc định: thư mục tạm của hệ thống). Xóa cache để tính lại từ đầu
    --chi-duong-cong     chỉ đọc bang_so_sanh_tung_fold.csv rồi ghi ba bảng tuning của 20 biến (siêu tham số, đường cong,
                         mức lợi so với mặc định); không cần cache, không chạy lại nested CV
    --do-thoi-gian       chỉ đo thời gian một fold ngoài của từng mô hình rồi dừng

Tên file: hậu tố _bo_phi_ship = 20 biến (bộ chính), không hậu tố = 21 biến (đối chiếu).

Giao thức:
    long_cv    CHÍNH. Nested CV theo shop trên đủ 1498 dòng: vòng ngoài GroupKFold 5 fold × 5 lần xáo trộn = 25 fold,
               vòng trong GroupKFold 5 fold chọn siêu tham số (R² trung bình các fold trong).
    tap        PHỤ. Học trên tap-train, chấm trên tap-test (chia ngẫu nhiên, shop có thể trùng).
    tap_shop   PHỤ. Học trên tap_shop-train, chấm trên tap_shop-test (shop không trùng).
    Độ nhạy    lặp lại long_cv, tap, tap_shop trên 20 biến (M2c bỏ phi_ship_chan, mọi mô hình) và trên đủ 28 biến ứng viên
               (OLS, Ridge, RF, GB, XGB), cùng fold ngoài.
    cv_ngau_nhien / cv_shop_tap   5 fold × 5 lần trên tap-train với siêu tham số đã chọn trên tap-train: cùng dữ liệu,
               cùng siêu tham số, chỉ khác cách chia, nên hiệu của hai cột là mức lạc quan khi không chia theo shop.

Mọi mô hình dùng cùng fold ngoài, cùng fold trong, cùng tiền xử lý (học trong từng fold), cùng 30 cấu hình thử.
Tất định: danh sách 30 cấu hình, cách chia fold và mô hình đều có random_state cố định.
"""
from __future__ import annotations

import os
for _b in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):   # song song ở mức fold, không lồng luồng
    os.environ[_b] = "1"

import argparse
import hashlib
import json
import sys
import tempfile
import time
import warnings
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import (ExtraTreesRegressor, GradientBoostingRegressor, HistGradientBoostingRegressor,
                              RandomForestRegressor)
from sklearn.linear_model import ElasticNet, Lasso, LinearRegression, Ridge
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.model_selection import GroupKFold, KFold, ParameterSampler, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor
from xgboost import XGBRegressor

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))
import dac_trung as dt  # noqa: E402

BANG = GOC / "paper" / "bang"
SEED = 42
SO_LAP, K_NGOAI, K_TRONG, SO_CAU_HINH = 5, 5, 5, 30
SO_CAY_KHI_DO = 100             # số cây của RF/ET ở vòng trong (bản cuối dùng 300)
NGUONG_THAY_OLS = 0.03          # quy tắc nhóm đặt trước (notebook 06, mục 5)
PHIEN_BAN_CACHE = "v2"

# ------------------------------------------------------------------ dữ liệu và biến
ABT = pd.read_csv(GOC / "data" / "data_model" / "lazada_tai_nghe_abt.csv")
_ds = json.load(open(GOC / "Model" / "ols_M2c_gon_chan_ship_v1.json", encoding="utf-8"))["cong_thuc"]["danh_sach_bien"]
BO_BIEN = {
    "M2c_21": ([b["ten"] for b in _ds if b["loai"] == "so" and b["xu_ly_thieu"] == "trung_vi"],
               [b["ten"] for b in _ds if b["loai"] == "so" and b["xu_ly_thieu"] != "trung_vi"],
               {b["ten"]: b["muc_tham_chieu"] for b in _ds if b["loai"] == "phan_loai"}),
    "day_du_28": (dt.COT_SO, dt.COT_CO, dt.COT_PHAN_LOAI),
    "brand_group": ([], [], {"brand_group": dt.COT_PHAN_LOAI["brand_group"]}),
}
# Độ nhạy: phí ship gần như tiết lộ mức giá ở shop lớn nhất (dt.SHOP_LON) nên tính lại khi bỏ phi_ship_chan
BO_BIEN["bo_ship_20"] = ([c for c in BO_BIEN["M2c_21"][0] if c != "phi_ship_chan"], *BO_BIEN["M2c_21"][1:])
assert sum(map(len, BO_BIEN["bo_ship_20"])) == 20
assert sum(map(len, BO_BIEN["M2c_21"])) == 21 and sum(map(len, BO_BIEN["day_du_28"])) == 28
assert ABT.seller_name.notna().all(), "seller_name có NaN: phải xử lý trước khi chia nhóm"


# ------------------------------------------------------------------ mô hình và không gian tìm
def _log(a, b):
    return stats.loguniform(a, b)


def _xgb(**k):
    return XGBRegressor(n_jobs=1, random_state=SEED, verbosity=0, **k)


# mã: (tên, hàm tạo, chuẩn hóa?, tham số cố định của bản tuned, không gian, mô tả {tham số: (khoảng, thang)})
MO_HINH = {
    "M0": ("M0: trung bình", None, True, {}, None, {}),
    "M1": ("M1: chỉ brand_group", LinearRegression, True, {}, None, {}),
    "OLS": ("OLS", LinearRegression, True, {}, None, {}),
    "Ridge": ("Ridge", Ridge, True, {}, {"alpha": np.logspace(-3, 4, SO_CAU_HINH)}, {"alpha": ("1e-3 – 1e4", "log, lưới đều")}),
    "Lasso": ("Lasso", lambda **k: Lasso(max_iter=20000, **k), True, {}, {"alpha": np.logspace(-5, 0, SO_CAU_HINH)},
              {"alpha": ("1e-5 – 1", "log, lưới đều")}),
    "EN": ("ElasticNet", lambda **k: ElasticNet(max_iter=20000, **k), True, {},
           {"alpha": _log(1e-5, 1), "l1_ratio": stats.uniform(0.05, 0.95)},
           {"alpha": ("1e-5 – 1", "log"), "l1_ratio": ("0,05 – 1", "tuyến tính")}),
    "SVR": ("SVR-RBF", SVR, True, {}, {"C": _log(1e-2, 1e2), "gamma": _log(1e-4, 1), "epsilon": _log(1e-2, 0.3)},
            {"C": ("1e-2 – 1e2", "log"), "gamma": ("1e-4 – 1", "log"), "epsilon": ("0,01 – 0,3", "log")}),
    "DT": ("Decision Tree", lambda **k: DecisionTreeRegressor(random_state=SEED, **k), False, {},
           {"max_depth": stats.randint(2, 16), "min_samples_leaf": stats.randint(1, 51), "ccp_alpha": _log(1e-5, 1e-2)},
           {"max_depth": ("2 – 15", "tuyến tính"), "min_samples_leaf": ("1 – 50", "tuyến tính"), "ccp_alpha": ("1e-5 – 1e-2", "log")}),
    "RF": ("Random Forest", lambda **k: RandomForestRegressor(random_state=SEED, n_jobs=1, **k), False, {"n_estimators": 300},
           {"max_depth": [None, 5, 8, 12, 20], "min_samples_leaf": stats.randint(1, 21), "max_features": stats.uniform(0.1, 0.9)},
           {"max_depth": ("không giới hạn, 5, 8, 12, 20", "rời rạc"), "min_samples_leaf": ("1 – 20", "tuyến tính"),
            "max_features": ("0,1 – 1", "tuyến tính")}),
    "ET": ("Extra Trees", lambda **k: ExtraTreesRegressor(random_state=SEED, n_jobs=1, **k), False, {"n_estimators": 300},
           {"max_depth": [None, 5, 8, 12, 20], "min_samples_leaf": stats.randint(1, 21), "max_features": stats.uniform(0.1, 0.9)},
           {"max_depth": ("không giới hạn, 5, 8, 12, 20", "rời rạc"), "min_samples_leaf": ("1 – 20", "tuyến tính"),
            "max_features": ("0,1 – 1", "tuyến tính")}),
    "GB": ("Gradient Boosting", lambda **k: GradientBoostingRegressor(random_state=SEED, **k), False, {},
           {"n_estimators": stats.randint(50, 601), "learning_rate": _log(0.01, 0.3), "max_depth": stats.randint(2, 7),
            "min_samples_leaf": stats.randint(1, 31), "subsample": stats.uniform(0.6, 0.4), "max_features": stats.uniform(0.2, 0.8)},
           {"n_estimators": ("50 – 600", "tuyến tính"), "learning_rate": ("0,01 – 0,3", "log"), "max_depth": ("2 – 6", "tuyến tính"),
            "min_samples_leaf": ("1 – 30", "tuyến tính"), "subsample": ("0,6 – 1", "tuyến tính"), "max_features": ("0,2 – 1", "tuyến tính")}),
    "HGB": ("HistGradientBoosting", lambda **k: HistGradientBoostingRegressor(random_state=SEED, **k), False, {},
            {"max_iter": stats.randint(50, 601), "learning_rate": _log(0.01, 0.3), "max_leaf_nodes": stats.randint(4, 64),
             "min_samples_leaf": stats.randint(5, 61), "l2_regularization": _log(1e-3, 10)},
            {"max_iter": ("50 – 600", "tuyến tính"), "learning_rate": ("0,01 – 0,3", "log"), "max_leaf_nodes": ("4 – 63", "tuyến tính"),
             "min_samples_leaf": ("5 – 60", "tuyến tính"), "l2_regularization": ("1e-3 – 10", "log")}),
    "XGB": ("XGBoost", _xgb, False, {},
            {"n_estimators": stats.randint(50, 601), "learning_rate": _log(0.01, 0.3), "max_depth": stats.randint(2, 9),
             "min_child_weight": stats.randint(1, 21), "subsample": stats.uniform(0.6, 0.4),
             "colsample_bytree": stats.uniform(0.4, 0.6), "reg_lambda": _log(0.1, 30)},
            {"n_estimators": ("50 – 600", "tuyến tính"), "learning_rate": ("0,01 – 0,3", "log"), "max_depth": ("2 – 8", "tuyến tính"),
             "min_child_weight": ("1 – 20", "tuyến tính"), "subsample": ("0,6 – 1", "tuyến tính"),
             "colsample_bytree": ("0,4 – 1", "tuyến tính"), "reg_lambda": ("0,1 – 30", "log")}),
}
MOC = ["M0", "M1"]
CO_TUNING = [m for m in MO_HINH if MO_HINH[m][4] is not None]
DO_NHAY = ["OLS", "Ridge", "RF", "GB", "XGB"]


def _py(v):
    return v.item() if isinstance(v, np.generic) else v


def ung_vien(ma: str) -> list[dict]:
    """30 cấu hình thử của một mô hình; cố định, dùng chung cho mọi fold."""
    kg = MO_HINH[ma][4]
    if ma in ("Ridge", "Lasso"):
        return [{"alpha": float(a)} for a in kg["alpha"]]
    return [{k: _py(v) for k, v in p.items()} for p in ParameterSampler(kg, SO_CAU_HINH, random_state=SEED)]


def tao(ma: str, tham_so: dict | None):
    """tham_so = None: bản mặc định của thư viện; dict: bản tuned (thêm tham số cố định)."""
    ham, co_dinh = MO_HINH[ma][1], MO_HINH[ma][3]
    return ham() if tham_so is None else ham(**{**co_dinh, **tham_so})


def bien_doi(tr, te, bo_bien, chuan_hoa):
    """Tiền xử lý học trên phần học rồi áp cho phần chấm (đúng bằng việc đặt nó trong Pipeline)."""
    so, co, pl = BO_BIEN[bo_bien]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")          # nhóm chỉ có ở phần chấm → mọi cột one-hot = 0
        bo = dt.tao_bo_tien_xu_ly(so, co, pl, chuan_hoa=chuan_hoa).fit(tr[so + co + list(pl)])
        return bo.transform(tr[so + co + list(pl)]), bo.transform(te[so + co + list(pl)])


def khong_trung_shop(a, b):
    assert not (set(a.seller_name) & set(b.seller_name)), "RÒ RỈ: một shop nằm ở cả hai phía"


def chon_tham_so(ma, tr, bo_bien, hat_giong):
    """Vòng trong: GroupKFold 5 fold trên tr. Trả về (cấu hình tốt nhất, chỉ số, điểm của 30 cấu hình)."""
    uv = ung_vien(ma)
    diem = np.zeros((K_TRONG, len(uv)))
    it_cay = {"n_estimators": SO_CAY_KHI_DO} if ma in ("RF", "ET") else {}   # dò bằng ít cây, học lại bằng 300 cây
    for f, (i, j) in enumerate(GroupKFold(K_TRONG, shuffle=True, random_state=hat_giong).split(tr, groups=tr.seller_name)):
        a, b = tr.iloc[i], tr.iloc[j]
        khong_trung_shop(a, b)
        Xa, Xb = bien_doi(a, b, bo_bien, MO_HINH[ma][2])
        for c, p in enumerate(uv):
            diem[f, c] = r2_score(b.log_price, tao(ma, {**p, **it_cay}).fit(Xa, a.log_price).predict(Xb))
    tb = diem.mean(0)
    return uv[int(tb.argmax())], int(tb.argmax()), tb


def chi_so(y, p, truoc=""):
    e = np.abs(np.asarray(y) - p)
    return {truoc + "r2": r2_score(y, p), truoc + "rmse_log10": root_mean_squared_error(y, p),
            truoc + "mae_log10": mean_absolute_error(y, p), truoc + "sai_so_trung_vi_pct": 100 * np.median(10 ** e - 1),
            truoc + "r2_vnd": r2_score(10 ** np.asarray(y), 10 ** p)}


def hoc_va_cham(ma, tham_so, tr, te, bo_bien):
    if ma == "M0":
        pa, pb = np.full(len(tr), tr.log_price.mean()), np.full(len(te), tr.log_price.mean())
    else:
        Xa, Xb = bien_doi(tr, te, "brand_group" if ma == "M1" else bo_bien, MO_HINH[ma][2])
        m = tao(ma, tham_so).fit(Xa, tr.log_price)
        pa, pb = m.predict(Xa), m.predict(Xb)
    return {**chi_so(te.log_price, pb), "r2_train": r2_score(tr.log_price, pa)}, pb


# ------------------------------------------------------------------ các việc (mỗi việc một file cache)
def fold_ngoai():
    """25 fold ngoài dùng chung cho mọi mô hình: danh sách (lần lặp, fold, chỉ số học, chỉ số chấm)."""
    return [(r, f, i, j) for r in range(SO_LAP)
            for f, (i, j) in enumerate(GroupKFold(K_NGOAI, shuffle=True, random_state=r).split(ABT, groups=ABT.seller_name))]


def lam_viec(ma, giao_thuc, bo_bien, lap, fold, cache):
    """Một mô hình trên một cách chia: chọn tham số, học bản mặc định và bản tuned, chấm điểm."""
    khoa = f"{PHIEN_BAN_CACHE}|{ma}|{giao_thuc}|{bo_bien}|{lap}|{fold}"
    # chữ ký gồm danh sách cấu hình: đổi không gian tìm thì cache cũ tự hết hiệu lực
    ky = hashlib.md5((khoa + (json.dumps([MO_HINH[ma][3], ung_vien(ma)]) if ma in CO_TUNING else "")).encode()).hexdigest()[:12]
    p = Path(cache) / f"{ma}_{giao_thuc}_{bo_bien}_{lap}_{fold}_{ky}.joblib"
    if p.exists():
        return joblib.load(p)
    t0 = time.time()
    if giao_thuc == "long_cv":
        _, _, i, j = fold_ngoai()[lap * K_NGOAI + fold]
        tr, te = ABT.iloc[i], ABT.iloc[j]
    else:
        tr, te = ABT[ABT[giao_thuc] == "train"], ABT[ABT[giao_thuc] == "test"]
    if giao_thuc != "tap":
        khong_trung_shop(tr, te)
    tham_so, vi_tri, diem = chon_tham_so(ma, tr, bo_bien, 1000 + 10 * lap + fold) if ma in CO_TUNING else (None, None, None)
    dong, du_doan = [], {}
    for cau_hinh, ts in [("mac_dinh", None)] + ([("tuned", tham_so)] if ma in CO_TUNING else []):
        d, pb = hoc_va_cham(ma, ts, tr, te, bo_bien)
        dong.append({"giao_thuc": giao_thuc, "bo_bien": bo_bien, "ma": ma, "mo_hinh": MO_HINH[ma][0], "cau_hinh": cau_hinh,
                     "lap": lap, "fold": fold, "n_train": len(tr), "n_test": len(te), "shop_test": te.seller_name.nunique(), **d,
                     "tham_so": json.dumps(ts) if ts else ""})
        du_doan[cau_hinh] = pb
    if ma not in CO_TUNING:                         # mô hình không có siêu tham số: tuned = mặc định
        dong.append({**dong[0], "cau_hinh": "tuned"})
        du_doan["tuned"] = du_doan["mac_dinh"]
    if giao_thuc == "tap":                          # cùng tham số, hai cách chia: đo mức lạc quan
        for lap2 in range(SO_LAP):
            for ten, bo_chia in [("cv_ngau_nhien", KFold(5, shuffle=True, random_state=lap2)),
                                 ("cv_shop_tap", GroupKFold(5, shuffle=True, random_state=lap2))]:
                for f2, (i, j) in enumerate(bo_chia.split(tr, groups=tr.seller_name if ten == "cv_shop_tap" else None)):
                    a, b = tr.iloc[i], tr.iloc[j]
                    if ten == "cv_shop_tap":
                        khong_trung_shop(a, b)
                    for ch, ts in [("mac_dinh", None), ("tuned", tham_so)]:
                        d, _ = hoc_va_cham(ma, ts, a, b, bo_bien)
                        dong.append({**dong[0], "giao_thuc": ten, "cau_hinh": ch, "lap": lap2, "fold": f2, "n_train": len(a),
                                     "n_test": len(b), "shop_test": b.seller_name.nunique(), **d,
                                     "tham_so": json.dumps(ts) if ts else ""})
    kq = {"dong": dong, "du_doan": du_doan, "chi_so_test": te.index.values, "tham_so": tham_so, "vi_tri": vi_tri,
          "diem_trong": diem, "khoa": (ma, giao_thuc, bo_bien, lap, fold), "giay": time.time() - t0}
    tam = p.with_suffix(f".{os.getpid()}.tam")
    joblib.dump(kq, tam)
    os.replace(tam, p)
    return kq


# ------------------------------------------------------------------ tái lập số đã công bố
def tai_lap():
    """Tính lại bằng Pipeline các số trong Model/so_sanh_3_mo_hinh.csv (tham số của notebook 06)."""
    so, co, pl = BO_BIEN["M2c_21"]
    X = so + co + list(pl)
    cu = pd.read_csv(GOC / "Model" / "so_sanh_3_mo_hinh.csv", index_col=0)
    mh = [("1. Hồi quy tuyến tính", LinearRegression(), True),
          ("2. Cây quyết định", DecisionTreeRegressor(max_depth=7, min_samples_leaf=10, random_state=42), False),
          ("3. Gradient Boosting", GradientBoostingRegressor(n_estimators=300, learning_rate=0.05, max_depth=3, subsample=0.8, random_state=42), False)]
    tr = ABT[ABT.tap == "train"].reset_index(drop=True)
    dong = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for ten, m, ch in mh:
            ong = Pipeline([("tien_xu_ly", dt.tao_bo_tien_xu_ly(so, co, pl, chuan_hoa=ch)), ("mo_hinh", m)])
            moi = {"CV ngẫu nhiên": cross_val_score(ong, tr[X], tr.log_price, cv=KFold(5, shuffle=True, random_state=42), scoring="r2").mean(),
                   "CV theo shop": dt.cv_theo_shop(ong, tr[X], tr.log_price, tr.seller_name).mean()}
            for t in ["tap", "tap_shop"]:
                a, b = ABT[ABT[t] == "train"], ABT[ABT[t] == "test"]
                moi[f"('R²', '{t}')"] = r2_score(b.log_price, ong.fit(a[X], a.log_price).predict(b[X]))
                Xa, Xb = bien_doi(a, b, "M2c_21", ch)          # đường tính nhanh phải trùng Pipeline
                assert np.allclose(m.fit(Xa, a.log_price).predict(Xb), ong.predict(b[X]))
            dong += [{"mo_hinh": ten, "chi_so": k, "da_cong_bo": cu.loc[ten, k], "tinh_lai": v, "lech": v - cu.loc[ten, k]} for k, v in moi.items()]
    b = pd.DataFrame(dong)
    b.to_csv(BANG / "bang_so_sanh_tai_lap_so_cu.csv", index=False, encoding="utf-8-sig", float_format="%.4f")
    print(b.round(4).to_string(index=False))
    assert b.lech.abs().max() < 0.002, "Không tái lập được số đã công bố"


# ------------------------------------------------------------------ kiểm định và tổng hợp
def nadeau_bengio(d, ty_le):
    """Corrected resampled t-test: phương sai nhân (1/J + n_test/n_train) thay cho 1/J. Trả về hiệu, KTC 95%, t, p."""
    J, tb = len(d), d.mean()
    se = np.sqrt((1 / J + ty_le) * d.var(ddof=1))
    if se == 0:
        return tb, tb, tb, np.nan, np.nan
    q = stats.t.ppf(0.975, J - 1)
    return tb, tb - q * se, tb + q * se, tb / se, 2 * stats.t.sf(abs(tb / se), J - 1)


def holm(p):
    p = np.asarray(p, float)
    tt = np.argsort(p)
    ra = np.empty(len(p))
    ra[tt] = np.minimum(1, np.maximum.accumulate(p[tt] * (len(p) - np.arange(len(p)))))
    return ra


def so_cap(A, B):
    """A, B: bảng từng fold của hai cấu hình, ghép theo (lap, fold)."""
    m = A.merge(B, on=["lap", "fold"], suffixes=("_a", "_b"), validate="one_to_one")
    d = (m.r2_a - m.r2_b).values
    tb, lo, hi, t, p = nadeau_bengio(d, (m.n_test_a / m.n_train_a).mean())
    return {"hieu_r2": tb, "ktc95_duoi": lo, "ktc95_tren": hi, "t": t, "p": p, "so_fold_hon": int((d > 0).sum()), "so_fold": len(d)}


def bang_chinh(kq, f, bo_bien, duoi):
    """Bảng một dòng một mô hình cho một bộ biến; ghi kèm dự đoán ngoài mẫu."""
    lay = lambda gt, bo, ma, ch: f[(f.giao_thuc == gt) & (f.bo_bien == bo) & (f.ma == ma) & (f.cau_hinh == ch)]

    # dự đoán ngoài mẫu của giao thức chính: mỗi dòng dữ liệu × lần lặp một hàng
    khung = []
    for r in range(SO_LAP):
        b = ABT[["item_id", "log_price"]].assign(lap=r)
        for k in kq:
            ma, gt, bo, lap, fo = k["khoa"]
            if gt == "long_cv" and bo == bo_bien and lap == r:
                b.loc[k["chi_so_test"], "fold"] = fo
                for ch, v in k["du_doan"].items():
                    b.loc[k["chi_so_test"], f"{ma}_{ch}"] = v
        assert b.notna().all().all(), "thiếu dự đoán ngoài mẫu"
        khung.append(b)
    dd = pd.concat(khung)
    dd.to_csv(BANG / f"bang_so_sanh_du_doan_ngoai_mau{duoi}.csv", index=False, encoding="utf-8-sig", float_format="%.5f")

    # bảng chính
    dong = []
    for ma in MO_HINH:
        c, m = lay("long_cv", bo_bien, ma, "tuned"), lay("long_cv", bo_bien, ma, "mac_dinh")
        _, lo, hi, _, _ = nadeau_bengio(c.r2.values, (c.n_test / c.n_train).mean())
        gop = [r2_score(g.log_price, g[f"{ma}_tuned"]) for _, g in dd.groupby("lap")]
        dong.append({"ma": ma, "mo_hinh": MO_HINH[ma][0], "so_cau_hinh_thu": SO_CAU_HINH if ma in CO_TUNING else 0,
                     "r2_long_cv": c.r2.mean(), "sd_25_fold": c.r2.std(), "ktc95_duoi": lo, "ktc95_tren": hi,
                     "r2_thap_nhat": c.r2.min(), "r2_cao_nhat": c.r2.max(), "r2_gop_oof": np.mean(gop),
                     "r2_mac_dinh": m.r2.mean(), "loi_ich_tuning": c.r2.mean() - m.r2.mean(),
                     "r2_train": c.r2_train.mean(), "do_lech_train_cv": c.r2_train.mean() - c.r2.mean(),
                     "rmse_log10": c.rmse_log10.mean(), "mae_log10": c.mae_log10.mean(),
                     "sai_so_trung_vi_pct": c.sai_so_trung_vi_pct.mean(), "r2_vnd": c.r2_vnd.mean(),
                     **{f"r2_{t}": lay(t, bo_bien, ma, "tuned").r2.mean() for t in ["tap", "tap_shop", "cv_ngau_nhien", "cv_shop_tap"]},
                     **{f"r2_{t}_mac_dinh": lay(t, bo_bien, ma, "mac_dinh").r2.mean() for t in ["tap", "tap_shop"]}})
    chinh = pd.DataFrame(dong)
    chinh["lac_quan_khi_chia_ngau_nhien"] = chinh.r2_cv_ngau_nhien - chinh.r2_cv_shop_tap
    return chinh


def da_chon(f, ma, giao_thuc, bo_bien):
    """Các cấu hình được chọn (theo thứ tự fold), đọc từ cột tham_so của bảng từng fold."""
    c = f[(f.giao_thuc == giao_thuc) & (f.bo_bien == bo_bien) & (f.ma == ma) & (f.cau_hinh == "tuned")]
    return [json.loads(v) for v in c.tham_so]


def pho_bien_tu_fold(f, ma, bo_bien):
    """Cấu hình được chọn nhiều nhất qua 25 fold. Nếu hòa: lấy cấu hình có R² vòng trong trung bình cao nhất, như bảng 21 biến
    (tính lại vòng trong của riêng mô hình bị hòa)."""
    ds, uv = da_chon(f, ma, "long_cv", bo_bien), ung_vien(ma)
    dem = pd.Series([uv.index(p) for p in ds]).value_counts()
    hoa = dem.index[dem == dem.max()].tolist()
    if len(hoa) > 1:
        tb = []
        for (r, fo, i, _), p in zip(fold_ngoai(), ds):
            chon, _, diem = chon_tham_so(ma, ABT.iloc[i], bo_bien, 1000 + 10 * r + fo)
            assert chon == p, f"{ma}: tính lại vòng trong không khớp bảng từng fold"
            tb.append(diem)
        tb = np.mean(tb, axis=0)
        hoa.sort(key=lambda c: -tb[c])
        print(f"{ma}: hòa {dem.max()}/25 giữa " + ", ".join(f"{uv[c]} (R² vòng trong {tb[c]:.4f})" for c in hoa))
    return uv[hoa[0]]


def sat_bien(ma, tham, gia_tri):
    """Số giá trị nằm trong 10% đầu và 10% cuối của khoảng tìm (tính theo đúng thang tìm)."""
    kg = MO_HINH[ma][4][tham]
    if isinstance(kg, list):                                # max_depth rời rạc của RF, ET: None là đầu trên
        return sum(v == 5 for v in gia_tri), sum(v is None for v in gia_tri)
    lo, hi = (kg.min(), kg.max()) if isinstance(kg, np.ndarray) else kg.support()
    x = np.array(gia_tri, float)
    if MO_HINH[ma][5][tham][1].startswith("log"):
        lo, hi, x = np.log(lo), np.log(hi), np.log(x)
    v = (x - lo) / (hi - lo)
    return int((v <= .1 + 1e-9).sum()), int((v >= .9 - 1e-9).sum())


def bang_sieu_tham_so(f, bo_bien, pho_bien=None):
    """Không gian tìm và giá trị được chọn. pho_bien = {mã: cấu hình}: dùng cấu hình này làm cấu hình phổ biến nhất và thêm cột sát biên."""
    ts = []
    for ma in CO_TUNING:
        ngoai, uv = da_chon(f, ma, "long_cv", bo_bien), ung_vien(ma)
        [tap], [tap_shop] = da_chon(f, ma, "tap", bo_bien), da_chon(f, ma, "tap_shop", bo_bien)
        dem = pd.Series([uv.index(p) for p in ngoai]).value_counts()
        pho = pho_bien[ma] if pho_bien else uv[dem.index[0]]
        for tham, (khoang, thang) in MO_HINH[ma][5].items():
            gt = [p[tham] for p in ngoai]
            if tham == "max_depth" and any(g is None for g in gt) or ma in ("RF", "ET") and tham == "max_depth":
                pb = "; ".join(f"{'không giới hạn' if a == 'None' else a}: {n}/25" for a, n in pd.Series(map(str, gt)).value_counts().items())
            else:
                q = np.quantile(gt, [0, .25, .5, .75, 1])
                pb = f"trung vị {q[2]:.4g}; IQR {q[1]:.4g} – {q[3]:.4g}; min {q[0]:.4g}, max {q[4]:.4g}"
            d = {"mo_hinh": MO_HINH[ma][0], "tham_so": tham, "khoang_tim": khoang, "thang": thang, "so_cau_hinh": SO_CAU_HINH,
                 "mac_dinh": tao(ma, None).get_params()[tham], "chon_tren_tap_train": tap[tham], "chon_tren_tap_shop_train": tap_shop[tham],
                 "pho_bien_nhat_long_cv": pho[tham], "phan_bo_25_fold": pb,
                 "so_cau_hinh_khac_nhau_duoc_chon": len(dem), "cau_hinh_pho_bien_nhat_so_fold": f"{dem.iloc[0]}/25",
                 "tham_so_co_dinh": json.dumps(MO_HINH[ma][3]) if MO_HINH[ma][3] else ""}
            if pho_bien:
                (d["so_fold_sat_bien_duoi"], d["so_fold_sat_bien_tren"]) = sat_bien(ma, tham, gt)
                (d["so_cau_hinh_thu_sat_bien_duoi"], d["so_cau_hinh_thu_sat_bien_tren"]) = sat_bien(ma, tham, [p[tham] for p in uv])
            ts.append(d)
    ts = pd.DataFrame(ts)
    ts["mac_dinh"] = ts.mac_dinh.map(lambda v: "không giới hạn / theo thư viện" if v is None else v)
    for c in ["chon_tren_tap_train", "chon_tren_tap_shop_train", "pho_bien_nhat_long_cv"]:
        ts[c] = ts[c].map(lambda v: "không giới hạn" if v is None else v)
    return ts


def bang_loi_ich(f, bo_bien):
    """Tuned so với mặc định trên 25 fold ngoài: corrected resampled t-test, Holm cho 10 so sánh."""
    lay = lambda ma, ch: f[(f.giao_thuc == "long_cv") & (f.bo_bien == bo_bien) & (f.ma == ma) & (f.cau_hinh == ch)]
    b = pd.DataFrame([{"ho_so_sanh": "tuned so với mặc định", "bo_bien": bo_bien, "A": f"{ma} tuned", "B": f"{ma} mặc định",
                       "r2_tuned": lay(ma, "tuned").r2.mean(), "r2_mac_dinh": lay(ma, "mac_dinh").r2.mean(),
                       **so_cap(lay(ma, "tuned"), lay(ma, "mac_dinh"))} for ma in CO_TUNING])
    b["p_holm"] = holm(b.p)
    return b


def bang_tuning_bo_phi_ship(n_jobs):
    """Ba bảng tuning của 20 biến, tính từ bang_so_sanh_tung_fold.csv (không cần cache)."""
    f = pd.read_csv(BANG / "bang_so_sanh_tung_fold.csv")
    pho = {ma: pho_bien_tu_fold(f, ma, "bo_ship_20") for ma in CO_TUNING}
    bang_sieu_tham_so(f, "bo_ship_20", pho).to_csv(BANG / "bang_tuning_sieu_tham_so_bo_phi_ship.csv", index=False, encoding="utf-8-sig")
    loi = bang_loi_ich(f, "bo_ship_20")
    loi.to_csv(BANG / "bang_tuning_loi_ich_bo_phi_ship.csv", index=False, encoding="utf-8-sig", float_format="%.6f")
    print(loi.round(4).to_string(index=False))
    ghi_duong_cong(duong_cong(n_jobs, "bo_ship_20", pho), "_bo_phi_ship")


def tong_hop(kq):
    f = pd.DataFrame([d for k in kq for d in k["dong"]])
    f.to_csv(BANG / "bang_so_sanh_tung_fold.csv", index=False, encoding="utf-8-sig", float_format="%.6f")
    lay = lambda gt, bo, ma, ch: f[(f.giao_thuc == gt) & (f.bo_bien == bo) & (f.ma == ma) & (f.cau_hinh == ch)]

    chinh, chinh20 = bang_chinh(kq, f, "M2c_21", ""), bang_chinh(kq, f, "bo_ship_20", "_bo_phi_ship")

    # kiểm định cặp
    kd = []
    ols = lay("long_cv", "M2c_21", "OLS", "tuned")
    for ma in MOC + CO_TUNING:
        kd.append({"ho_so_sanh": "mốc tham chiếu so với OLS" if ma in MOC else "tuned so với OLS", "bo_bien": "M2c_21", "A": ma, "B": "OLS",
                   **so_cap(lay("long_cv", "M2c_21", ma, "tuned"), ols)})
    for ma in CO_TUNING:
        kd.append({"ho_so_sanh": "tuned so với mặc định", "bo_bien": "M2c_21", "A": f"{ma} tuned", "B": f"{ma} mặc định",
                   **so_cap(lay("long_cv", "M2c_21", ma, "tuned"), lay("long_cv", "M2c_21", ma, "mac_dinh"))})
    ols28 = lay("long_cv", "day_du_28", "OLS", "tuned")
    for ma in DO_NHAY[1:]:
        kd.append({"ho_so_sanh": "tuned so với OLS (28 biến)", "bo_bien": "day_du_28", "A": ma, "B": "OLS",
                   **so_cap(lay("long_cv", "day_du_28", ma, "tuned"), ols28)})
    for ma in DO_NHAY:
        kd.append({"ho_so_sanh": "21 biến so với 28 biến", "bo_bien": "cả hai", "A": f"{ma} 21 biến", "B": f"{ma} 28 biến",
                   **so_cap(lay("long_cv", "M2c_21", ma, "tuned"), lay("long_cv", "day_du_28", ma, "tuned"))})
    ols20 = lay("long_cv", "bo_ship_20", "OLS", "tuned")
    for ma in MOC + CO_TUNING:
        kd.append({"ho_so_sanh": ("mốc tham chiếu" if ma in MOC else "tuned") + " so với OLS (20 biến)", "bo_bien": "bo_ship_20", "A": ma,
                   "B": "OLS", **so_cap(lay("long_cv", "bo_ship_20", ma, "tuned"), ols20)})
    for ma in ["OLS"] + CO_TUNING:
        kd.append({"ho_so_sanh": "21 biến so với 20 biến (bỏ phi_ship_chan)", "bo_bien": "cả hai", "A": f"{ma} 21 biến", "B": f"{ma} 20 biến",
                   **so_cap(lay("long_cv", "M2c_21", ma, "tuned"), lay("long_cv", "bo_ship_20", ma, "tuned"))})
    kd = pd.DataFrame(kd)
    kd["p_holm"] = kd.groupby("ho_so_sanh").p.transform(lambda s: holm(s))
    co = kd.ho_so_sanh.str.startswith("tuned so với OLS")
    kd.loc[co, "dat_nguong_0_03"] = kd.hieu_r2[co] >= NGUONG_THAY_OLS
    kd.to_csv(BANG / "bang_so_sanh_kiem_dinh_cap.csv", index=False, encoding="utf-8-sig", float_format="%.6f")
    chinh.sort_values("r2_long_cv", ascending=False).to_csv(BANG / "bang_so_sanh_mo_hinh_r2.csv", index=False, encoding="utf-8-sig", float_format="%.6f")

    # 20 biến: bảng như bảng chính, thêm kiểm định cặp so với OLS 20 biến và thứ hạng ở hai bộ biến
    k20 = kd[kd.ho_so_sanh.str.endswith("so với OLS (20 biến)")][["A", "hieu_r2", "ktc95_duoi", "ktc95_tren", "p", "p_holm", "so_fold_hon", "dat_nguong_0_03"]]
    k20.columns = ["ma", "hon_OLS_20_bien", "hon_OLS_ktc95_duoi", "hon_OLS_ktc95_tren", "p", "p_holm", "so_fold_hon_OLS", "dat_nguong_0_03"]
    c21 = chinh.set_index("ma").r2_long_cv
    chinh20["r2_long_cv_21_bien"] = chinh20.ma.map(c21)
    chinh20["giam_khi_bo_phi_ship"] = chinh20.r2_long_cv_21_bien - chinh20.r2_long_cv
    chinh20["hang_20_bien"] = chinh20.r2_long_cv.rank(ascending=False).astype(int)
    chinh20["hang_21_bien"] = chinh20.ma.map(c21.rank(ascending=False)).astype(int)
    chinh20 = chinh20.merge(k20, on="ma", how="left").sort_values("r2_long_cv", ascending=False)
    chinh20.to_csv(BANG / "bang_so_sanh_mo_hinh_r2_bo_phi_ship.csv", index=False, encoding="utf-8-sig", float_format="%.6f")

    # độ nhạy 28 biến
    nhay = []
    for ma in DO_NHAY:
        a, b = (lay("long_cv", bo, ma, "tuned") for bo in ["M2c_21", "day_du_28"])
        k = kd[(kd.ho_so_sanh == "21 biến so với 28 biến") & (kd.A == f"{ma} 21 biến")].iloc[0]
        nhay.append({"ma": ma, "mo_hinh": MO_HINH[ma][0], "r2_21_bien": a.r2.mean(), "sd_21_bien": a.r2.std(), "r2_28_bien": b.r2.mean(),
                     "sd_28_bien": b.r2.std(), "hieu_21_tru_28": k.hieu_r2, "ktc95_duoi": k.ktc95_duoi, "ktc95_tren": k.ktc95_tren,
                     "p_holm": k.p_holm, "hon_OLS_21_bien": a.r2.mean() - ols.r2.mean(), "hon_OLS_28_bien": b.r2.mean() - ols28.r2.mean(),
                     **{f"r2_{t}_28_bien": lay(t, "day_du_28", ma, "tuned").r2.mean() for t in ["tap", "tap_shop"]}})
    pd.DataFrame(nhay).to_csv(BANG / "bang_so_sanh_do_nhay_28_bien.csv", index=False, encoding="utf-8-sig", float_format="%.6f")

    # siêu tham số (21 biến; bảng 20 biến do bang_tuning_bo_phi_ship ghi)
    bang_sieu_tham_so(f, "M2c_21").to_csv(BANG / "bang_tuning_sieu_tham_so.csv", index=False, encoding="utf-8-sig")
    uv, tk = [], {(k["khoa"]): k for k in kq}
    for ma in CO_TUNING:
        ngoai = [k for k in kq if k["khoa"][:3] == (ma, "long_cv", "M2c_21")]
        dem = pd.Series([k["vi_tri"] for k in ngoai]).value_counts()
        tb = np.mean([k["diem_trong"] for k in ngoai], axis=0)
        for c, p in enumerate(ung_vien(ma)):
            uv.append({"mo_hinh": MO_HINH[ma][0], "cau_hinh_so": c, "tham_so": json.dumps(p), "r2_cv_trong_tb_25_fold": tb[c],
                       "so_fold_ngoai_chon": int(dem.get(c, 0)), "r2_cv_trong_tap_train": tk[ma, "tap", "M2c_21", 0, 0]["diem_trong"][c],
                       "r2_cv_trong_tap_shop_train": tk[ma, "tap_shop", "M2c_21", 0, 0]["diem_trong"][c]})
    pd.DataFrame(uv).to_csv(BANG / "bang_tuning_30_cau_hinh.csv", index=False, encoding="utf-8-sig", float_format="%.6f")

    pd.set_option("display.width", 250, "display.max_columns", 40)
    print(chinh.sort_values("r2_long_cv", ascending=False).round(3).to_string(index=False))
    print(chinh20.round(3).to_string(index=False))
    print(kd.round(4).to_string(index=False))
    print(pd.DataFrame(nhay).round(3).to_string(index=False))


# ------------------------------------------------------------------ đường cong nhạy (hình 4)
SO_CAY = [10, 25, 50, 75, 100, 150, 200, 300, 400, 500, 600]
TOC_DO = [0.02, 0.05, 0.2]


def _pho_bien(ma):
    """Cấu hình phổ biến nhất của 21 biến (20 biến: pho_bien_tu_fold)."""
    b = pd.read_csv(BANG / "bang_tuning_30_cau_hinh.csv")
    b = b[b.mo_hinh == MO_HINH[ma][0]].sort_values(["so_fold_ngoai_chon", "r2_cv_trong_tb_25_fold"], ascending=False)
    return json.loads(b.tham_so.iloc[0])


def diem_duong_cong(ma, tham, gia_tri, nen, k, bo_bien="M2c_21"):
    _, _, i, j = fold_ngoai()[k]
    a, b = ABT.iloc[i], ABT.iloc[j]
    khong_trung_shop(a, b)
    Xa, Xb = bien_doi(a, b, bo_bien, MO_HINH[ma][2])
    ra = []
    if tham == "n_estimators":
        for lr in TOC_DO:
            m = tao(ma, {**nen, "learning_rate": lr, "n_estimators": max(SO_CAY)}).fit(Xa, a.log_price)
            for n, (pa, pb) in enumerate(zip(m.staged_predict(Xa), m.staged_predict(Xb)), 1):
                if n in SO_CAY:
                    ra.append({"ma": ma, "tham_so": tham, "nhom": f"learning_rate = {lr}", "gia_tri": n, "fold_ngoai": k,
                               "r2_train": r2_score(a.log_price, pa), "r2_cv": r2_score(b.log_price, pb)})
        return ra
    for v in gia_tri:
        m = tao(ma, {**nen, tham: v}).fit(Xa, a.log_price)
        ra.append({"ma": ma, "tham_so": tham, "nhom": "", "gia_tri": v, "fold_ngoai": k,
                   "r2_train": r2_score(a.log_price, m.predict(Xa)), "r2_cv": r2_score(b.log_price, m.predict(Xb))})
    return ra


def duong_cong(n_jobs, bo_bien="M2c_21", pho_bien=None):
    """Đổi một tham số, giữ các tham số còn lại ở cấu hình được chọn nhiều nhất trong nested CV. Chỉ để mô tả."""
    ds = [("Ridge", "alpha", np.logspace(-3, 4, 15).tolist()), ("SVR", "C", np.logspace(-2, 2, 13).tolist()),
          ("SVR", "gamma", np.logspace(-4, 0, 13).tolist()), ("DT", "max_depth", list(range(1, 16))),
          ("RF", "min_samples_leaf", [1, 2, 3, 5, 7, 10, 15, 20, 30, 50]), ("GB", "n_estimators", None)]
    pho = pho_bien or {ma: _pho_bien(ma) for ma, _, _ in ds}
    kq = joblib.Parallel(n_jobs)(joblib.delayed(diem_duong_cong)(ma, t, g, pho[ma], k, bo_bien)
                                 for ma, t, g in ds for k in range(SO_LAP * K_NGOAI))
    d = pd.DataFrame([x for y in kq for x in y])
    b = d.groupby(["ma", "tham_so", "nhom", "gia_tri"], as_index=False).agg(
        r2_train=("r2_train", "mean"), sd_train=("r2_train", "std"), r2_cv=("r2_cv", "mean"), sd_cv=("r2_cv", "std"), so_fold=("r2_cv", "size"))
    b["gia_tri_chon"] = [pho[m][t] for m, t in zip(b.ma, b.tham_so)]
    b["cac_tham_so_giu_nguyen"] = [json.dumps({k: v for k, v in pho[m].items() if k != t and not (t == "n_estimators" and k == "learning_rate")})
                                   for m, t in zip(b.ma, b.tham_so)]
    return b


def ghi_duong_cong(b, duoi):
    b.to_csv(BANG / f"bang_tuning_duong_cong{duoi}.csv", index=False, encoding="utf-8-sig", float_format="%.6g")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mo-hinh", nargs="+", choices=list(MO_HINH), default=list(MO_HINH))
    ap.add_argument("--n-jobs", type=int, default=8)
    ap.add_argument("--cache", default=os.path.join(tempfile.gettempdir(), "ds111_cache_r2"))
    ap.add_argument("--do-thoi-gian", action="store_true")
    ap.add_argument("--chi-duong-cong", action="store_true")
    a = ap.parse_args()
    if a.chi_duong_cong:
        bang_tuning_bo_phi_ship(a.n_jobs)
        return
    Path(a.cache).mkdir(parents=True, exist_ok=True)
    BANG.mkdir(parents=True, exist_ok=True)
    if a.do_thoi_gian:
        for k in joblib.Parallel(a.n_jobs)(joblib.delayed(lam_viec)(m, "long_cv", "M2c_21", 0, 0, a.cache) for m in a.mo_hinh):
            print(f"{k['khoa'][0]:6s} {k['giay']:7.1f} giây / fold ngoài | R² tuned {k['dong'][-1]['r2']:.3f}")
        return
    viec = [(m, "long_cv", "M2c_21", r, f) for m in a.mo_hinh for r in range(SO_LAP) for f in range(K_NGOAI)]
    viec += [(m, "long_cv", "day_du_28", r, f) for m in a.mo_hinh if m in DO_NHAY for r in range(SO_LAP) for f in range(K_NGOAI)]
    viec += [(m, "long_cv", "bo_ship_20", r, f) for m in a.mo_hinh for r in range(SO_LAP) for f in range(K_NGOAI)]
    viec += [(m, t, bo, 0, 0) for m in a.mo_hinh for bo in ["M2c_21", "bo_ship_20"] for t in ["tap", "tap_shop"]]
    viec += [(m, t, "day_du_28", 0, 0) for m in a.mo_hinh if m in DO_NHAY for t in ["tap", "tap_shop"]]
    t0 = time.time()
    kq = joblib.Parallel(a.n_jobs, verbose=1)(joblib.delayed(lam_viec)(*v, a.cache) for v in viec)
    print(f"Xong {len(viec)} việc trong {time.time() - t0:.0f} giây (tổng CPU {sum(k['giay'] for k in kq) / 60:.1f} phút)")
    if set(a.mo_hinh) != set(MO_HINH):
        print("Mới tính một phần mô hình: đã lưu cache, chưa ghi bảng.")
        return
    tai_lap()
    tong_hop(kq)
    ghi_duong_cong(duong_cong(a.n_jobs), "")
    bang_tuning_bo_phi_ship(a.n_jobs)
    print(f"Tổng thời gian {time.time() - t0:.0f} giây")


if __name__ == "__main__":
    main()
