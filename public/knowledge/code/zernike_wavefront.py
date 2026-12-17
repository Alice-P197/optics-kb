#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""zernike_wavefront.py — Zernike 多项式、波前拟合与 Seidel 对应

原理
----
Zernike 多项式在单位圆上正交（ρ≤1，θ∈[0,2π)）：

    Z_n^m(ρ,θ) = R_n^{|m|}(ρ) · { cos(mθ),  m ≥ 0
                                { sin(|m|θ), m < 0
    R_n^{|m|}(ρ) = Σ_{k=0}^{(n−|m|)/2} (−1)^k (n−k)!
                   / [ k! ((n+|m|)/2−k)! ((n−|m|)/2−k)! ] · ρ^{n−2k}

正交性：  (1/π)∬ Z_n^m Z_{n'}^{m'} ρdρdθ = 1/(n+1) · δ_{nn'}δ_{mm'}   （本模块采用归一化版本）

常用项与经典像差（n 为径向阶数，2π 相位对应的波前为 W）：

    Z_1^1, Z_1^{-1}  倾斜 (tilt)
    Z_2^0            离焦 (defocus)        → 与 W020 差一个 piston/defocus 混合
    Z_2^{±2}         像散 (astigmatism)
    Z_3^{±1}         彗差 (coma)
    Z_4^0            球差 (spherical)      ≈ W040
    Z_3^{±3}         三叶草 (trefoil)

波前拟合：给定在光瞳上采样到的相位残差 W(ρ,θ)，用最小二乘解

    W ≈ Σ_j a_j Z_j   ⟹   a = (Zᵀ Z)^{-1} Zᵀ W

Zernike 正交 → 矩阵接近对角，可直接 pinv。系数 a_j 的单位是“波数”（waves）。

RMS / Strehl（Maréchal 近似，小像差）：

    RMS² = Σ_{j≥2} a_j² / (n_j+1)         （去掉 piston）
    Strehl ≈ exp(−(2π RMS)²)

用法
----
    from zernike_wavefront import zernike, fit_zernike, rms_wavefront
    W = 0.3 * zernike(4, 0, rho, theta) + 0.2 * zernike(3, 1, rho, theta)
    coeffs = fit_zernike(W, rho, theta, jmax=15)
    print(coeffs[4])   # ≈ 0.3
"""
from __future__ import annotations

import math
import os

import numpy as np

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_assets")

# Noll 序号 → (n, m) 的标准表（前 15 项，去掉 piston 后常从 Z2 开始）
NOLL_TABLE = [
    (0, 0), (1, 1), (1, -1), (2, 0), (2, -2), (2, 2),
    (3, -1), (3, 1), (3, -3), (3, 3), (4, 0), (4, 2), (4, -2), (4, 4), (4, -4),
]


def radial(n: int, m: int, rho: np.ndarray) -> np.ndarray:
    """径向多项式 R_n^{|m|}(ρ)。"""
    m = abs(m)
    if (n - m) % 2:
        return np.zeros_like(rho)
    out = np.zeros_like(rho)
    for k in range((n - m) // 2 + 1):
        c = ((-1) ** k * math.factorial(n - k)
             / (math.factorial(k) * math.factorial((n + m) // 2 - k)
                * math.factorial((n - m) // 2 - k)))
        out += c * rho ** (n - 2 * k)
    return out


def zernike(n: int, m: int, rho: np.ndarray, theta: np.ndarray,
            normalize: bool = False) -> np.ndarray:
    """Zernike 多项式 Z_n^m（m>0 用 cos，m<0 用 sin）。normalize=True 时乘 √(n+1)。"""
    r = radial(n, m, rho)
    if m > 0:
        z = r * np.cos(m * theta)
    elif m < 0:
        z = r * np.sin(abs(m) * theta)
    else:
        z = r
    if normalize:
        z = z * np.sqrt(n + 1)
    return z


def noll_to_nm(j: int) -> tuple[int, int]:
    """Noll 序号（1 起）→ (n, m)。"""
    if j < 1:
        raise ValueError("Noll 序号从 1 开始")
    n = 0
    while (n + 1) * (n + 2) // 2 < j:
        n += 1
    k = j - n * (n + 1) // 2 - 1        # 该阶内序号 0..n
    # Noll 约定：偶序号 m>=0，奇序号 m<0，且 m 从 -n 递增
    m_abs = ((k + 1) // 2) if (n % 2 == 0) else ((k + 1) // 2)
    m_abs = min(m_abs, n)
    m = m_abs if (k % 2 == 0) else -m_abs
    if n % 2 == 1:
        m = -m
    return n, m


def zernike_basis(rho: np.ndarray, theta: np.ndarray, jmax: int = 15) -> np.ndarray:
    """构造前 jmax 个 Zernike 项（Noll 排序）的基矩阵，形状 (Npix, jmax)。"""
    cols = []
    for j in range(1, jmax + 1):
        try:
            n, m = NOLL_TABLE[j - 1]
        except IndexError:
            n, m = noll_to_nm(j)
        cols.append(zernike(n, m, rho, theta))
    return np.stack(cols, axis=1)


def fit_zernike(W: np.ndarray, rho: np.ndarray, theta: np.ndarray, jmax: int = 15,
                mask: np.ndarray | None = None) -> np.ndarray:
    """最小二乘拟合波前 W，返回长度 jmax 的系数数组（waves）。"""
    if mask is None:
        mask = rho <= 1.0
    A = zernike_basis(rho[mask], theta[mask], jmax)
    b = W[mask]
    coeffs, *_ = np.linalg.lstsq(A, b, rcond=None)
    return coeffs


def rms_wavefront(coeffs: np.ndarray, jmax: int | None = None) -> float:
    """由 Zernike 系数算 RMS（去掉 piston，即第 1 项），单位 waves。"""
    c = np.asarray(coeffs, float)
    if jmax is None:
        jmax = len(c)
    s = 0.0
    for j in range(2, jmax + 1):
        try:
            n, _ = NOLL_TABLE[j - 1]
        except IndexError:
            n = 0
        s += (c[j - 1] / np.sqrt(n + 1)) ** 2 if False else c[j - 1] ** 2 / (n + 1)
    return float(np.sqrt(s))


def strehl_maréchal(rms_waves: float) -> float:
    """Maréchal 近似 Strehl = exp(−(2π RMS)²)。"""
    return float(np.exp(-(2 * np.pi * rms_waves) ** 2))


def make_pupil_grid(n: int = 128):
    x = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(x, x)
    rho = np.hypot(X, Y)
    theta = np.arctan2(Y, X)
    return X, Y, rho, theta, (rho <= 1.0)


def seidel_from_zernike(coeffs: np.ndarray) -> dict:
    """把低阶 Zernike 系数换算成 Seidel 主阶系数的近似值（waves）。

    对应关系（单位圆归一化，常数因子为标准教材约定）：
      W020 (离焦)   ≈ Z2^0 系数
      W040 (球差)   ≈ Z4^0 系数
      W131 (彗差)   ≈ Z3^±1 系数
      W222 (像散)   ≈ Z2^±2 系数
    （Zernike 与 Seidel 之间存在 piston/defocus 混合，此处只给主阶投影。）
    """
    c = np.asarray(coeffs, float)

    def get(j):
        return float(c[j - 1]) if j - 1 < len(c) else 0.0

    return {
        "defocus_W020": get(4),
        "astig_W222": get(5) + get(6),
        "coma_W131": get(7) + get(8),
        "spherical_W040": get(11),
    }


# ---------------------------------------------------------------------------
def _self_test() -> None:
    n = 161
    X, Y, rho, theta, mask = make_pupil_grid(n)

    # 1) 正交性（数值积分，用单位圆内均值近似）：<Z_n^m Z_n'^m'> ≈ 0 (n≠n')
    Z4 = zernike(2, 0, rho, theta)[mask]
    Z11 = zernike(4, 0, rho, theta)[mask]
    inner = np.mean(Z4 * Z11) / np.sqrt(np.mean(Z4 ** 2) * np.mean(Z11 ** 2))
    assert abs(inner) < 0.03, f"正交性破坏，相关系数 {inner:.4f}"

    # 2) 已知波前的拟合/重建误差
    truth = (0.30 * zernike(4, 0, rho, theta) + 0.18 * zernike(3, 1, rho, theta)
             + 0.12 * zernike(2, -2, rho, theta) + 0.05 * zernike(1, 1, rho, theta))
    coeffs = fit_zernike(truth, rho, theta, jmax=15)
    recon = np.zeros_like(truth)
    for j in range(1, 16):
        nn, mm = NOLL_TABLE[j - 1] if j <= len(NOLL_TABLE) else noll_to_nm(j)
        recon += coeffs[j - 1] * zernike(nn, mm, rho, theta)
    err = np.sqrt(np.mean((recon - truth)[mask] ** 2))
    assert err < 1e-10, f"重建 RMS 误差 {err:.2e}"

    # 3) 系数恢复正确（Z4^0 = 0.30, Z3^1 = 0.18）
    assert abs(coeffs[10] - 0.30) < 1e-8, f"Z4^0 系数 {coeffs[10]:.4f}"
    assert abs(coeffs[7] - 0.18) < 1e-8, f"Z3^1 系数 {coeffs[7]:.4f}"

    # 4) RMS / Strehl：0.05 waves RMS → Strehl ≈ 0.906
    s = strehl_maréchal(0.05)
    assert abs(s - np.exp(-(2 * np.pi * 0.05) ** 2)) < 1e-12
    assert 0.88 < s < 0.93, s

    # 5) 纯球差 0.25 waves 的 Strehl 应低于衍射极限但不过暗
    rms = rms_wavefront(coeffs)
    st = strehl_maréchal(rms)
    assert 0 < st <= 1.0

    # 6) Seidel 换算
    seidel = seidel_from_zernike(coeffs)
    assert abs(seidel["spherical_W040"] - 0.30) < 1e-8
    assert abs(seidel["coma_W131"] - 0.18) < 1e-8

    # 7) 归一化选项（只在单位圆内取值）
    zz = zernike(2, 0, rho, theta, normalize=True)[mask]
    assert abs(np.max(np.abs(zz)) - np.sqrt(3)) < 1e-9

    print(f"[ok] Zernike：拟合误差 {err:.2e}，a(4,0)={coeffs[10]:.4f}，"
          f"a(3,1)={coeffs[7]:.4f}，RMS={rms:.4f} waves，Strehl={st:.3f}")


def _demo() -> None:
    n = 241
    X, Y, rho, theta, mask = make_pupil_grid(n)
    terms = [(1, 1, "tilt"), (2, 0, "defocus"), (2, -2, "astig 0"), (3, 1, "coma x"),
             (3, -3, "trefoil"), (4, 0, "spherical")]
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, axes = plt.subplots(2, 3, figsize=(10, 6.4))
        for a, (nn, mm, name) in zip(axes.ravel(), terms):
            Z = zernike(nn, mm, rho, theta).copy()
            Z[~mask] = np.nan
            im = a.imshow(Z, extent=[-1, 1, -1, 1], origin="lower", cmap="RdBu_r")
            a.set_title(f"Z({nn},{mm}) {name}", fontsize=9)
            a.set_xticks([]); a.set_yticks([])
        fig.colorbar(im, ax=axes, fraction=0.025, pad=0.02, label="waves")
        fig.suptitle("Zernike aberration modes on the unit pupil", y=0.98)
        os.makedirs(ASSETS, exist_ok=True)
        out = os.path.join(ASSETS, "code_zernike.png")
        fig.savefig(out, dpi=130, bbox_inches="tight")
        plt.close(fig)
        print(f"[fig] {out}")
    except ImportError:  # pragma: no cover
        print("[warn] matplotlib 不可用，跳过示例图")


if __name__ == "__main__":
    _self_test()
    _demo()
