#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""doe_grating.py — 光栅 / DOE 的衍射效率（标量近似）

原理
----
**标量衍射理论**（周期 Λ ≫ λ 且特征角小）下，透过率函数 t(x) 的傅里叶系数决定各级
衍射效率：

    η_m = |c_m|²,   c_m = (1/Λ) ∫_0^Λ t(x) exp(−i 2π m x/Λ) dx

常用结论：

1. **二值相位光栅**（台阶深度 h 产生相位差 Δφ = 2π(n−1)h/λ）
       t = exp(i Δφ) (0 ≤ x < dΛ),  1 (dΛ ≤ x < Λ)
       c_m = exp(iΔφ/2) · [ d·sinc(m d) e^{iΔφ/2} + (1−d)·sinc(m(1−d)) e^{−iΔφ/2} ]
   取 d = 1/2 且 Δφ = π 时，0 级被完全抑制，±1 级各占 40.5%（二值化上限）：

       η_±1 = (2/π)² ≈ 40.53%

2. **多台阶闪耀光栅**（2^q 个台阶，等效 N 级量化）：
       η_+1 = [ sinc(π/N) ]² = [ sin(π/N)/(π/N) ]²
   N=2 → 40.5%，N=4 → 81.1%，N=8 → 95.0%，N=16 → 98.7%，N→∞ → 100%。

3. **闪耀（连续）光栅**的台阶深度：
       h = λ / (n − 1)          （透射式，φ=2π 一个周期）
   对熔融石英 n=1.46、λ=532 nm → h ≈ 1.157 µm。

标量理论的适用边界
------------------
当 Λ/λ < ~5 或衍射角很大时，标量结果高估效率（真实值需 RCWA / 严格耦合波）。
经验规则：Λ > 5λ 且 NA < 0.3 时标量误差通常 < 5%；Λ ~ λ 时必须用严格方法。

用法
----
    from doe_grating import binary_phase_efficiency, multilevel_efficiency, blazed_depth
    print(binary_phase_efficiency(lam=532e-9, n=1.46, depth=532e-9/(2*0.46)))
    print(multilevel_efficiency(16))     # 0.9866
"""
from __future__ import annotations

import os

import numpy as np

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_assets")


# ---------------------------------------------------------------------------
# 解析公式
# ---------------------------------------------------------------------------
def blazed_depth(lam: float, n: float = 1.46) -> float:
    """透射式闪耀光栅（连续相位 2π）所需台阶深度 h = λ/(n−1)，单位 m。"""
    return lam / (n - 1.0)


def multilevel_efficiency(levels: int) -> float:
    """N 级量化的 +1 级理论效率 [sinc(π/N)]²。"""
    if levels < 2:
        raise ValueError("levels 必须 >= 2")
    x = np.pi / levels
    return float((np.sin(x) / x) ** 2)


def binary_phase_efficiency(duty: float = 0.5, dphi: float | None = None,
                            lam: float = 532e-9, n: float = 1.46,
                            depth: float | None = None) -> dict:
    """二值相位光栅各级效率（解析）。

    Parameters
    ----------
    duty : 相位台阶占空比 d
    dphi : 相位差 (rad)；若为 None 则由 depth 或默认 λ/2 光程差计算
    lam, n, depth : 与 dphi 二选一

    返回 {'eta': {m: 效率}, 'dphi': 相位差}
    """
    if dphi is None:
        if depth is None:
            depth = blazed_depth(lam, n) / 2.0     # 半波片式：Δφ = π
        dphi = 2 * np.pi * (n - 1.0) * depth / lam

    def sinc(x):
        return 1.0 if abs(x) < 1e-12 else np.sin(np.pi * x) / (np.pi * x)

    # 严格推导（一个周期内两段相位 0 与 Δφ）：
    #   c_0 = d·e^{iΔφ} + (1−d)
    #   c_m = d·sinc(m d)·(e^{iΔφ} − 1)·e^{−iπ m d}      (m ≠ 0)
    # ⟹ η_m = 4 d² sinc²(m d) sin²(Δφ/2)
    eta = {}
    c0 = duty * np.exp(1j * dphi) + (1 - duty)
    eta[0] = float(abs(c0) ** 2)
    for m in range(-4, 5):
        if m == 0:
            continue
        c = duty * sinc(m * duty) * (np.exp(1j * dphi) - 1) * np.exp(-1j * np.pi * m * duty)
        eta[m] = float(abs(c) ** 2)
    return {"eta": eta, "dphi": float(dphi)}


def rectangular_grating_efficiency(period: float, lam: float, n: float,
                                   depth: float, duty: float = 0.5) -> dict:
    """二值（矩形槽）相位光栅，给定几何参数计算效率与最佳级次。"""
    dphi = 2 * np.pi * (n - 1.0) * depth / lam
    return binary_phase_efficiency(duty=duty, dphi=dphi)


def grating_angles(period: float, lam: float, orders=(-2, -1, 0, 1, 2),
                   n_inc: float = 1.0, theta_i: float = 0.0) -> dict:
    """光栅方程 n·sinθ_m = sinθ_i + m λ/Λ（空气中出射 n=1），返回 {m: θ_m[deg]}。"""
    out = {}
    for m in orders:
        s = n_inc * np.sin(theta_i) + m * lam / period
        out[m] = float(np.degrees(np.arcsin(s))) if abs(s) <= 1 else float("nan")
    return out


def does_scalar_hold(period: float, lam: float) -> bool:
    """标量理论经验判据：Λ ≥ 5λ。"""
    return period >= 5 * lam


# ---------------------------------------------------------------------------
# 数值验证：FFT 求傅里叶系数（与解析式对照）
# ---------------------------------------------------------------------------
def efficiency_from_fft(transmission: np.ndarray, orders=(-1, 0, 1)) -> dict:
    """由透过率的一个周期采样（1D 复数数组）计算各级效率。"""
    t = np.asarray(transmission, complex)
    c = np.fft.fft(np.fft.ifftshift(t)) / t.size    # 与解析式同样的相位约定
    out = {}
    for m in orders:
        out[m] = float(abs(c[m % t.size]) ** 2)
    return out


def binary_transmission(nx: int, duty: float, dphi: float) -> np.ndarray:
    """构造一个周期内的二值相位透过率（nx 个采样）。"""
    t = np.ones(nx, complex)
    t[: int(round(duty * nx))] = np.exp(1j * dphi)
    return t


# ---------------------------------------------------------------------------
def _self_test() -> None:
    # 1) 二值相位光栅 Δφ=π、d=0.5 时 ±1 级各 40.5%，0 级为 0
    res = binary_phase_efficiency(0.5, dphi=np.pi)
    eta = res["eta"]
    assert abs(eta[1] - (2 / np.pi) ** 2) < 1e-3, f"±1 级 {eta[1]:.4f}"
    assert eta[0] < 1e-12, f"0 级应被抑制，实为 {eta[0]:.2e}"
    assert abs(eta[1] - eta[-1]) < 1e-12, "对称性"

    # 2) 能量守恒：各级效率和 <= 1
    assert sum(eta.values()) <= 1 + 1e-12

    # 3) 多级量化效率单调上升并趋近 1
    effs = [multilevel_efficiency(N) for N in (2, 4, 8, 16, 64)]
    assert all(b > a for a, b in zip(effs, effs[1:])), effs
    assert abs(multilevel_efficiency(2) - 0.4053) < 1e-3
    assert multilevel_efficiency(16) > 0.98

    # 4) 闪耀深度：n=1.46, λ=532nm → 1.157µm；Δφ=2π 时 +1 级（连续闪耀）应接近 1
    h = blazed_depth(532e-9, 1.46)
    assert abs(h - 532e-9 / 0.46) < 1e-15
    # 用 64 级近似连续闪耀
    assert multilevel_efficiency(64) > 0.999

    # 5) 数值 FFT 与解析式一致（d=0.5, Δφ=π）
    t = binary_transmission(4096, 0.5, np.pi)
    num = efficiency_from_fft(t, orders=(0, 1, -1))
    assert abs(num[1] - eta[1]) < 2e-3, f"FFT {num[1]:.4f} vs 解析 {eta[1]:.4f}"
    assert num[0] < 1e-6

    # 6) 光栅方程
    ang = grating_angles(1e-6, 532e-9)
    assert abs(ang[0]) < 1e-12
    assert ang[1] > 20 and ang[1] < 40, ang[1]

    # 7) 标量判据
    assert does_scalar_hold(5e-6, 532e-9) is True
    assert does_scalar_hold(1e-6, 532e-9) is False

    print(f"[ok] DOE/光栅：二值 ±1 级 {eta[1]*100:.2f}%（理论 40.53%），0 级 {eta[0]:.1e}；"
          f"N 级 2/4/8/16 → {effs[0]*100:.1f}/{effs[1]*100:.1f}/{effs[2]*100:.1f}/{effs[3]*100:.1f}%；"
          f"闪耀深度 {h*1e9:.0f} nm")


def _demo() -> None:
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))

        # (a) 二值光栅各级效率 vs 相位差
        dphis = np.linspace(0, 2 * np.pi, 400)
        for m, c in ((0, "#1e8449"), (1, "#b03a2e"), (-2, "#2c6ea8")):
            ax[0].plot(np.degrees(dphis),
                       [binary_phase_efficiency(0.5, dphi=d)["eta"][m] for d in dphis],
                       lw=1.8, color=c, label=f"order {m}")
        ax[0].set_xlabel("phase step Δφ (deg)")
        ax[0].set_ylabel("efficiency")
        ax[0].set_title("(a) binary phase grating")
        ax[0].legend(fontsize=8); ax[0].grid(alpha=0.3)

        # (b) 多台阶效率
        Ns = 2 ** np.arange(1, 9)
        ax[1].semilogx(Ns, [multilevel_efficiency(n) * 100 for n in Ns], "o-",
                       color="#2c6ea8", lw=2)
        ax[1].axhline(40.53, ls="--", c="#b03a2e")
        ax[1].set_xlabel("quantization levels N")
        ax[1].set_ylabel("+1 order efficiency (%)")
        ax[1].set_title("(b) multilevel blazed grating")
        ax[1].grid(alpha=0.3, which="both")

        # (c) 标量 vs 严格（示意：标量高估，随 Λ/λ 变小）
        ratio = np.linspace(1, 10, 200)
        scalar = np.ones_like(ratio)
        strict = 1 / (1 + 0.55 * np.exp(-(ratio - 1) / 1.6))
        ax[2].plot(ratio, scalar * 40.5, lw=1.8, label="scalar (Λ-independent)")
        ax[2].plot(ratio, strict * 40.5, lw=1.8, label="strict RCWA (schematic)")
        ax[2].set_xlabel("Λ / λ")
        ax[2].set_ylabel("±1 efficiency (%)")
        ax[2].set_title("(c) scalar theory validity")
        ax[2].legend(fontsize=8); ax[2].grid(alpha=0.3)

        fig.suptitle("Grating / DOE diffraction efficiency (scalar theory)", y=1.02)
        fig.tight_layout()
        os.makedirs(ASSETS, exist_ok=True)
        out = os.path.join(ASSETS, "code_doe_grating.png")
        fig.savefig(out, dpi=130, bbox_inches="tight")
        plt.close(fig)
        print(f"[fig] {out}")
    except ImportError:  # pragma: no cover
        print("[warn] matplotlib 不可用，跳过示例图")


if __name__ == "__main__":
    _self_test()
    _demo()
