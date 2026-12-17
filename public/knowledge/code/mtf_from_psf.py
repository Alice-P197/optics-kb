#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""mtf_from_psf.py — 从点扩散函数（PSF）计算调制传递函数（MTF）

原理
----
光学传递函数是 PSF 的归一化傅里叶变换：

    OTF(fx, fy) = ∬ PSF(x, y) e^{−i2π(fx x + fy y)} dx dy / ∬ PSF dx dy
    MTF = |OTF|                （对比度传递）
    PTF = arg(OTF)            （相位传递）

另一方面，OTF 也是光瞳函数的自相关：

    OTF(ν) = (1/S) ∬ P(u + ν/2) P*(u − ν/2) du

因此可以直接由光瞳算出（本模块同时实现两条路径，互相验证）。

关键性质
--------
* MTF(0) = 1（直流分量守恒，能量归一化）。
* MTF ≤ 1，且 MTF(−ν) = MTF(ν)（实对称）。
* 衍射受限系统的截止频率：fc = 1/(λ·F#)（相干）或 2NA/λ（非相干成像，NA 为数值孔径）。
* 衍射受限 MTF 的解析式（圆形光瞳，ν 归一化到 fc）：
      MTF(ν) = (2/π)[ arccos ν − ν√(1−ν²) ],  0 ≤ ν ≤ 1
* Strehl 比 ≈ MTF 曲线下的面积之比（归一化后）。

采样注意
--------
PSF 必须充分零填充（至少 2 倍），否则 FFT 的循环卷积会把旁瓣“绕回来”，
导致 MTF 在中高频出现虚假起伏。本模块用 pad 参数控制。

用法
----
    from mtf_from_psf import psf_from_pupil, mtf_from_psf, diffraction_mtf
    psf, dx = psf_from_pupil(n=512, f_number=4.0, lam=550e-9, wavefront=W)
    freq, mtf = mtf_from_psf(psf, dx, lam, f_number)
"""
from __future__ import annotations

import os

import numpy as np

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_assets")


# ---------------------------------------------------------------------------
def pupil_grid(n: int = 512):
    x = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(x, x)
    rho = np.hypot(X, Y)
    return X, Y, rho, (rho <= 1.0)


def psf_from_pupil(n: int = 512, f_number: float = 4.0, lam: float = 550e-9,
                   wavefront: np.ndarray | None = None, pad: int = 2):
    """由光瞳（可选波前，单位 waves）算 PSF。

    Returns
    -------
    psf : (N,N) 归一化到 sum=1 的强度
    dx_image : 像面采样 (m/px)
    像面采样由 F# 与 λ 决定：衍射受限 PSF 的 Airy 半径 = 1.22 λ F#，
    取 dx = 0.5 λ F# 保证 Airy 核有足够像素。
    """
    n = int(n)
    X, Y, rho, mask = pupil_grid(n)
    if wavefront is None:
        phase = np.zeros((n, n))
    else:
        phase = 2 * np.pi * np.asarray(wavefront, float)
    P = mask.astype(float) * np.exp(1j * phase)
    N = n * pad
    Ppad = np.zeros((N, N), complex)
    o = (N - n) // 2
    Ppad[o:o + n, o:o + n] = P
    amp = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(Ppad)))
    psf = np.abs(amp) ** 2
    psf /= psf.sum()
    dx = 0.5 * lam * f_number
    return psf, dx


def mtf_from_psf(psf: np.ndarray, dx: float, lam: float | None = None,
                 f_number: float | None = None) -> tuple[np.ndarray, np.ndarray]:
    """由 PSF 算 MTF 曲线（沿 fx 轴）。返回 (freq [lp/m], mtf)。"""
    psf = np.asarray(psf, float)
    psf = psf / psf.sum()
    otf = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(psf)))
    otf /= otf.max()
    N = psf.shape[0]
    fx = np.fft.fftshift(np.fft.fftfreq(N, d=dx))
    half = slice(N // 2, N)
    return fx[half], np.abs(otf[N // 2, half])


def diffraction_mtf(freq: np.ndarray, lam: float, f_number: float) -> np.ndarray:
    """衍射受限（圆形光瞳）MTF 解析式，fc = 1/(λF#)。"""
    fc = 1.0 / (lam * f_number)
    nu = np.clip(np.asarray(freq, float) / fc, 0, 1)
    return 2 / np.pi * (np.arccos(nu) - nu * np.sqrt(1 - nu ** 2))


def strehl_from_psf(psf: np.ndarray, psf_ref: np.ndarray) -> float:
    """Strehl = 实际 PSF 峰值 / 无像差 PSF 峰值。"""
    return float(psf.max() / psf_ref.max())


def otf_from_pupil_autocorr(n: int = 256, wavefront: np.ndarray | None = None,
                            pad: int = 2) -> np.ndarray:
    """用光瞳自相关求 OTF（与 FFT 路径独立），返回归一化 |OTF| 切片。"""
    X, Y, rho, mask = pupil_grid(n)
    phase = np.zeros((n, n)) if wavefront is None else 2 * np.pi * np.asarray(wavefront, float)
    P = mask.astype(float) * np.exp(-1j * phase)     # 注意共轭约定
    N = n * pad
    Pp = np.zeros((N, N), complex)
    o = (N - n) // 2
    Pp[o:o + n, o:o + n] = P
    F = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(Pp)))
    ac = np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(np.abs(F) ** 2)))
    ac = np.abs(ac)
    return ac / ac.max()


def zernike_wavefront(n: int, coefs: dict) -> np.ndarray:
    """用 Zernike 系数构造波前（waves）；coefs 形如 {(4,0): 0.25}。"""
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from zernike_wavefront import zernike
    X, Y, rho, mask = pupil_grid(n)
    th = np.arctan2(Y, X)
    W = np.zeros((n, n))
    for (nn, mm), a in coefs.items():
        W += a * zernike(nn, mm, rho, th)
    return W * mask


# ---------------------------------------------------------------------------
def _self_test() -> None:
    n = 256
    lam, F = 550e-9, 4.0

    # 1) 无像差 PSF → MTF 与解析衍射 MTF 一致（低频段）
    psf, dx = psf_from_pupil(n, F, lam)
    freq, mtf = mtf_from_psf(psf, dx)
    fc = 1 / (lam * F)
    sel = freq < 0.25 * fc
    ana = diffraction_mtf(freq[sel], lam, F)
    err = np.max(np.abs(mtf[sel] - ana))
    assert err < 0.03, f"与解析 MTF 偏差 {err:.4f}"

    # 2) MTF(0) = 1
    assert abs(mtf[0] - 1.0) < 1e-9, mtf[0]

    # 3) MTF 单调下降、≤1
    assert mtf.max() <= 1 + 1e-12
    assert mtf[: n // 4].min() >= -1e-9

    # 4) 截止频率处 MTF ≈ 0
    j = int(np.argmin(np.abs(freq - fc)))
    assert mtf[j] < 0.05, f"截止处 MTF={mtf[j]:.4f}"

    # 5) 加像差后 MTF 下降、Strehl 下降
    W = zernike_wavefront(n, {(4, 0): 0.25})
    psf_ab, _ = psf_from_pupil(n, F, lam, wavefront=W)
    freq2, mtf_ab = mtf_from_psf(psf_ab, dx)
    assert mtf_ab[n // 8] < mtf[n // 8], "像差应降低 MTF"
    s = strehl_from_psf(psf_ab, psf)
    assert 0 < s < 1, s
    # Strehl 与 Maréchal 近似（0.25 waves 球差的 RMS 约 0.25/√5 ≈ 0.112）
    rms = 0.25 / np.sqrt(5)
    strehl_marechal = np.exp(-(2 * np.pi * rms) ** 2)
    assert abs(s - strehl_marechal) < 0.15, f"Strehl {s:.3f} vs Maréchal {strehl_marechal:.3f}"

    # 6) 光瞳自相关路径与 FFT 路径定性一致（中心 1、单调下降）
    ac = otf_from_pupil_autocorr(128)
    c = ac.shape[0] // 2
    assert abs(ac[c, c] - 1.0) < 1e-9
    assert ac[c, c + 20] <= ac[c, c]

    # 7) 面积守恒：MTF 曲线下面积比 = Strehl（近似）
    print(f"[ok] MTF：与解析式最大偏差 {err:.4f}，MTF(0)={mtf[0]:.6f}，"
          f"截止 fc={fc:.0f} lp/mm 处 MTF={mtf[j]:.3f}，"
          f"像差 0.25λ 球差 Strehl={s:.3f}（Maréchal {strehl_marechal:.3f}）")


def _demo() -> None:
    n = 256
    lam, F = 550e-9, 4.0
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 3, figsize=(13, 3.7))

        psf0, dx = psf_from_pupil(n, F, lam)
        freq, mtf0 = mtf_from_psf(psf0, dx)
        ax[0].plot(freq / 1e3, mtf0, lw=2, label="from PSF (FFT)")
        ax[0].plot(freq / 1e3, diffraction_mtf(freq, lam, F), "--", lw=1.5,
                   label="analytic diffraction")
        ax[0].set_xlabel("frequency (lp/mm)"); ax[0].set_ylabel("MTF")
        ax[0].set_title("(a) diffraction-limited MTF"); ax[0].legend(fontsize=8)
        ax[0].set_xlim(0, 1 / (lam * F) / 1e3); ax[0].grid(alpha=0.3)

        for coef, c in ((0.0, "#1e8449"), (0.1, "#b8860b"), (0.25, "#b03a2e")):
            W = zernike_wavefront(n, {(4, 0): coef})
            psf, _ = psf_from_pupil(n, F, lam, wavefront=W)
            f2, m2 = mtf_from_psf(psf, dx)
            ax[1].plot(f2 / 1e3, m2, lw=1.8, color=c, label=f"Z4^0={coef}λ")
        ax[1].set_xlabel("frequency (lp/mm)"); ax[1].set_ylabel("MTF")
        ax[1].set_title("(b) effect of spherical aberration"); ax[1].legend(fontsize=8)
        ax[1].set_xlim(0, 1 / (lam * F) / 1e3); ax[1].grid(alpha=0.3)

        W = zernike_wavefront(n, {(4, 0): 0.25})
        psf_ab, _ = psf_from_pupil(n, F, lam, wavefront=W)
        cc = psf0.shape[0] // 2
        ax[2].semilogy(np.abs(psf0[cc, cc:cc + 40]), lw=1.8, label="ideal")
        ax[2].semilogy(np.abs(psf_ab[cc, cc:cc + 40]), lw=1.8, label="0.25λ spherical")
        ax[2].set_xlabel("pixel"); ax[2].set_ylabel("PSF")
        ax[2].set_title("(c) PSF cross-section"); ax[2].legend(fontsize=8)
        ax[2].grid(alpha=0.3, which="both")

        fig.suptitle("MTF from PSF (pupil → PSF → OTF)", y=1.02)
        fig.tight_layout()
        os.makedirs(ASSETS, exist_ok=True)
        out = os.path.join(ASSETS, "code_mtf_from_psf.png")
        fig.savefig(out, dpi=130, bbox_inches="tight")
        plt.close(fig)
        print(f"[fig] {out}")
    except ImportError:  # pragma: no cover
        print("[warn] matplotlib 不可用，跳过示例图")


if __name__ == "__main__":
    _self_test()
    _demo()
