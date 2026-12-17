#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""angular_spectrum.py — 角谱法（平面波展开）传播

原理
----
任意单色场可写成平面波叠加：

    U(x, y, z) = ∬ A(kx, ky) exp[i(kx x + ky y + kz z)] dkx dky,
    kz = sqrt(k0² − kx² − ky²),  k0 = 2π/λ
    A(kx, ky) = FFT{ U(x, y, 0) }

自由空间传播 z 的传递函数（TF）：

    H(kx, ky; z) = exp[i kz z] = exp[ i z sqrt(k0² − kx² − ky²) ]

对 kx²+ky² > k0² 的分量，kz 为虚数，H 变成 exp(−|kz| z)：衰逝波，实现时通常直接
置零（远离界面时它们不传播能量，但丢掉它们会引入误差，故可用带宽限制法保留）。

数值要点（本模块 check_sampling 会检查）
---------------------------------------
1. 采样必须满足 k_max = π/dx ≥ k0（否则传播波被截断）：
       dx ≤ λ/2            （Nyquist，对传播场够用）
2. 传递函数的相位每格变化不能超过 π，否则出现混叠：
       z_max ≈ N dx² / λ   （无相位混叠的最大传播距离）
   或写法等价：λ z / (N dx²) ≤ 1/N 需要 |∂φ/∂kx| Δkx < π。
3. 循环卷积（FFT）假设周期边界，会造成“包裹回绕”误差；目标光斑靠近窗口边缘时
   需要补零（见 fourier_optics_4f.py 的 pad 处理）。

用法
----
    from angular_spectrum import propagate_angular_spectrum, check_sampling
    U_out = propagate_angular_spectrum(U_in, z=0.01, lam=532e-9, dx=2e-6)
    info = check_sampling(n=512, dx=2e-6, lam=532e-9)
"""
from __future__ import annotations

import os

import numpy as np

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_assets")


# ---------------------------------------------------------------------------
def _tf_angular_spectrum(n: int, dx: float, lam: float, z: float,
                         evanescent: str = "zero") -> np.ndarray:
    """角谱传递函数 H(kx,ky;z)。

    evanescent: 'zero' 直接置零；'band' 保留指数衰减（可能在数值上溢出，需小心）。
    """
    k0 = 2 * np.pi / lam
    fx = np.fft.fftshift(np.fft.fftfreq(n, d=dx))
    FX, FY = np.meshgrid(fx, fx)
    arg = k0 ** 2 - (2 * np.pi * FX) ** 2 - (2 * np.pi * FY) ** 2
    kz = np.sqrt(np.abs(arg)) + 0j
    prop = arg >= 0
    H = np.zeros((n, n), complex)
    H[prop] = np.exp(1j * kz[prop] * z)
    if evanescent == "band":
        kz_ev = 1j * np.sqrt(-arg[~prop])
        H[~prop] = np.exp(1j * kz_ev * z)
    return H


def propagate_angular_spectrum(field: np.ndarray, z: float, lam: float, dx: float,
                               evanescent: str = "zero") -> np.ndarray:
    """用角谱法把复场 `field` 传播距离 `z`（米）。场以中心为原点（与 fftshift 约定一致）。

    返回值与输入同形状，能量（传播波部分）守恒。
    """
    field = np.asarray(field)
    n = field.shape[0]
    if field.shape[0] != field.shape[1]:
        raise ValueError("field 必须是方阵")
    H = _tf_angular_spectrum(n, dx, lam, z, evanescent)
    F = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(field)))
    return np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(F * H)))


def check_sampling(n: int, dx: float, lam: float, z: float | None = None) -> dict:
    """检查角谱法的采样条件，返回诊断字典。

    返回键：
      k_nyquist_over_k0 : π/dx / k0，<1 表示传播波被截断
      z_max_no_alias    : 无相位混叠最大传播距离 (m)
      ok                : 是否满足 dx <= λ/2 与（若给 z）z <= z_max
    """
    k0 = 2 * np.pi / lam
    k_ny = np.pi / dx
    z_max = n * dx ** 2 / lam
    ok_dx = dx <= lam / 2.0
    ok_z = True if z is None else abs(z) <= z_max
    return {
        "k_nyquist_over_k0": k_ny / k0,
        "dx_over_lambda": dx / lam,
        "z_max_no_alias": z_max,
        "ok_dx": ok_dx,
        "ok_z": ok_z,
        "ok": bool(ok_dx and ok_z and k_ny >= k0),
        "n": n, "dx": dx, "lam": lam, "z": z,
    }


def gaussian_field(n: int, dx: float, w0: float, lam: float = 532e-9,
                   l: int = 0, p: int = 0) -> tuple[np.ndarray, float]:
    """生成高斯/拉盖尔-高斯初始场，返回 (field, w0)。w0 为束腰半径（m）。"""
    x = (np.arange(n) - n / 2) * dx
    X, Y = np.meshgrid(x, x)
    r = np.hypot(X, Y)
    phi = np.arctan2(Y, X)
    from scipy.special import eval_genlaguerre
    u = ((np.sqrt(2) * r / w0) ** abs(l) * np.exp(-r ** 2 / w0 ** 2)
         * eval_genlaguerre(p, abs(l), 2 * r ** 2 / w0 ** 2))
    return u * np.exp(1j * l * phi), w0


def beam_radius_intensity(I: np.ndarray, dx: float) -> float:
    """由二阶矩求 1/e² 束腰半径：w = sqrt(2⟨r²⟩)。

    对 I ∝ exp(−2r²/w²) 有 ⟨x²⟩=w²/4、⟨y²⟩=w²/4，故 2⟨r²⟩ = w²，
    这里直接取 sqrt(2⟨r²⟩) 得到 w（而非 ISO 的 dσ = 2√2σ = 2w 习惯，注意换算）。
    """
    n = I.shape[0]
    x = (np.arange(n) - n / 2) * dx
    X, Y = np.meshgrid(x, x)
    p = I / I.sum()
    return float(np.sqrt(2 * np.sum((X ** 2 + Y ** 2) * p)))


# ---------------------------------------------------------------------------
def _self_test() -> None:
    lam = 632.8e-9
    n = 256
    # 1) 采样诊断：dx=5λ 时必然采样不足；dx=λ/4 时满足 Nyquist 并覆盖全部传播波
    assert check_sampling(n, 5 * lam, lam)["ok_dx"] is False, "dx=5λ 应被判为采样不足"
    good = check_sampling(n, lam / 4, lam)
    assert good["ok_dx"] is True and good["k_nyquist_over_k0"] > 1.0
    # 2) 传递函数的模恒为 1（传播波部分）
    H = _tf_angular_spectrum(n, lam / 4, lam, 1e-3)
    mods = np.abs(H[np.abs(H) > 0])
    assert np.allclose(mods, 1.0, atol=1e-12), "传播波传递函数必须么模"

    # 3) 用 λ/4 采样做物理检查（该采样下所有传播波都被覆盖）
    n2 = 1024
    dx = lam / 4                      # 158.2 nm
    z_max = n2 * dx ** 2 / lam
    w0 = 4 * lam                      # 傍轴极限附近，保证 z_R < z_max
    u0, _ = gaussian_field(n2, dx, w0=w0, lam=lam)

    # 能量守恒（Parseval）
    u1 = propagate_angular_spectrum(u0, 1e-4, lam, dx)
    e0, e1 = np.sum(np.abs(u0) ** 2), np.sum(np.abs(u1) ** 2)
    assert abs(e1 - e0) / e0 < 1e-6, f"能量不守恒 {e0:.6e} -> {e1:.6e}"

    # 往返传播恢复原场
    u2 = propagate_angular_spectrum(u1, -1e-4, lam, dx)
    err = np.linalg.norm(u2 - u0) / np.linalg.norm(u0)
    assert err < 1e-10, f"往返误差 {err:.2e}"

    # 高斯光束衍射：w(z) = w0 sqrt(1+(z/zR)²)，zR = π w0²/λ
    zR = np.pi * w0 ** 2 / lam
    z = zR
    assert z < z_max, "测试距离应小于无混叠上限"
    uz = propagate_angular_spectrum(u0, z, lam, dx)
    wz = beam_radius_intensity(np.abs(uz) ** 2, dx)
    w_expect = w0 * np.sqrt(1 + (z / zR) ** 2)
    assert abs(wz - w_expect) / w_expect < 0.05, f"束宽 {wz*1e6:.2f}µm vs 理论 {w_expect*1e6:.2f}µm"

    print(f"[ok] 角谱：能量守恒 {e1/e0:.8f}，往返误差 {err:.1e}，"
          f"w(z)={wz*1e6:.1f}µm (理论 {w_expect*1e6:.1f}µm)")
    print(f"     采样：dx=5λ → ok_dx={check_sampling(n, 5*lam, lam)['ok_dx']}；"
          f"dx=λ/4 → k_Ny/k0={good['k_nyquist_over_k0']:.2f}, z_max={good['z_max_no_alias']*1e6:.0f} um")


def _demo() -> None:
    # 选取参数使 8 z_R 仍落在“传递函数无相位混叠”的距离内：
    #   z_max = N dx²/λ，z_R = π w0²/λ  =>  w0/dx <= sqrt(N/(8π))
    n, dx, lam = 1024, 2e-6, 633e-9
    w0 = 12.8e-6
    zR = np.pi * w0 ** 2 / lam
    z_max = n * dx ** 2 / lam
    u0, _ = gaussian_field(n, dx, w0=w0, lam=lam)
    zs = np.array([0, 1, 2, 4, 8]) * zR
    assert zs.max() <= z_max * 1.02, f"演示距离 {zs.max()*1e3:.2f} mm 超过 z_max {z_max*1e3:.2f} mm"
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, len(zs), figsize=(13, 2.9))
        for a, z in zip(ax, zs):
            u = propagate_angular_spectrum(u0, z, lam, dx)
            half = slice(n // 2 - 120, n // 2 + 120)
            a.imshow(np.abs(u[half, half]) ** 2, cmap="inferno")
            a.set_title(f"z={z/zR:.0f} zR = {z*1e3:.2f} mm", fontsize=9)
            a.set_xticks([]); a.set_yticks([])
        fig.suptitle("angular spectrum: Gaussian beam (w0=12.8 um, 633 nm) at 0,1,2,4,8 z_R")
        fig.tight_layout()
        os.makedirs(ASSETS, exist_ok=True)
        out = os.path.join(ASSETS, "code_angular_spectrum.png")
        fig.savefig(out, dpi=130, bbox_inches="tight")
        plt.close(fig)
        print(f"[fig] {out}")
    except ImportError:  # pragma: no cover
        print("[warn] matplotlib 不可用，跳过示例图")


if __name__ == "__main__":
    _self_test()
    _demo()
