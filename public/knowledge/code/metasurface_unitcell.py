#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""metasurface_unitcell.py — 超表面单元（meta-atom）相位/透射率扫描

原理
----
介质超表面（如 TiO2、Si3N4、a-Si 纳米柱）通过改变单元横向尺寸改变**等效折射率**，
配合固定高度 H 累积传播相位：

    φ(w) = −(2π/λ) · [n_eff(w) − 1] · H        （透射式，背景 n=1）

这是“传播相位”（propagation phase）。另一类是“几何相位 / Pancharatnam–Berry 相位”：
把各向异性单元旋转角度 θ，圆偏振入射时附加相位

    φ_PB = ±2θ          （符号由入射圆偏振手性决定）

几何相位与波长无关（无色散），但只能作用于圆偏振；传播相位有色散，对线偏振也有效。

等效介质近似（EMA）
-------------------
把方柱阵列看作亚波长光栅的零阶等效介质。二维混合的 Bruggeman 形式：

    Σ_i f_i (ε_i − ε_eff)/(ε_i + 2ε_eff) = 0

对两相（n_p 柱、n_b 背景）有解析解；本模块用该式给出 n_eff(f)，f 为面填充因子。
EMA 在 Λ < λ/(2 n) 时误差较小（通常 <5%）；接近共振（Mie 共振）时必须用 RCWA。

相位覆盖要求
------------
要在 0..2π 内任取相位，需要

    Δφ_max = (2π/λ)(n_p − 1) H ≥ 2π   ⟹   H ≥ λ/(n_p − 1)

对 TiO2（n≈2.4）@532nm：H ≥ 380 nm；实际常用 500–700 nm 以留余量并兼顾透射率。

用法
----
    from metasurface_unitcell import design_library
    lib = design_library(lam=532e-9, n_pillar=2.4, H=600e-9)
    lib["width"]        # 柱宽数组 (nm)
    lib["phase"]        # 包裹相位 (rad)
    lib["transmission"] # 透射率估计
"""
from __future__ import annotations

import os

import numpy as np

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_assets")


# ---------------------------------------------------------------------------
# 等效介质
# ---------------------------------------------------------------------------
def bruggeman_neff(f: float, n_p: float, n_b: float = 1.0) -> float:
    """二维 Bruggeman 等效折射率（两相混合）。f 为柱的面填充因子。

    方程：f(εp−ε)/(εp+2ε) + (1−f)(εb−ε)/(εb+2ε) = 0
    展开后为 2ε² − B ε − εp εb = 0，B = f(2εp−εb) + (1−f)(2εb−εp)，
    取正根 ε = (B + √(B² + 8εpεb))/4。
    """
    if f <= 0.0:
        return float(n_b)
    if f >= 1.0:
        return float(n_p)
    ep, eb = n_p ** 2, n_b ** 2
    B = f * (2 * ep - eb) + (1 - f) * (2 * eb - ep)
    disc = B * B + 8 * ep * eb
    e = (B + np.sqrt(disc)) / 4.0
    return float(np.sqrt(max(e, 1e-12)))


def fill_factor(width: float, period: float) -> float:
    """方柱（方形截面）的面填充因子 f = (w/Λ)²。"""
    return (width / period) ** 2


def propagation_phase(n_eff: float, H: float, lam: float, n_bg: float = 1.0) -> float:
    """传播相位 φ = −2π/λ (n_eff − n_bg) H（弧度）。"""
    return -2 * np.pi / lam * (n_eff - n_bg) * H


def transmission_fabry_perot(n_eff: float, H: float, lam: float, n_bg: float = 1.0) -> float:
    """把柱看成一等效平板，估算法布里-珀罗透射率（不含散射/共振损耗）。

    t = t12 t23 e^{iβ} / (1 + r12 r23 e^{2iβ}),  β = 2π n_eff H/λ
    """
    n1, n2, n3 = n_bg, n_eff, n_bg
    t12, t23 = 2 * n1 / (n1 + n2), 2 * n2 / (n2 + n3)
    r12, r23 = (n1 - n2) / (n1 + n2), (n2 - n3) / (n2 + n3)
    beta = 2 * np.pi * n_eff * H / lam
    t = t12 * t23 * np.exp(1j * beta) / (1 + r12 * r23 * np.exp(2j * beta))
    return float(abs(t) ** 2)


def required_height(n_p: float, lam: float) -> float:
    """实现完整 2π 相位覆盖所需的最小柱高 H_min = λ/(n_p − 1)。"""
    return lam / (n_p - 1.0)


def design_library(lam: float = 532e-9, n_pillar: float = 2.4, H: float = 600e-9,
                   period: float = 400e-9, n_widths: int = 24,
                   w_min: float = 60e-9) -> dict:
    """扫描柱宽，返回单元库（宽度/填充因子/等效折射率/相位/透射率）。

    相位取模 2π，并按目标相位排序，便于查表用“最近相位”选单元。
    """
    widths = np.linspace(w_min, period - 20e-9, n_widths)
    f = np.array([fill_factor(w, period) for w in widths])
    neff = np.array([bruggeman_neff(fi, n_pillar) for fi in f])
    phi = np.array([propagation_phase(ne, H, lam) for ne in neff])
    phi_wrapped = np.mod(phi, 2 * np.pi)
    t = np.array([transmission_fabry_perot(ne, H, lam) for ne in neff])
    order = np.argsort(phi_wrapped)
    return {
        "width": widths, "fill": f, "neff": neff,
        "phase": phi_wrapped, "phase_unwrapped": phi, "transmission": t,
        "sorted_index": order, "period": period, "H": H, "lam": lam,
        "n_pillar": n_pillar,
    }


def pick_cell(lib: dict, target_phase: float) -> int:
    """给定目标相位（rad），返回单元库中最接近的单元索引。"""
    d = np.abs(np.angle(np.exp(1j * (lib["phase"] - target_phase))))
    return int(np.argmin(d))


def coverage(lib: dict) -> float:
    """相位覆盖度：max−min（wrapped 后以 2π 为满）。"""
    return float(np.ptp(lib["phase_unwrapped"]))


def geometric_phase(theta: float, handedness: int = +1) -> float:
    """Pancharatnam–Berry 相位 φ = ±2θ（handedness=+1 为左旋入射）。"""
    return handedness * 2 * theta


def pb_metalens_phi(r: np.ndarray, f: float, lam: float) -> np.ndarray:
    """PB 相位超透镜（聚焦）所需相位分布 φ(r) = −2π/λ (√(r²+f²) − f)，wrap 到 [0,2π)。"""
    return np.mod(-2 * np.pi / lam * (np.sqrt(r ** 2 + f ** 2) - f), 2 * np.pi)


# ---------------------------------------------------------------------------
def _self_test() -> None:
    lam, n_p, H, period = 532e-9, 2.4, 600e-9, 400e-9

    # 1) Bruggeman 极限：f=0 → 背景；f=1 → 柱
    assert abs(bruggeman_neff(0.0, n_p) - 1.0) < 1e-9
    assert abs(bruggeman_neff(1.0, n_p) - n_p) < 1e-9
    # 单调性
    vals = [bruggeman_neff(f, n_p) for f in np.linspace(0.05, 0.95, 10)]
    assert all(b > a for a, b in zip(vals, vals[1:])), "n_eff 应随填充因子单调上升"

    # 2) 相位公式：φ = −2π/λ (n_eff−1) H
    ph = propagation_phase(2.4, H, lam)
    assert abs(ph + 2 * np.pi / lam * 1.4 * H) < 1e-12
    assert ph < 0, "透射式传播相位为负"

    # 3) 完整 2π 覆盖：H=600nm、n_p=2.4、λ=532nm 时相位范围应 > 2π
    lib = design_library(lam=lam, n_pillar=n_p, H=H, period=period)
    cov = coverage(lib)
    assert cov > 2 * np.pi, f"相位覆盖 {cov:.2f} rad 不足 2π"
    assert required_height(n_p, lam) < H, "所需高度应小于实际高度"
    assert lib["phase"].min() >= 0 and lib["phase"].max() < 2 * np.pi

    # 4) 透射率在 (0,1]
    assert np.all(lib["transmission"] > 0) and np.all(lib["transmission"] <= 1.0)

    # 5) 查表：目标相位能被覆盖到（误差 < 相位步长的一半量级）
    lib_dense = design_library(lam=lam, n_pillar=n_p, H=H, period=period, n_widths=200)
    errs = []
    for target in np.linspace(0, 2 * np.pi, 60, endpoint=False):
        i = pick_cell(lib_dense, target)
        errs.append(abs(np.angle(np.exp(1j * (lib_dense["phase"][i] - target)))))
    assert np.max(errs) < 0.25, f"查表最大相位误差 {np.max(errs):.3f} rad"

    # 6) 几何相位：旋转 θ → ±2θ
    assert abs(geometric_phase(np.pi / 4) - np.pi / 2) < 1e-12
    assert abs(geometric_phase(np.pi / 4, -1) + np.pi / 2) < 1e-12

    # 7) PB 超透镜相位分布合法
    r = np.linspace(0, 50e-6, 128)
    phi = pb_metalens_phi(r, f=100e-6, lam=lam)
    assert phi.min() >= 0 and phi.max() < 2 * np.pi
    assert phi[0] == 0.0

    print(f"[ok] 超表面单元：n_eff(0/0.5/1) = "
          f"{bruggeman_neff(0, n_p):.2f}/{bruggeman_neff(0.5, n_p):.2f}/{bruggeman_neff(1, n_p):.2f}，"
          f"相位覆盖 {cov:.2f} rad (>2π)，H_min={required_height(n_p, lam)*1e9:.0f} nm，"
          f"查表误差 <{np.max(errs):.3f} rad")


def _demo() -> None:
    lam = 532e-9
    lib = design_library(lam=lam, n_pillar=2.4, H=600e-9, period=400e-9, n_widths=40)
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 3, figsize=(13, 3.7))
        ax[0].plot(lib["width"] * 1e9, lib["neff"], "o-", color="#2c6ea8")
        ax[0].set_xlabel("pillar width (nm)"); ax[0].set_ylabel("n_eff")
        ax[0].set_title("(a) effective index")
        ax[0].grid(alpha=0.3)

        ax2 = ax[1]
        ax2.plot(lib["width"] * 1e9, lib["phase"], "o-", color="#b03a2e",
                 label="wrapped phase")
        ax2.set_xlabel("pillar width (nm)"); ax2.set_ylabel("phase (rad)")
        ax2.set_title("(b) phase library (H=600 nm)")
        ax2.grid(alpha=0.3)
        ax3 = ax2.twinx()
        ax3.plot(lib["width"] * 1e9, lib["transmission"], "s--", ms=3,
                 color="#1e8449")
        ax3.set_ylabel("transmission", color="#1e8449")
        ax3.set_ylim(0, 1.05)

        ax[2].scatter(lib["transmission"], lib["phase"], c=lib["width"] * 1e9,
                      cmap="viridis")
        ax[2].set_xlabel("transmission"); ax[2].set_ylabel("phase (rad)")
        ax[2].set_title("(c) phase vs transmission")
        ax[2].grid(alpha=0.3)
        fig.suptitle("Dielectric metasurface meta-atom library (effective-medium approx.)",
                     y=1.02)
        fig.tight_layout()
        os.makedirs(ASSETS, exist_ok=True)
        out = os.path.join(ASSETS, "code_metasurface_unitcell.png")
        fig.savefig(out, dpi=130, bbox_inches="tight")
        plt.close(fig)
        print(f"[fig] {out}")
    except ImportError:  # pragma: no cover
        print("[warn] matplotlib 不可用，跳过示例图")


if __name__ == "__main__":
    _self_test()
    _demo()
