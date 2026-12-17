#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""fresnel_propagation.py — 菲涅尔（近场）与夫琅禾费（远场）传播

原理
----
标量衍射的菲涅尔近似（傍轴，二次相位近似）：

    U(x', y'; z) = e^{ikz} / (iλz) · e^{i k (x'²+y'²)/(2z)}
                   · ∬ U(x, y; 0) e^{i k (x²+y²)/(2z)} e^{-i 2π (xx'+yy')/(λz)} dx dy

用 FFT 实现时常用“单步菲涅尔”（卷积形式）或“双 FFT 菲涅尔”（TF 形式）：

    H_F(fx, fy) = exp(i k z) exp(−i π λ z (fx² + fy²))      # 菲涅尔传递函数
    U(z) = IFFT{ FFT{U0} · H_F }

夫琅禾费（远场）近似在 z ≫ D²/λ 时成立：

    U(x', y') ∝ FFT{ U0 }(fx = x'/(λz), fy = y'/(λz))
    采样关系：x' = m λ z / (N dx)，即远场每像素对应 λz/(N dx)

与角谱法的关系
--------------
菲涅尔 TF 是角谱 TF 的二项展开 sqrt(k0²−k⊥²) ≈ k0 − k⊥²/(2k0)，
因此只在“小角度”成立。量化判据：λ z /(N dx²) ≪ 1 时两者一致。
"""
from __future__ import annotations

import os

import numpy as np

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_assets")


# ---------------------------------------------------------------------------
def fresnel_propagate(field: np.ndarray, z: float, lam: float, dx: float) -> np.ndarray:
    """菲涅尔传递函数法（一次 FFT/IFFT）。场以中心为原点。"""
    field = np.asarray(field)
    n = field.shape[0]
    k = 2 * np.pi / lam
    fx = np.fft.fftshift(np.fft.fftfreq(n, d=dx))
    FX, FY = np.meshgrid(fx, fx)
    H = np.exp(1j * k * z) * np.exp(-1j * np.pi * lam * z * (FX ** 2 + FY ** 2))
    F = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(field)))
    return np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(F * H)))


def fraunhofer_propagate(field: np.ndarray, z: float, lam: float, dx: float):
    """夫琅禾费传播，返回 (U_far, dx_far)。远场坐标为 x' = m λ z/(N dx)。"""
    field = np.asarray(field)
    n = field.shape[0]
    k = 2 * np.pi / lam
    U = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(field))) / n
    # 前因子：e^{ikz}/(iλz) e^{ik(x'²+y'²)/2z} 在强度上只差常数，这里保留相位
    x = (np.arange(n) - n / 2) * (lam * z / (n * dx))
    X, Y = np.meshgrid(x, x)
    U = U * np.exp(1j * k * (X ** 2 + Y ** 2) / (2 * z)) * (dx * dx / (1j * lam * z)) * n
    return U, lam * z / (n * dx)


def fresnel_number(a: float, z: float, lam: float) -> float:
    """菲涅尔数 N_F = a²/(λz)，a 为特征尺寸（如孔径半径）。N_F≫1 近场，N_F≪1 远场。"""
    return a ** 2 / (lam * z)


def is_far_field(a: float, z: float, lam: float, ratio: float = 0.1) -> bool:
    """远场判据：N_F < ratio（常用 ratio=0.1，或 z > 10 a²/λ）。"""
    return fresnel_number(a, z, lam) < ratio


def circ_aperture_field(n: int, dx: float, radius: float) -> np.ndarray:
    x = (np.arange(n) - n / 2) * dx
    X, Y = np.meshgrid(x, x)
    return ((X ** 2 + Y ** 2) <= radius ** 2).astype(float)


# ---------------------------------------------------------------------------
def _self_test() -> None:
    lam = 632.8e-9
    n = 512
    a = 0.5e-3                   # 孔径半径 0.5 mm
    dx = 2 * a / (n * 0.25)      # 让孔占据窗口一半

    # 1) 圆孔远场：夫琅禾费图样，第一暗环满足 J1 零点
    U0 = circ_aperture_field(n, dx, a)
    z_far = 20 * a ** 2 / lam
    assert is_far_field(a, z_far, lam)
    Uf, dxf = fraunhofer_propagate(U0, z_far, lam, dx)
    I = np.abs(Uf) ** 2
    I /= I.max()
    # 沿中心行找第一暗环位置（首次跌破峰值 1% 处），与 Airy 半径 1.22λz/D 比较
    row = I[n // 2, n // 2:]
    idx_min = int(np.argmax(row < 0.01))
    r_meas = idx_min * dxf
    r_theory = 1.22 * z_far * lam / (2 * a)
    assert abs(r_meas - r_theory) / r_theory < 0.10, \
        f"Airy 半径 {r_meas*1e3:.3f}mm vs 理论 {r_theory*1e3:.3f}mm"

    # 2) 近场与角谱一致（小菲涅尔数情形）
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from angular_spectrum import propagate_angular_spectrum
    z_near = 0.02
    uf = fresnel_propagate(U0, z_near, lam, dx)
    ua = propagate_angular_spectrum(U0, z_near, lam, dx)
    corr = abs(np.vdot(ua, uf)) / (np.linalg.norm(ua) * np.linalg.norm(uf))
    assert corr > 0.995, f"菲涅尔与角谱相关性 {corr:.4f} 过低"

    # 3) 能量守恒
    assert abs(np.sum(np.abs(uf) ** 2) - np.sum(np.abs(U0) ** 2)) / np.sum(np.abs(U0) ** 2) < 1e-8

    # 4) 菲涅尔数单调性
    assert fresnel_number(a, z_near, lam) > fresnel_number(a, z_far, lam)

    print(f"[ok] 菲涅尔/夫琅禾费：Airy 半径 {r_meas*1e3:.3f} mm "
          f"(理论 {r_theory*1e3:.3f} mm)，与角谱相关性 {corr:.5f}, "
          f"N_F(z_far)={fresnel_number(a, z_far, lam):.3f}")


def _demo() -> None:
    lam = 532e-9
    n = 512
    a = 0.5e-3
    dx = 2 * a / (n * 0.25)
    U0 = circ_aperture_field(n, dx, a)
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 3, figsize=(12, 3.4))
        for i, z in enumerate([0.05, 0.5, 5.0]):
            U = fresnel_propagate(U0, z, lam, dx)
            ax[i].imshow(np.abs(U) ** 2, cmap="inferno")
            ax[i].set_title(f"z = {z} m,  N_F = {fresnel_number(a, z, lam):.2f}")
            ax[i].set_xticks([]); ax[i].set_yticks([])
        fig.suptitle("Fresnel propagation of a circular aperture: near field (rings) -> far field")
        fig.tight_layout()
        os.makedirs(ASSETS, exist_ok=True)
        out = os.path.join(ASSETS, "code_fresnel.png")
        fig.savefig(out, dpi=130, bbox_inches="tight")
        plt.close(fig)
        print(f"[fig] {out}")
    except ImportError:  # pragma: no cover
        print("[warn] matplotlib 不可用，跳过示例图")


if __name__ == "__main__":
    _self_test()
    _demo()
