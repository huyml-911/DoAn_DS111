# -*- coding: utf-8 -*-
"""
mo_hinh_gia.py – Khung mô hình dự đoán giá tai nghe (đồ án DS111).

Theo định hướng của thầy:
  * Mô hình CHÍNH là thuật toán truyền thống, giải thích được: hồi quy tuyến tính OLS (statsmodels).
  * Một mô hình HỘP ĐEN (Random Forest) chỉ để KIỂM CHỨNG: dùng đúng các biến của cùng công thức.
  * Mô hình dựa trên BIẾN và CÔNG THỨC được quản lý: mỗi công thức là một "mẫu" khai báo rõ biến,
    số biến tùy ý, lưu/tải dạng JSON đọc được bằng mắt (serialize), gom trong một kho công thức.
  * Lập trình hướng đối tượng, mỗi lớp một vai trò:

        BienSo            mô tả 1 biến đầu vào (tên, loại, biến đổi, nhóm tham chiếu, cách xử lý thiếu)
        MauCongThuc       1 công thức = biến mục tiêu + danh sách BienSo (+ tương tác), sinh chuỗi kiểu patsy
        KhoCongThuc       quản lý nhiều công thức, lưu/tải ket_qua/mo_hinh/kho_cong_thuc.json
        MoHinhGia         lớp cơ sở trừu tượng: huan_luyen, du_doan, danh_gia, luu/tai
          ├─ HoiQuyTuyenTinh   OLS: hệ số, p-value, khoảng tin cậy, % thay đổi giá, VIF, kiểm tra phần dư
          └─ HopDen            Random Forest + permutation importance (kiểm chứng)
        KiemChungHopDen   chạy cả hai trên cùng train/test, so sánh chỉ số và thứ hạng biến, kết luận

  * Mỗi lần huấn luyện tự ghi 1 dòng vào ket_qua/mo_hinh/bang_thi_nghiem.csv (nhật ký thí nghiệm) để thấy
    nhóm đã thử những công thức nào, kết quả ra sao.

Biến mục tiêu: log của giá. Notebook 05 dùng 'log10' (cùng thang với cột log_price của bảng ABT);
'log' (log tự nhiên) vẫn dùng được. Hệ số b của OLS đọc là: "khi biến tăng 1 đơn vị (hoặc thuộc nhóm này
thay vì nhóm tham chiếu) thì giá thay đổi khoảng (10^b − 1) × 100 %" (với log tự nhiên: (e^b − 1) × 100 %).
Các chỉ số đánh giá (RMSE, MAE, MAPE, R² giá) tính trên THANG GIÁ GỐC (đồng) sau khi đổi ngược từ log.

Cập nhật 06/12 (notebook 05 trên bảng ABT):
  * thêm bien_doi_muc_tieu = 'log10';
  * cross-validation không còn điền trung vị trên cả tập train trước khi chia fold (mỗi fold tự học trung vị
    của phần train của fold đó), thêm CV theo shop (lặp nhiều lần) và đếm số fold bị bỏ;
  * chỉ số thêm sai số trung vị theo % giá (cùng định nghĩa với notebook 04);
  * bảng hệ số có thể dùng sai số chuẩn vững HC3 khi phương sai phần dư không đồng nhất.
"""
from __future__ import annotations

import csv
import getpass
import json
import os
from abc import ABC, abstractmethod
from dataclasses import asdict, dataclass, field
from datetime import datetime

import numpy as np
import pandas as pd
import patsy

THU_MUC_MODELS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ket_qua", "mo_hinh")
FILE_NHAT_KY = os.path.join(THU_MUC_MODELS, "bang_thi_nghiem.csv")
FILE_KHO = os.path.join(THU_MUC_MODELS, "kho_cong_thuc.json")
# Môi trường cho patsy: công thức được phép dùng np.log, np.log1p (không phụ thuộc nơi gọi hàm)
_MOI_TRUONG = patsy.EvalEnvironment([{"np": np}])
# Biến đổi biến mục tiêu: tên → (hàm log, hàm ngược, tên trong công thức patsy)
_LOG = {"log": (np.log, np.exp, "np.log"),
        "log10": (np.log10, lambda x: np.power(10.0, x), "np.log10")}


# ============================================================================
# 1. Biến và công thức
# ============================================================================
@dataclass
class BienSo:
    """Mô tả một biến đầu vào của công thức.

    ten            : tên cột trong DataFrame
    loai           : 'so' (định lượng) hoặc 'phan_loai' (định tính)
    bien_doi       : 'none' | 'log1p' | 'chuan_hoa' (chỉ cho biến số); biến phân loại luôn mã hóa one-hot
    muc_tham_chieu : nhóm tham chiếu khi mã hóa biến phân loại (hệ số của các nhóm khác so với nhóm này)
    xu_ly_thieu    : 'bo_dong' (bỏ dòng thiếu) | 'trung_vi' (điền trung vị của tập train)
    mo_ta          : giải thích ngắn bằng tiếng Việt
    """
    ten: str
    loai: str = "so"
    bien_doi: str = "none"
    muc_tham_chieu: str | None = None
    xu_ly_thieu: str = "bo_dong"
    mo_ta: str = ""

    def __post_init__(self):
        if self.loai not in ("so", "phan_loai"):
            raise ValueError(f"loai phải là 'so' hoặc 'phan_loai', nhận '{self.loai}'")
        if self.bien_doi not in ("none", "log1p", "chuan_hoa", "onehot"):
            raise ValueError(f"bien_doi không hợp lệ: '{self.bien_doi}'")
        if self.loai == "phan_loai":
            self.bien_doi = "onehot"

    def bieu_thuc(self) -> str:
        """Biểu thức patsy của biến, ví dụ C(brand_group, Treatment('Không thương hiệu')) hoặc np.log1p(x)."""
        if self.loai == "phan_loai":
            if self.muc_tham_chieu is not None:
                return f"C({self.ten}, Treatment({self.muc_tham_chieu!r}))"
            return f"C({self.ten})"
        if self.bien_doi == "log1p":
            return f"np.log1p({self.ten})"
        if self.bien_doi == "chuan_hoa":
            return f"standardize({self.ten})"
        return self.ten

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict) -> "BienSo":
        return cls(**d)


@dataclass
class MauCongThuc:
    """Một công thức (mẫu) mô hình: biến mục tiêu + số biến đầu vào TÙY Ý (+ tương tác tùy chọn).

    Không chứa số liệu hay hệ số, chỉ mô tả "dùng biến gì, biến đổi ra sao" → lưu/tải bằng JSON.
    """
    ten: str
    danh_sach_bien: list[BienSo]
    bien_muc_tieu: str = "price"
    bien_doi_muc_tieu: str = "log"          # 'log' (log tự nhiên), 'log10' hoặc 'none'
    tuong_tac: list[tuple[str, str]] = field(default_factory=list)
    mo_ta: str = ""
    nguoi_tao: str = ""
    ngay_tao: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d"))
    phien_ban: int = 1

    # ---- sinh công thức ----
    def ve_trai(self) -> str:
        if self.bien_doi_muc_tieu in _LOG:
            return f"{_LOG[self.bien_doi_muc_tieu][2]}({self.bien_muc_tieu})"
        return self.bien_muc_tieu

    def ve_phai(self) -> str:
        if not self.danh_sach_bien:
            return "1"                                     # mô hình chỉ có hệ số chặn (mốc so sánh)
        bt = {b.ten: b.bieu_thuc() for b in self.danh_sach_bien}
        phan = [bt[b.ten] for b in self.danh_sach_bien]
        for a, c in self.tuong_tac:
            phan.append(f"{bt[a]}:{bt[c]}")
        return " + ".join(phan)

    def chuoi_cong_thuc(self) -> str:
        """Chuỗi công thức kiểu patsy, ví dụ: np.log(price) ~ C(brand_group, Treatment('...')) + bluetooth_version_num"""
        return f"{self.ve_trai()} ~ {self.ve_phai()}"

    @property
    def so_bien(self) -> int:
        return len(self.danh_sach_bien)

    def ten_day_du(self) -> str:
        return f"{self.ten} v{self.phien_ban}"

    # ---- chuẩn bị dữ liệu theo công thức ----
    def cac_cot_can(self) -> list[str]:
        return [self.bien_muc_tieu] + [b.ten for b in self.danh_sach_bien]

    def chuan_bi(self, df: pd.DataFrame, trung_vi: dict | None = None) -> tuple[pd.DataFrame, dict]:
        """Lấy đúng các cột cần, xử lý thiếu theo từng BienSo. Trả về (df sạch, trung vị đã dùng).
        Tự động tạo `phi_ship_100k` / `phi_ship_chan` từ `shipping_fee` nếu dữ liệu mới chưa có sẵn."""
        cot_can = self.cac_cot_can()
        thieu_ship = [c for c in ("phi_ship_100k", "phi_ship_chan") if c in cot_can and c not in df.columns]
        if thieu_ship and "shipping_fee" in df.columns:
            df = df.copy()
            if "phi_ship_100k" not in df.columns:
                df["phi_ship_100k"] = df["shipping_fee"] / 1e5
            if "phi_ship_chan" not in df.columns:
                df["phi_ship_chan"] = df["phi_ship_100k"].clip(upper=1.0)
        d = df[cot_can].copy()
        trung_vi = dict(trung_vi or {})
        for b in self.danh_sach_bien:
            if b.loai == "so" and b.xu_ly_thieu == "trung_vi":
                if b.ten not in trung_vi:
                    trung_vi[b.ten] = float(d[b.ten].median())
                d[b.ten] = d[b.ten].fillna(trung_vi[b.ten])
        d = d.dropna()
        if self.bien_doi_muc_tieu in _LOG:
            d = d[d[self.bien_muc_tieu] > 0]
        return d, trung_vi

    # ---- serialize ----
    def to_dict(self) -> dict:
        return {
            "ten": self.ten, "phien_ban": self.phien_ban, "mo_ta": self.mo_ta,
            "nguoi_tao": self.nguoi_tao, "ngay_tao": self.ngay_tao,
            "bien_muc_tieu": self.bien_muc_tieu, "bien_doi_muc_tieu": self.bien_doi_muc_tieu,
            "danh_sach_bien": [b.to_dict() for b in self.danh_sach_bien],
            "tuong_tac": [list(t) for t in self.tuong_tac],
            "cong_thuc": self.chuoi_cong_thuc(),
        }

    @classmethod
    def from_dict(cls, d: dict) -> "MauCongThuc":
        return cls(ten=d["ten"], danh_sach_bien=[BienSo.from_dict(b) for b in d["danh_sach_bien"]],
                   bien_muc_tieu=d.get("bien_muc_tieu", "price"),
                   bien_doi_muc_tieu=d.get("bien_doi_muc_tieu", "log"),
                   tuong_tac=[tuple(t) for t in d.get("tuong_tac", [])], mo_ta=d.get("mo_ta", ""),
                   nguoi_tao=d.get("nguoi_tao", ""), ngay_tao=d.get("ngay_tao", ""),
                   phien_ban=d.get("phien_ban", 1))

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2)

    @classmethod
    def from_json(cls, s: str) -> "MauCongThuc":
        return cls.from_dict(json.loads(s))


class KhoCongThuc:
    """Kho quản lý các công thức của nhóm (thêm / lấy / liệt kê / xóa, lưu-tải một file JSON).

    Thêm công thức trùng tên → tự tăng phiên bản (giữ lại các phiên bản cũ để thấy quá trình thử nghiệm).
    """

    def __init__(self, duong_dan: str = FILE_KHO):
        self.duong_dan = duong_dan
        self._kho: dict[str, MauCongThuc] = {}

    def them(self, ct: MauCongThuc) -> MauCongThuc:
        cu = [c for c in self._kho.values() if c.ten == ct.ten]
        if cu:
            ct.phien_ban = max(c.phien_ban for c in cu) + 1
        self._kho[ct.ten_day_du()] = ct
        return ct

    def lay(self, ten: str, phien_ban: int | None = None) -> MauCongThuc:
        ung_vien = [c for c in self._kho.values() if c.ten == ten]
        if not ung_vien:
            raise KeyError(f"Không có công thức '{ten}' trong kho")
        if phien_ban is None:
            return max(ung_vien, key=lambda c: c.phien_ban)
        return next(c for c in ung_vien if c.phien_ban == phien_ban)

    def liet_ke(self) -> pd.DataFrame:
        return pd.DataFrame([{"ten": c.ten, "phien_ban": c.phien_ban, "so_bien": c.so_bien,
                              "nguoi_tao": c.nguoi_tao, "mo_ta": c.mo_ta,
                              "cong_thuc": c.chuoi_cong_thuc()} for c in self._kho.values()])

    def xoa(self, ten: str, phien_ban: int | None = None) -> None:
        for k in [k for k, c in self._kho.items()
                  if c.ten == ten and (phien_ban is None or c.phien_ban == phien_ban)]:
            del self._kho[k]

    def luu(self) -> str:
        os.makedirs(os.path.dirname(self.duong_dan), exist_ok=True)
        with open(self.duong_dan, "w", encoding="utf-8") as f:
            json.dump([c.to_dict() for c in self._kho.values()], f, ensure_ascii=False, indent=2)
        return self.duong_dan

    @classmethod
    def tai(cls, duong_dan: str = FILE_KHO) -> "KhoCongThuc":
        kho = cls(duong_dan)
        if os.path.exists(duong_dan):
            with open(duong_dan, encoding="utf-8") as f:
                for d in json.load(f):
                    c = MauCongThuc.from_dict(d)
                    kho._kho[c.ten_day_du()] = c
        return kho


# ============================================================================
# 2. Đánh giá chung
# ============================================================================
def chi_so(y_gia_that: np.ndarray, y_gia_du_doan: np.ndarray,
           y_log_that: np.ndarray | None = None, y_log_du_doan: np.ndarray | None = None) -> dict:
    """Chỉ số trên thang giá gốc (đồng): R², RMSE, MAE, MAPE; kèm R² trên thang log nếu có."""
    y, p = np.asarray(y_gia_that, float), np.asarray(y_gia_du_doan, float)
    ss_res, ss_tot = np.sum((y - p) ** 2), np.sum((y - y.mean()) ** 2)
    kq = {"r2_gia": 1 - ss_res / ss_tot if ss_tot > 0 else np.nan,
          "rmse": float(np.sqrt(np.mean((y - p) ** 2))),
          "mae": float(np.mean(np.abs(y - p))),
          "mape": float(np.mean(np.abs((y - p) / y)) * 100),
          # sai số theo chiều lớn hơn: max(thật/dự đoán, dự đoán/thật) − 1 (như notebook 04)
          "sai_so_trung_vi_pct": float(np.median(np.maximum(y / p, p / y) - 1) * 100)}
    if y_log_that is not None:
        a, b = np.asarray(y_log_that, float), np.asarray(y_log_du_doan, float)
        st = np.sum((a - a.mean()) ** 2)
        kq["r2_log"] = 1 - np.sum((a - b) ** 2) / st if st > 0 else np.nan
        kq["rmse_log"] = float(np.sqrt(np.mean((a - b) ** 2)))
        kq["mae_log"] = float(np.mean(np.abs(a - b)))
    return {k: float(v) for k, v in kq.items()}


# ============================================================================
# 3. Mô hình
# ============================================================================
class MoHinhGia(ABC):
    """Lớp cơ sở trừu tượng cho mọi mô hình dự đoán giá dựng từ một MauCongThuc.

    Quy trình chung: chuan_bi (theo công thức) → ma trận thiết kế patsy (cùng biến cho mọi mô hình)
    → huan_luyen → du_doan → danh_gia → luu/tai. Mỗi lần huấn luyện ghi nhật ký thí nghiệm.
    """
    ten_mo_hinh = "co_so"

    def __init__(self, cong_thuc: MauCongThuc, kich_ban: str = "", nguoi_chay: str | None = None):
        self.cong_thuc = cong_thuc
        self.kich_ban = kich_ban
        self.nguoi_chay = nguoi_chay or getpass.getuser()
        self.trung_vi: dict = {}
        self.thiet_ke = None          # patsy DesignInfo của vế phải (dùng lại khi dự đoán)
        self.ten_cot: list[str] = []
        self.ket_qua: dict = {}

    # ---- ma trận thiết kế ----
    def _ma_tran(self, df: pd.DataFrame, huan_luyen: bool):
        d, self.trung_vi = self.cong_thuc.chuan_bi(df, None if huan_luyen else self.trung_vi)
        if huan_luyen:
            y, X = patsy.dmatrices(self.cong_thuc.chuoi_cong_thuc(), d, return_type="dataframe",
                                   eval_env=_MOI_TRUONG)
            self.thiet_ke = X.design_info
            self.ten_cot = list(X.columns)
            return y.iloc[:, 0], X, d
        X = patsy.build_design_matrices([self.thiet_ke], d, return_type="dataframe")[0]
        bd = self.cong_thuc.bien_doi_muc_tieu
        y = _LOG[bd][0](d[self.cong_thuc.bien_muc_tieu]) if bd in _LOG else d[self.cong_thuc.bien_muc_tieu]
        return y, X, d

    def _ve_gia(self, y_du_doan) -> np.ndarray:
        bd = self.cong_thuc.bien_doi_muc_tieu
        return np.asarray(_LOG[bd][1](np.asarray(y_du_doan, float))) if bd in _LOG else np.asarray(y_du_doan)

    # ---- giao diện chung ----
    def huan_luyen(self, df: pd.DataFrame) -> "MoHinhGia":
        y, X, _ = self._ma_tran(df, huan_luyen=True)
        self._fit(X, y)
        self.so_dong_train = len(y)
        return self

    def du_doan(self, df: pd.DataFrame) -> pd.Series:
        """Dự đoán GIÁ (đồng) cho các dòng đủ dữ liệu theo công thức."""
        _, X, d = self._ma_tran(df, huan_luyen=False)
        return pd.Series(self._ve_gia(self._predict(X)), index=d.index, name="gia_du_doan")

    def danh_gia(self, df_test: pd.DataFrame, df_train: pd.DataFrame | None = None,
                 k_fold: int = 5, ghi_nhat_ky: bool = True, ghi_chu: str = "",
                 nhom_cv: str | None = None, so_lan_cv: int = 10) -> dict:
        """Chỉ số trên tập test (thang giá gốc) + R² cross-validation k-fold trên tập train (thang log).
        nhom_cv = tên cột (vd 'seller_name'): thêm CV theo nhóm, lặp so_lan_cv lần → cv_r2_log_nhom."""
        y_log, X, d = self._ma_tran(df_test, huan_luyen=False)
        p_log = self._predict(X)
        kq = chi_so(self._ve_gia(y_log), self._ve_gia(p_log), y_log, p_log)
        kq["so_dong_test"] = int(len(y_log))
        kq["so_dong_train"] = int(getattr(self, "so_dong_train", 0))
        kq.update(self._chi_so_rieng())
        if df_train is not None and k_fold:
            kq["cv_r2_log"] = self.cross_validation(df_train, k_fold)["cv_r2_log"]
            if nhom_cv:
                kq["cv_r2_log_nhom"] = self.cross_validation(df_train, k_fold, nhom_cv, so_lan_cv)["cv_r2_log"]
        self.ket_qua = kq
        if ghi_nhat_ky:
            self._ghi_nhat_ky(kq, ghi_chu)
        return kq

    def danh_gia_cv(self, df_train: pd.DataFrame, k: int = 5, nhom_cv: str | None = "seller_name",
                    so_lan_cv: int = 10, ghi_nhat_ky: bool = True, ghi_chu: str = "") -> dict:
        """Đánh giá CHỈ trên tập train (dùng để chọn công thức, không đụng tập test):
        huấn luyện trên toàn bộ train (R², R² hiệu chỉnh) + R² KFold + R² CV theo nhóm (lặp so_lan_cv lần)."""
        self.huan_luyen(df_train)
        a = self.cross_validation(df_train, k)
        b = self.cross_validation(df_train, k, nhom_cv, so_lan_cv) if nhom_cv else {}
        kq = {"so_dong_train": int(self.so_dong_train), "cv_r2_log": a["cv_r2_log"],
              "cv_r2_log_nhom": b.get("cv_r2_log"), "cv_nhom_thap_nhat": b.get("cv_thap_nhat"),
              "cv_nhom_cao_nhat": b.get("cv_cao_nhat"), "so_fold_bo": a["so_fold_bo"] + b.get("so_fold_bo", 0)}
        kq.update(self._chi_so_rieng())
        self.ket_qua = kq
        if ghi_nhat_ky:
            self._ghi_nhat_ky(kq, ghi_chu or "chọn công thức: chỉ cross-validation trên train")
        return kq

    def cross_validation(self, df: pd.DataFrame, k: int = 5, nhom: str | None = None, so_lan: int = 1) -> dict:
        """R² (thang log) k-fold trên df. Mỗi fold huấn luyện một bản sao mới: trung vị điền thiếu,
        chuẩn hóa, mã hóa đều học từ phần train của fold đó (không nhìn phần kiểm tra).

        nhom = None : KFold ngẫu nhiên (random_state = 42), so_lan lần với random_state 42, 43, …
        nhom = cột  : cả nhóm (vd cả shop) vào cùng một fold; lặp so_lan lần với các cách xếp nhóm khác nhau.
        Fold có nhóm phân loại mà phần train chưa từng thấy thì không dự đoán được → bỏ và đếm (so_fold_bo)."""
        from sklearn.model_selection import KFold
        d = df.reset_index(drop=True)
        diem_lan, bo = [], 0
        for lan in range(so_lan):
            if nhom is None:
                cac_fold = [te for _, te in KFold(n_splits=k, shuffle=True, random_state=42 + lan).split(d)]
            else:
                ds = np.sort(d[nhom].unique())
                fold_cua = dict(zip(ds, np.random.RandomState(lan).permutation(len(ds)) % k))
                f = d[nhom].map(fold_cua).values
                cac_fold = [np.where(f == i)[0] for i in range(k)]
            diem = []
            for te in cac_fold:
                tr = np.setdiff1d(np.arange(len(d)), te)
                m = self.__class__(self.cong_thuc, self.kich_ban, self.nguoi_chay)
                m._tham_so_tu(self)
                try:
                    m.huan_luyen(d.iloc[tr])
                    y, X, _ = m._ma_tran(d.iloc[te], huan_luyen=False)
                    p = m._predict(X)
                    diem.append(1 - np.sum((y - p) ** 2) / np.sum((y - y.mean()) ** 2))
                except Exception:          # nhóm phân loại hiếm không có trong phần train của fold
                    bo += 1
            if diem:
                diem_lan.append(float(np.mean(diem)))
        self.cv_chi_tiet = {"diem_tung_lan": diem_lan, "so_fold_bo": bo}
        return {"cv_r2_log": float(np.mean(diem_lan)) if diem_lan else float("nan"),
                "cv_thap_nhat": float(np.min(diem_lan)) if diem_lan else float("nan"),
                "cv_cao_nhat": float(np.max(diem_lan)) if diem_lan else float("nan"),
                "so_fold_bo": bo}

    def _ghi_nhat_ky(self, kq: dict, ghi_chu: str = "") -> None:
        os.makedirs(THU_MUC_MODELS, exist_ok=True)
        dong = {"thoi_gian": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "kich_ban": self.kich_ban,
                "cong_thuc": self.cong_thuc.ten_day_du(), "mo_hinh": self.ten_mo_hinh,
                "so_bien": self.cong_thuc.so_bien, "so_cot_thiet_ke": len(self.ten_cot),
                "so_dong_train": kq.get("so_dong_train"), "so_dong_test": kq.get("so_dong_test"),
                "r2_log": kq.get("r2_log"), "rmse_log": kq.get("rmse_log"), "mae_log": kq.get("mae_log"),
                "r2_hieu_chinh": kq.get("r2_hieu_chinh_train"),
                "cv_r2_log": kq.get("cv_r2_log"), "cv_r2_log_nhom": kq.get("cv_r2_log_nhom"),
                "r2_gia": kq.get("r2_gia"), "rmse": kq.get("rmse"),
                "mae": kq.get("mae"), "mape": kq.get("mape"), "sai_so_trung_vi_pct": kq.get("sai_so_trung_vi_pct"),
                "nguoi_chay": self.nguoi_chay,
                "cong_thuc_day_du": self.cong_thuc.chuoi_cong_thuc(), "ghi_chu": ghi_chu}
        moi = not os.path.exists(FILE_NHAT_KY)
        with open(FILE_NHAT_KY, "a", encoding="utf-8-sig" if moi else "utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(dong))
            if moi:
                w.writeheader()
            w.writerow({k: (round(v, 6) if isinstance(v, float) else v) for k, v in dong.items()})

    # ---- phần riêng của từng mô hình ----
    @abstractmethod
    def _fit(self, X: pd.DataFrame, y: pd.Series): ...

    @abstractmethod
    def _predict(self, X: pd.DataFrame) -> np.ndarray: ...

    def _chi_so_rieng(self) -> dict:
        return {}

    def _tham_so_tu(self, khac: "MoHinhGia") -> None:
        """Sao chép siêu tham số khi tạo bản sao cho cross-validation."""

    @abstractmethod
    def luu(self, thu_muc: str = THU_MUC_MODELS) -> str: ...


class HoiQuyTuyenTinh(MoHinhGia):
    """Mô hình CHÍNH, giải thích được: hồi quy tuyến tính OLS (statsmodels) theo MauCongThuc."""
    ten_mo_hinh = "OLS"

    def _fit(self, X, y):
        import statsmodels.api as sm
        self.kq_ols = sm.OLS(y, X).fit()
        self.he_so_ = self.kq_ols.params

    def _predict(self, X):
        return np.asarray(X[self.ten_cot] @ self.he_so_.values)

    def _chi_so_rieng(self) -> dict:
        return {"r2_train_log": float(self.kq_ols.rsquared),
                "r2_hieu_chinh_train": float(self.kq_ols.rsquared_adj)}

    # ---- diễn giải ----
    def bang_he_so(self, sai_so: str = "thuong") -> pd.DataFrame:
        """Hệ số, sai số chuẩn, t, p-value, khoảng tin cậy 95% và % thay đổi giá = (10^b − 1)·100
        (log tự nhiên: (e^b − 1)·100; khoảng tin cậy của % cũng đổi theo).
        sai_so = 'HC3': sai số chuẩn vững khi phương sai phần dư không đồng nhất (hệ số không đổi, chỉ p-value/CI đổi)."""
        r = self.kq_ols if sai_so == "thuong" else self.kq_ols.get_robustcov_results(cov_type=sai_so)
        ten = self.kq_ols.params.index
        ci = np.asarray(r.conf_int())
        bang = pd.DataFrame({"he_so": np.asarray(r.params), "sai_so_chuan": np.asarray(r.bse),
                             "t": np.asarray(r.tvalues), "p_value": np.asarray(r.pvalues),
                             "ci_duoi": ci[:, 0], "ci_tren": ci[:, 1]}, index=ten)
        bd = self.cong_thuc.bien_doi_muc_tieu
        if bd in _LOG:
            nguoc = _LOG[bd][1]
            bang["pct_thay_doi_gia"] = (nguoc(bang["he_so"].values) - 1) * 100
            bang["pct_ci_duoi"] = (nguoc(bang["ci_duoi"].values) - 1) * 100
            bang["pct_ci_tren"] = (nguoc(bang["ci_tren"].values) - 1) * 100
            # Intercept là mức log(giá) tại điểm gốc, không phải tỷ lệ % thay đổi giá
            if "Intercept" in bang.index:
                bang.loc["Intercept", ["pct_thay_doi_gia", "pct_ci_duoi", "pct_ci_tren"]] = np.nan
        bang["co_y_nghia_5pct"] = bang["p_value"] < 0.05
        return bang

    def dien_giai(self, alpha: float = 0.05, sai_so: str = "thuong") -> list[str]:
        """Câu diễn giải bằng lời cho từng hệ số có ý nghĩa thống kê."""
        out = []
        for ten, r in self.bang_he_so(sai_so).drop(index="Intercept", errors="ignore").iterrows():
            if r["p_value"] >= alpha:
                continue
            huong = "cao hơn" if r["he_so"] > 0 else "thấp hơn"
            pct = abs(r.get("pct_thay_doi_gia", r["he_so"]))
            out.append(f"{ten}: giá {huong} khoảng {pct:.1f}% (p = {r['p_value']:.3g}), "
                       f"khi các biến khác giữ nguyên")
        return out

    def phuong_trinh(self, so_le: int = 3) -> str:
        phan = [f"{self.he_so_.iloc[0]:.{so_le}f}"]
        for ten, b in self.he_so_.iloc[1:].items():
            phan.append(f"{'+' if b >= 0 else '−'} {abs(b):.{so_le}f}·[{ten}]")
        return f"{self.cong_thuc.ve_trai()} = " + " ".join(phan)

    def vif(self) -> pd.DataFrame:
        """Hệ số phóng đại phương sai: > 5–10 là dấu hiệu đa cộng tuyến."""
        from statsmodels.stats.outliers_influence import variance_inflation_factor
        X = self.kq_ols.model.exog
        ten = self.kq_ols.model.exog_names
        rows = [{"bien": ten[i], "vif": float(variance_inflation_factor(X, i))}
                for i in range(X.shape[1]) if ten[i] != "Intercept"]
        return pd.DataFrame(rows)

    def kiem_tra_phan_du(self) -> dict:
        """Jarque-Bera (phần dư có chuẩn không) và Breusch-Pagan (phương sai có đồng nhất không)."""
        from statsmodels.stats.diagnostic import het_breuschpagan
        from statsmodels.stats.stattools import jarque_bera
        resid = self.kq_ols.resid
        jb, jb_p, _, _ = jarque_bera(resid)
        kq = {"jarque_bera": float(jb), "jb_p": float(jb_p),
              "phan_du_chuan": bool(jb_p >= 0.05)}
        if self.kq_ols.model.exog.shape[1] > 1:
            bp, bp_p, _, _ = het_breuschpagan(resid, self.kq_ols.model.exog)
            kq.update({"breusch_pagan": float(bp), "bp_p": float(bp_p),
                       "phuong_sai_dong_nhat": bool(bp_p >= 0.05)})
        return kq

    # ---- lưu / tải ----
    def luu(self, thu_muc: str = THU_MUC_MODELS) -> str:
        os.makedirs(thu_muc, exist_ok=True)
        duong_dan = os.path.join(thu_muc, f"ols_{self.cong_thuc.ten}_v{self.cong_thuc.phien_ban}.json")
        bang = self.bang_he_so()
        noi_dung = {
            "loai_mo_hinh": "OLS", "cong_thuc": self.cong_thuc.to_dict(),
            "phuong_trinh": self.phuong_trinh(),
            "he_so": {k: float(v) for k, v in self.he_so_.items()},
            "p_value": {k: float(v) for k, v in bang["p_value"].items()},
            "ten_cot_thiet_ke": self.ten_cot, "trung_vi_dien_thieu": self.trung_vi,
            "danh_gia": self.ket_qua, "kich_ban": self.kich_ban, "nguoi_chay": self.nguoi_chay,
            "ngay_huan_luyen": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }
        with open(duong_dan, "w", encoding="utf-8") as f:
            json.dump(noi_dung, f, ensure_ascii=False, indent=2)
        return duong_dan

    @classmethod
    def tai(cls, duong_dan: str, df_mau: pd.DataFrame) -> "HoiQuyTuyenTinh":
        """Tải mô hình đã lưu. Cần một df mẫu có đủ cột để dựng lại cấu trúc mã hóa của patsy."""
        with open(duong_dan, encoding="utf-8") as f:
            d = json.load(f)
        m = cls(MauCongThuc.from_dict(d["cong_thuc"]), d.get("kich_ban", ""), d.get("nguoi_chay"))
        m.trung_vi = d.get("trung_vi_dien_thieu", {})
        dd, _ = m.cong_thuc.chuan_bi(df_mau, m.trung_vi)
        _, X = patsy.dmatrices(m.cong_thuc.chuoi_cong_thuc(), dd, return_type="dataframe", eval_env=_MOI_TRUONG)
        m.thiet_ke, m.ten_cot = X.design_info, d["ten_cot_thiet_ke"]
        m.he_so_ = pd.Series(d["he_so"])[m.ten_cot]
        m.ket_qua = d.get("danh_gia", {})
        return m


class HopDen(MoHinhGia):
    """Mô hình HỘP ĐEN để KIỂM CHỨNG: Random Forest trên ĐÚNG các cột thiết kế của cùng công thức."""
    ten_mo_hinh = "RandomForest"

    def __init__(self, cong_thuc: MauCongThuc, kich_ban: str = "", nguoi_chay: str | None = None,
                 n_estimators: int = 500, min_samples_leaf: int = 3, random_state: int = 42):
        super().__init__(cong_thuc, kich_ban, nguoi_chay)
        self.tham_so = dict(n_estimators=n_estimators, min_samples_leaf=min_samples_leaf,
                            random_state=random_state, n_jobs=-1)

    def _tham_so_tu(self, khac):
        self.tham_so = dict(khac.tham_so)

    def _fit(self, X, y):
        from sklearn.ensemble import RandomForestRegressor
        self.rf = RandomForestRegressor(**self.tham_so).fit(X.drop(columns="Intercept", errors="ignore"), y)

    def _predict(self, X):
        return self.rf.predict(X.drop(columns="Intercept", errors="ignore"))

    def tam_quan_trong(self, df: pd.DataFrame, lap: int = 20) -> pd.DataFrame:
        """Permutation importance (giảm R² khi xáo trộn từng cột) trên df cho trước, gom theo biến gốc."""
        from sklearn.inspection import permutation_importance
        y, X, _ = self._ma_tran(df, huan_luyen=False)
        X = X.drop(columns="Intercept", errors="ignore")
        r = permutation_importance(self.rf, X, y, n_repeats=lap, random_state=42, n_jobs=-1)
        bang = pd.DataFrame({"cot": X.columns, "giam_r2": r.importances_mean})
        bang["bien"] = bang["cot"].map(lambda c: _bien_goc(c, self.cong_thuc))
        return bang.groupby("bien", as_index=False)["giam_r2"].sum().sort_values("giam_r2", ascending=False)

    def luu(self, thu_muc: str = THU_MUC_MODELS) -> str:
        import joblib
        os.makedirs(thu_muc, exist_ok=True)
        goc = os.path.join(thu_muc, f"hopden_{self.cong_thuc.ten}_v{self.cong_thuc.phien_ban}")
        joblib.dump({"rf": self.rf, "ten_cot": self.ten_cot, "trung_vi": self.trung_vi}, goc + ".joblib")
        with open(goc + ".json", "w", encoding="utf-8") as f:
            json.dump({"loai_mo_hinh": "RandomForest (kiểm chứng)", "cong_thuc": self.cong_thuc.to_dict(),
                       "tham_so": self.tham_so, "danh_gia": self.ket_qua, "file_mo_hinh": goc + ".joblib",
                       "ngay_huan_luyen": datetime.now().strftime("%Y-%m-%d %H:%M")},
                      f, ensure_ascii=False, indent=2)
        return goc + ".joblib"


def _bien_goc(ten_cot: str, ct: MauCongThuc) -> str:
    """Đổi tên cột thiết kế patsy (vd C(brand_group, ...)[T.Thương hiệu lớn]) về tên biến gốc."""
    if ":" in ten_cot:
        return "tương tác: " + " × ".join(_bien_goc(p, ct) for p in ten_cot.split(":"))
    for b in ct.danh_sach_bien:
        if b.ten in ten_cot:
            return b.ten
    return ten_cot


# ============================================================================
# 4. Kiểm chứng: mô hình giải thích được vs hộp đen
# ============================================================================
class KiemChungHopDen:
    """Chạy OLS và hộp đen trên CÙNG công thức, CÙNG train/test; so chỉ số và thứ hạng biến; kết luận."""

    def __init__(self, cong_thuc: MauCongThuc, kich_ban: str = "", nguoi_chay: str | None = None,
                 nguong_r2: float = 0.05):
        self.cong_thuc = cong_thuc
        self.kich_ban = kich_ban
        self.nguoi_chay = nguoi_chay
        self.nguong_r2 = nguong_r2

    def chay(self, df_train: pd.DataFrame, df_test: pd.DataFrame, k_fold: int = 5,
             nhom_cv: str | None = None, so_lan_cv: int = 10) -> dict:
        self.ols = HoiQuyTuyenTinh(self.cong_thuc, self.kich_ban, self.nguoi_chay).huan_luyen(df_train)
        self.hd = HopDen(self.cong_thuc, self.kich_ban, self.nguoi_chay).huan_luyen(df_train)
        k_ols = self.ols.danh_gia(df_test, df_train, k_fold, ghi_chu="kiểm chứng – mô hình chính",
                                  nhom_cv=nhom_cv, so_lan_cv=so_lan_cv)
        k_hd = self.hd.danh_gia(df_test, df_train, k_fold, ghi_chu="kiểm chứng – hộp đen",
                                nhom_cv=nhom_cv, so_lan_cv=so_lan_cv)
        cot = ["r2_log", "rmse_log", "mae_log", "cv_r2_log"]
        if nhom_cv:
            cot.append("cv_r2_log_nhom")
        cot += ["r2_gia", "rmse", "mae", "mape", "so_dong_train", "so_dong_test"]
        self.bang_so_sanh = pd.DataFrame({"OLS (giải thích được)": k_ols, "Random Forest (hộp đen)": k_hd}).T[cot]
        self.bang_thu_hang = self._thu_hang(df_test)
        self.ket_luan = self._ket_luan(k_ols, k_hd)
        return {"so_sanh": self.bang_so_sanh, "thu_hang": self.bang_thu_hang, "ket_luan": self.ket_luan}

    def _thu_hang(self, df_test: pd.DataFrame) -> pd.DataFrame:
        bang = self.ols.bang_he_so().drop(index="Intercept", errors="ignore")
        ols = (bang.assign(bien=[_bien_goc(c, self.cong_thuc) for c in bang.index])
               .groupby("bien")["t"].apply(lambda s: s.abs().max()).rename("ols_max_abs_t"))
        hd = self.hd.tam_quan_trong(df_test).set_index("bien")["giam_r2"].rename("hopden_giam_r2")
        out = pd.concat([ols, hd], axis=1)
        out["hang_ols"] = out["ols_max_abs_t"].rank(ascending=False).astype("Int64")
        out["hang_hopden"] = out["hopden_giam_r2"].rank(ascending=False).astype("Int64")
        return out.sort_values("hang_ols")

    def _ket_luan(self, k_ols: dict, k_hd: dict) -> str:
        chenh = k_hd["r2_log"] - k_ols["r2_log"]
        cau = [f"R² (thang log) trên test: OLS = {k_ols['r2_log']:.3f}, hộp đen = {k_hd['r2_log']:.3f} "
               f"(chênh {chenh:+.3f}); MAPE: OLS = {k_ols['mape']:.1f}%, hộp đen = {k_hd['mape']:.1f}%."]
        if chenh > self.nguong_r2:
            cau.append(f"Hộp đen tốt hơn rõ rệt (> {self.nguong_r2:.2f}) → OLS có thể bỏ sót quan hệ phi tuyến "
                       "hoặc tương tác; nên thử thêm biến đổi / tương tác cho các biến đứng đầu bảng "
                       "tầm quan trọng của hộp đen.")
        else:
            cau.append("Hộp đen không tốt hơn đáng kể → mô hình tuyến tính đã nắm được phần lớn thông tin "
                       "của các biến này; giữ OLS làm mô hình chính vì giải thích được.")
        try:
            from scipy.stats import spearmanr
            tg = self.bang_thu_hang.dropna()
            if len(tg) >= 3:
                rho = spearmanr(tg["hang_ols"], tg["hang_hopden"]).statistic
                cau.append(f"Thứ hạng biến quan trọng giữa hai mô hình tương đồng Spearman ρ = {rho:.2f}"
                           + (" (khá nhất quán)." if rho >= 0.5 else " (khác nhau đáng kể – xem bảng thứ hạng)."))
        except Exception:
            pass
        return " ".join(cau)
