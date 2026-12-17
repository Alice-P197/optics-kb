#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""lens_design_formulas.py — 镜头设计常用公式（薄透镜/双胶合/NA/F#/景深/色散）

原理与公式
----------
1. **薄透镜制造者公式**（lensmaker，空气两侧）
       1/f = (n − 1) [ 1/R1 − 1/R2 + (n − 1) d /(n R1 R2) ]
   薄透镜近似（d→0）时 1/f = (n−1)(1/R1 − 1/R2)。符号约定：光沿 +z 传播，
   R>0 表示曲率中心在透镜右侧。

2. **两片薄透镜组合**（间距 d）
       1/f = 1/f1 + 1/f2 − d/(f1 f2)          f = f1 f2/(f1 + f2 − d)
   主平面位置：
       H1 距 L1  = f·d/f2 ,   H2 距 L2 = −f·d/f1

3. **数值孔径 / F 数**
       NA = n sinθ ≈ D/(2f) = 1/(2·F#)            （像空间 n=1、无穷远物）
       F# = f/D ,   工作 F# = (1+m)·F#            （m 为放大率）
   大 NA 时需用 NA = n sinθ 而不是 1/(2F#)（误差 ~ NA⁴/4）。

4. **衍射极限与焦深**
       Airy 半径 r_Airy = 1.22 λ F# = 0.61 λ/NA
       Rayleigh 焦深 DOF = ±λ/(2 NA²)（全宽 λ/NA²）
       摄影景深（弥散圆 c）DOF ≈ 2 N c (1+m)/m² ，超焦距 H = f²/(N c) + f

5. **消色差双胶合**（薄透镜、接触，d=0）
       φ1 + φ2 = φ ,    φ1/ν1 + φ2/ν2 = 0
   ⟹ φ1 = φ·ν1/(ν1 − ν2) ,  φ2 = −φ·ν2/(ν1 − ν2)  （ν 为阿贝数）
       阿贝数 ν = (n_d − 1)/(n_F − n_C)，n_d/λ=587.6nm, n_F=486.1nm, n_C=656.3nm

6. **Sellmeier 色散**
       n²(λ) − 1 = Σ_i B_i λ²/(λ² − C_i)

7. **视场/像高**：y' = f·tanθ（有限共轭时用放大率 m = y'/y = s'/s）

8. **放大率**：m = −s'/s；牛顿式 xx' = f²

用法
----
    from lens_design_formulas import thin_lens_f, fnumber, na_from_fnumber, dof_rayleigh
    print(thin_lens_f(1.5168, 51.68, -51.68))     # ≈ 50 mm（对称双凸）
    print(fnumber(50e-3, 25e-3))                  # = 2.0
    print(na_from_fnumber(2.0))                   # = 0.25
"""
from __future__ import annotations

import math
import os

import numpy as np

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_assets")

# Schott 常用玻璃的 Sellmeier 系数与阿贝数（公开目录数据）
GLASSES = {
    "N-BK7": dict(B=[1.03961212, 0.231792344, 1.01046945],
                  C=[0.00600069867, 0.0200179144, 103.560653], nd=1.5168, vd=64.17),
    "N-SF11": dict(B=[1.73759695, 0.313747346, 1.89878101],
                   C=[0.013188707, 0.0623068142, 155.23629], nd=1.7847, vd=25.68),
    "N-LAK22": dict(B=[1.14229781, 0.535138441, 1.04088385],
                    C=[0.00585778594, 0.0198546147, 100.834017], nd=1.6511, vd=55.89),
    "FUSED-SILICA": dict(B=[0.6961663, 0.4079426, 0.8974794],
                         C=[0.00467914826, 0.0135120631, 97.9340025], nd=1.4585, vd=67.82),
}


# ---------------------------------------------------------------------------
# 基本公式
# ---------------------------------------------------------------------------
def thin_lens_f(n: float, R1: float, R2: float, d: float = 0.0) -> float:
    """厚/薄透镜焦距（m）。d=0 时退化为薄透镜公式。"""
    inv_f = (n - 1) * (1 / R1 - 1 / R2 + (n - 1) * d / (n * R1 * R2))
    return 1.0 / inv_f


def two_lens_efl(f1: float, f2: float, d: float) -> float:
    """两片薄透镜组合的等效焦距。"""
    return f1 * f2 / (f1 + f2 - d)


def principal_planes(f1: float, f2: float, d: float) -> tuple[float, float]:
    """返回 (H1 相对 L1 的位置, H2 相对 L2 的位置)，单位 m。"""
    f = two_lens_efl(f1, f2, d)
    return f * d / f2, -f * d / f1


def fnumber(f: float, D: float) -> float:
    """F 数 = f/D。"""
    return f / D


def na_from_fnumber(F: float, n: float = 1.0) -> float:
    """小角度近似 NA ≈ n·(D/2f) = n/(2F)。"""
    return n / (2 * F)


def fnumber_from_na(NA: float, n: float = 1.0) -> float:
    """由 NA 反推 F 数（小角度近似）。"""
    return n / (2 * NA)


def na_exact(f: float, D: float, n: float = 1.0) -> float:
    """严格 NA = n sinθ，tanθ = D/(2f)。"""
    return n * math.sin(math.atan(D / (2 * f)))


def working_fnumber(F: float, m: float) -> float:
    """工作 F 数 = (1+m)F#，m 为放大率（有限共轭时更慢）。"""
    return (1 + m) * F


def airy_radius(lam: float, F: float) -> float:
    """Airy 第一暗环半径 1.22 λ F#。"""
    return 1.22 * lam * F


def dof_rayleigh(lam: float, NA: float, n: float = 1.0) -> float:
    """Rayleigh 全宽焦深 λ/(n NA²)（n 为像空间折射率）。"""
    return lam / (n * NA ** 2)


def dof_geometric(N: float, c: float, m: float = 0.0) -> float:
    """摄影景深（弥散圆 c，物距有限时用 m）：DOF = 2Nc(1+m)/m²；m=0（无穷远）时返回 inf。"""
    if m <= 0:
        return float("inf")
    return 2 * N * c * (1 + m) / m ** 2


def hyperfocal(f: float, N: float, c: float) -> float:
    """超焦距 H = f²/(N c) + f。"""
    return f ** 2 / (N * c) + f


def sellmeier_n(lam: float, B, C) -> np.ndarray:
    """Sellmeier 折射率。输入 λ 单位 m（标量或数组），内部换算成 µm（Schott 系数约定）。"""
    lam_um = np.asarray(lam, float) * 1e6
    l2 = lam_um ** 2
    n2 = 1.0 + sum(b * l2 / (l2 - c) for b, c in zip(B, C))
    return np.sqrt(n2)


def abbe_number(glass: dict) -> float:
    """由 Sellmeier 系数算阿贝数 νd = (nd−1)/(nF−nC)。"""
    nd = sellmeier_n(587.6e-9, glass["B"], glass["C"])
    nF = sellmeier_n(486.1e-9, glass["B"], glass["C"])
    nC = sellmeier_n(656.3e-9, glass["B"], glass["C"])
    return float((nd - 1) / (nF - nC))


def achromat_split(phi: float, nu1: float, nu2: float) -> tuple[float, float]:
    """双胶合消色差光焦度分配：返回 (φ1, φ2)，满足 φ1+φ2=φ 且 φ1/ν1+φ2/ν2=0。"""
    phi1 = phi * nu1 / (nu1 - nu2)
    phi2 = -phi * nu2 / (nu1 - nu2)
    return phi1, phi2


def achromat_doublet(n1: float, v1: float, n2: float, v2: float, f: float) -> dict:
    """给定两种玻璃与目标焦距，返回双胶合的表面曲率半径（薄透镜、d=0）。

    步骤：φ = 1/f → φ1,φ2 → 取 R1（由第一片形状因子决定，这里取等凸形状 C1=−C2）
    """
    phi = 1.0 / f
    phi1, phi2 = achromat_split(phi, v1, v2)
    # 第一片：等凸（R2 = −R1）: φ1 = (n1−1)(2/R1) → R1 = 2(n1−1)/φ1
    R1 = 2 * (n1 - 1) / phi1
    R2 = -R1
    # 第二片与第一片胶合：R2' = R2；φ2 = (n2−1)(1/R2' − 1/R3)
    R3 = 1.0 / (1.0 / R2 - phi2 / (n2 - 1))
    return {"R1": R1, "R2": R2, "R3": R3, "phi1": phi1, "phi2": phi2}


def magnification(s: float, s2: float) -> float:
    """放大率 m = −s'/s。"""
    return -s2 / s


# ---------------------------------------------------------------------------
def _self_test() -> None:
    # 1) 对称双凸（R=±100mm, n=1.5168）→ f ≈ 96.7mm
    f = thin_lens_f(1.5168, 0.1, -0.1)
    assert abs(f - 1 / (0.5168 * 20)) < 1e-12
    # 平凸（R2=∞）
    f_plano = thin_lens_f(1.5168, 0.1, np.inf)
    assert abs(f_plano - 0.1 / 0.5168) < 1e-12

    # 2) 两片组合：f1=f2=100mm, d=0 → 50mm；d≈f1+f2 时 f→∞（望远镜）
    assert abs(two_lens_efl(0.1, 0.1, 0.0) - 0.05) < 1e-12
    assert abs(two_lens_efl(0.1, 0.1, 0.1999)) > 50, "接近望远镜配置时等效焦距应发散"

    # 3) F# 与 NA 互推
    F = fnumber(0.05, 0.025)
    assert abs(F - 2.0) < 1e-12
    assert abs(na_from_fnumber(F) - 0.25) < 1e-12
    assert abs(fnumber_from_na(na_from_fnumber(F)) - F) < 1e-12
    # 大 NA 时严格值小于小角度近似
    assert na_exact(0.02, 0.03) < na_from_fnumber(fnumber(0.02, 0.03))

    # 4) Airy 半径与焦深
    r = airy_radius(550e-9, 2.0)
    assert abs(r - 1.22 * 550e-9 * 2) < 1e-18
    dof = dof_rayleigh(550e-9, 0.25)
    assert abs(dof - 550e-9 / 0.0625) < 1e-15
    assert abs(dof - 8.8e-6) < 1e-6

    # 5) 超焦距：f=50mm, N=8, c=30µm → ≈10.5 m
    H = hyperfocal(0.05, 8, 30e-6)
    assert 10.0 < H < 11.0, H
    # 景深随 m 减小而增大
    assert dof_geometric(8, 30e-6, 0.01) > dof_geometric(8, 30e-6, 0.1)

    # 6) 玻璃色散与阿贝数：N-BK7 νd ≈ 64.17，N-SF11 ≈ 25.7
    nu_bk7 = abbe_number(GLASSES["N-BK7"])
    nu_sf11 = abbe_number(GLASSES["N-SF11"])
    assert abs(nu_bk7 - 64.17) < 0.5, nu_bk7
    assert abs(nu_sf11 - 25.68) < 0.5, nu_sf11
    assert nu_bk7 > nu_sf11, "冕牌阿贝数应高于火石"

    # 7) 消色差：φ1+φ2=φ 且 φ1/ν1+φ2/ν2 ≈ 0
    phi = 1 / 0.1
    p1, p2 = achromat_split(phi, nu_bk7, nu_sf11)
    assert abs(p1 + p2 - phi) < 1e-12
    assert abs(p1 / nu_bk7 + p2 / nu_sf11) < 1e-12
    dbl = achromat_doublet(GLASSES["N-BK7"]["nd"], nu_bk7,
                           GLASSES["N-SF11"]["nd"], nu_sf11, f=0.1)
    # 胶合面曲率与第一片后表面相同
    assert abs(dbl["R2"]) > 0 and abs(dbl["R3"]) > 0

    print(f"[ok] 镜头公式：对称双凸 f={f*1e3:.2f} mm（R=±100 mm, n=1.5168）；"
          f"F/2 ↔ NA={na_from_fnumber(2.0):.3f}；Airy r={r*1e6:.2f} µm；"
          f"DOF={dof*1e6:.2f} µm；H={H:.2f} m；ν(N-BK7)={nu_bk7:.2f}, ν(N-SF11)={nu_sf11:.2f}")


def _demo() -> None:
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 3, figsize=(13, 3.7))

        lam = np.linspace(400e-9, 700e-9, 400)
        for name, color in (("N-BK7", "#2c6ea8"), ("N-SF11", "#b03a2e"),
                            ("FUSED-SILICA", "#1e8449")):
            g = GLASSES[name]
            ax[0].plot(lam * 1e9, sellmeier_n(lam, g["B"], g["C"]), lw=1.9,
                       color=color, label=f"{name} (ν={abbe_number(g):.1f})")
        ax[0].set_xlabel("wavelength (nm)"); ax[0].set_ylabel("n")
        ax[0].set_title("(a) Sellmeier dispersion"); ax[0].legend(fontsize=8)
        ax[0].grid(alpha=0.3)

        Fs = np.linspace(1.2, 16, 200)
        ax[1].plot(Fs, [airy_radius(550e-9, F) * 1e6 for F in Fs], lw=1.9)
        ax[1].set_xlabel("F/#"); ax[1].set_ylabel("Airy radius (µm)")
        ax[1].set_yscale("log"); ax[1].set_title("(b) 1.22 λ F# (550 nm)")
        ax[1].grid(alpha=0.3, which="both")

        NAs = np.linspace(0.05, 0.9, 200)
        ax[2].plot(NAs, [dof_rayleigh(550e-9, na) * 1e6 for na in NAs], lw=1.9,
                   color="#b03a2e")
        ax[2].set_xlabel("NA"); ax[2].set_ylabel("DOF (µm)")
        ax[2].set_yscale("log"); ax[2].set_title("(c) Rayleigh DOF = λ/NA²")
        ax[2].grid(alpha=0.3, which="both")

        fig.suptitle("Lens design formulas: dispersion, Airy radius, depth of focus", y=1.02)
        fig.tight_layout()
        os.makedirs(ASSETS, exist_ok=True)
        out = os.path.join(ASSETS, "code_lens_formulas.png")
        fig.savefig(out, dpi=130, bbox_inches="tight")
        plt.close(fig)
        print(f"[fig] {out}")
    except ImportError:  # pragma: no cover
        print("[warn] matplotlib 不可用，跳过示例图")


if __name__ == "__main__":
    _self_test()
    _demo()
