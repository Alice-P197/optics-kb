#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""gs_phase_retrieval.py — Gerchberg–Saxton (GS) 相位恢复算法

原理
----
GS 在两个平面之间交替“传播 + 施加约束”，是一种交替投影（alternating projection）：
设输入面（SLM/DOE 面）振幅约束为 |A0|（通常取照明光强），输出面（靶面）振幅约束
为 |At|，则一次迭代为

    U0 = |A0| exp(i φ)
    U1 = P[U0]                      # 正向传播（FFT 或角谱）
    U1' = |At| exp(i arg U1)         # 输出面振幅约束
    U0' = P^{-1}[U1']               # 反向传播
    φ  = arg U0'                    # 只保留相位，进入下一轮

误差度量常用归一化均方误差

    η = Σ (|U1| - |At|)² / Σ |At|²

迭代的每一次投影都单调不增“到两个约束集的距离”，因此 η 单调下降（收敛到局部极小）。

用法
----
    from gs_phase_retrieval import gs_fft, target_ring
    phi, errs = gs_fft(target_ring(128), n_iter=60)
    # phi 为 0..2π 的相位图，可直接量化成 DOE 台阶

本文件可独立运行：`py -3 gs_phase_retrieval.py`，会跑自检并保存示例图。
"""
from __future__ import annotations

import os

import numpy as np

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_assets")


# ---------------------------------------------------------------------------
# 目标图样
# ---------------------------------------------------------------------------
def target_ring(n: int = 128, radius: float = 0.55, width: float = 0.10) -> np.ndarray:
    """归一化环形目标振幅（0..1）。"""
    y, x = np.mgrid[-1:1:complex(n), -1:1:complex(n)]
    r = np.hypot(x, y)
    t = np.exp(-((r - radius) ** 2) / (width ** 2))
    return t / t.max()


def target_grid(n: int = 128, cells: int = 4) -> np.ndarray:
    """归一化“点阵”目标 (cells x cells 个方形光斑)。"""
    t = np.zeros((n, n))
    s = n // cells
    m = max(2, s // 4)
    for i in range(cells):
        for j in range(cells):
            t[i * s + s // 2 - m: i * s + s // 2 + m, j * s + s // 2 - m: j * s + s // 2 + m] = 1
    return t


# ---------------------------------------------------------------------------
# GS 主体
# ---------------------------------------------------------------------------
def gs_fft(target: np.ndarray, n_iter: int = 60, illumination: np.ndarray | None = None,
           seed: int = 0):
    """FFT 型 GS。

    Parameters
    ----------
    target : (n,n) 数组，输出面目标振幅（已归一化，最大值为 1）
    n_iter : 迭代次数
    illumination : 输入面振幅；默认高斯照明 exp(-r²/0.55²)
    seed : 初始随机相位种子

    Returns
    -------
    phi : (n,n) 相位图，取值 [0, 2π)
    errs : 每次迭代后的 η 列表
    """
    target = np.asarray(target, float)
    n = target.shape[0]
    if illumination is None:
        y, x = np.mgrid[-1:1:complex(n), -1:1:complex(n)]
        illumination = np.exp(-(x ** 2 + y ** 2) / 0.55 ** 2)
    illumination = np.asarray(illumination, float)
    rng = np.random.default_rng(seed)
    phi = rng.random((n, n)) * 2 * np.pi
    tgt = target / target.max()
    errs = []
    for _ in range(n_iter):
        u0 = illumination * np.exp(1j * phi)
        u1 = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(u0)))
        a1 = np.abs(u1)
        a1n = a1 / a1.max()
        errs.append(float(np.sum((a1n - tgt) ** 2) / np.sum(tgt ** 2)))
        u1c = tgt * np.exp(1j * np.angle(u1))
        u0c = np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(u1c)))
        phi = np.angle(u0c)
    return np.mod(phi, 2 * np.pi), errs


def gs_with_feedback(target: np.ndarray, n_iter: int = 60, gain: float = 1.0, seed: int = 0):
    """带增益反馈的 GS（GSW / 加权 GS 的简化版）：畸变再往回加一点，抑制停滞。

    u1' = |At| exp(i arg u1) 之后不再直接反传，而是先混入上一次的相位：
        φ ← arg(u0') + gain * wrap(arg(u1) - arg(u1_prev))
    gain=0 时退化为标准 GS。
    """
    target = np.asarray(target, float)
    n = target.shape[0]
    y, x = np.mgrid[-1:1:complex(n), -1:1:complex(n)]
    illum = np.exp(-(x ** 2 + y ** 2) / 0.55 ** 2)
    rng = np.random.default_rng(seed)
    phi = rng.random((n, n)) * 2 * np.pi
    tgt = target / target.max()
    prev_out_phase = np.zeros((n, n))
    errs = []
    for _ in range(n_iter):
        u0 = illum * np.exp(1j * phi)
        u1 = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(u0)))
        a1 = np.abs(u1)
        errs.append(float(np.sum((a1 / a1.max() - tgt) ** 2) / np.sum(tgt ** 2)))
        out_phase = np.angle(u1)
        u1c = tgt * np.exp(1j * out_phase)
        u0c = np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(u1c)))
        phi = np.angle(u0c) + gain * np.angle(np.exp(1j * (out_phase - prev_out_phase)))
        prev_out_phase = out_phase
    return np.mod(phi, 2 * np.pi), errs


def quantize_phase(phi: np.ndarray, levels: int = 8) -> np.ndarray:
    """把连续相位量化到 `levels` 个台阶（DOE 台阶化），返回 [0,2π) 的量化相位。"""
    step = 2 * np.pi / levels
    return np.mod(np.round(np.asarray(phi) / step) * step, 2 * np.pi)


def reconstruct(phi: np.ndarray, illumination: np.ndarray | None = None) -> np.ndarray:
    """用给定相位重建输出面振幅（归一化）。"""
    n = phi.shape[0]
    if illumination is None:
        y, x = np.mgrid[-1:1:complex(n), -1:1:complex(n)]
        illumination = np.exp(-(x ** 2 + y ** 2) / 0.55 ** 2)
    u0 = illumination * np.exp(1j * phi)
    u1 = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(u0)))
    a = np.abs(u1)
    return a / a.max()


def uniformity(amp: np.ndarray, mask: np.ndarray) -> float:
    """目标区内光强均匀性 U = (Imax-Imin)/(Imax+Imin)，越接近 0 越好。"""
    vals = amp[mask > 0.5] ** 2
    if vals.size == 0:
        return float("nan")
    return float((vals.max() - vals.min()) / (vals.max() + vals.min()))


# ---------------------------------------------------------------------------
# 自检
# ---------------------------------------------------------------------------
def _self_test() -> None:
    tgt = target_ring(64)
    phi, errs = gs_fft(tgt, n_iter=40, seed=1)

    # 1) 相位范围合法
    assert phi.min() >= 0.0 and phi.max() < 2 * np.pi + 1e-9, "相位必须落在 [0,2π)"
    # 2) 误差单调下降（允许极小抖动）
    assert errs[0] > errs[-1], "GS 必须降低误差"
    assert errs[-1] < 0.9 * errs[0], f"收敛太慢：{errs[0]:.4f} -> {errs[-1]:.4f}"
    # 3) 重建与目标的相关性
    rec = reconstruct(phi)
    corr = np.corrcoef(rec.ravel(), tgt.ravel())[0, 1]
    assert corr > 0.7, f"重建相关性过低 {corr:.3f}"
    # 4) 量化后仍保持结构（8 台阶）
    phiq = quantize_phase(phi, 8)
    assert phiq.max() < 2 * np.pi
    assert len(np.unique(np.round(phiq, 6))) <= 8
    recq = reconstruct(phiq)
    corrq = np.corrcoef(recq.ravel(), tgt.ravel())[0, 1]
    assert corrq > 0.6, f"量化后相关性过低 {corrq:.3f}"
    # 5) 点阵目标 + 反馈增益版本也能跑
    tg = target_grid(64, 4)
    _, e2 = gs_with_feedback(tg, n_iter=30, gain=0.7)
    assert e2[-1] < e2[0], "反馈 GS 误差应下降"
    print(f"[ok] GS: η {errs[0]:.4f} → {errs[-1]:.4f}, 重建相关 {corr:.3f}, "
          f"量化后 {corrq:.3f}")


def _demo() -> None:
    tgt = target_ring(128)
    phi, errs = gs_fft(tgt, n_iter=60)
    phiq = quantize_phase(phi, 8)
    rec = reconstruct(phi)
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(2, 3, figsize=(11, 6.6))
        ax[0, 0].imshow(tgt, cmap="gray"); ax[0, 0].set_title("target |At|")
        ax[0, 1].imshow(phi, cmap="twilight"); ax[0, 1].set_title("GS phase (rad)")
        ax[0, 2].imshow(rec, cmap="inferno"); ax[0, 2].set_title("reconstructed")
        ax[1, 0].semilogy(np.arange(1, len(errs) + 1), errs)
        ax[1, 0].set_xlabel("iteration"); ax[1, 0].set_ylabel("η"); ax[1, 0].grid(alpha=0.3)
        ax[1, 0].set_title("convergence")
        ax[1, 1].imshow(phiq, cmap="twilight"); ax[1, 1].set_title("8-level quantized phase")
        ax[1, 2].plot(rec[64, :], label="reconstructed")
        ax[1, 2].plot(tgt[64, :], "--", label="target")
        ax[1, 2].legend(); ax[1, 2].set_title("central cut")
        for a in ax.ravel():
            a.set_xticks([]) if a.get_xlabel() == "" else None
        fig.tight_layout()
        os.makedirs(ASSETS, exist_ok=True)
        out = os.path.join(ASSETS, "code_gs_result.png")
        fig.savefig(out, dpi=130, bbox_inches="tight")
        plt.close(fig)
        print(f"[fig] {out}")
    except ImportError:  # pragma: no cover
        print("[warn] matplotlib 不可用，跳过示例图")


if __name__ == "__main__":
    _self_test()
    _demo()
