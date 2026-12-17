#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""vortex_beam.py — 拉盖尔-高斯（LG）涡旋光束：生成、传播、OAM 谱分析

原理
----
傍轴条件下的 LG 模（柱坐标 r, φ，传播 z）：

    u_p^l(r, φ, z) = C_pl / w(z) · (√2 r/w(z))^{|l|} · L_p^{|l|}(2r²/w²)
                     · exp(−r²/w²) · exp(−i |l| ζ(z))
                     · exp(i l φ) · exp(i k r²/(2R(z))) · exp(i(2p+|l|+1)ζ(z))

其中 w(z)=w0√(1+(z/zR)²)，zR=π w0²/λ，R(z)=z(1+(zR/z)²)，
ζ(z)=arctan(z/zR)（Gouy 相位），L_p^{|l|} 为广义拉盖尔多项式。

关键性质
--------
* 螺旋相位 exp(i l φ)：绕轴一周相位变化 2πl，中心必有相位奇点 → 光强为零。
* 每个光子携带轨道角动量 lℏ（Allen 等，1992）。总角动量 z 分量
      J_z = ε0 ∫ r × (E × B) dV ，其与 l 的关系为 ⟨L_z⟩ = lℏ 每光子。
* 不同 l 的模相互正交：⟨l| l'⟩ = δ_{ll'}，可做 OAM 复用（同一波长、同一偏振，
  不同 l 为独立信道）。
* 涡旋在自由空间传播时“旋转”：相位绕轴以 Gouy 相位速度 ζ'(z) 旋转，光强分布
  （|l| 个环）不变——这是涡旋“形状稳定”的来源。

用法
----
    from vortex_beam import lg_field, propagate_lg, oam_spectrum
    E = lg_field(n=256, dx=2e-6, w0=1e-4, l=3, lam=532e-9)
    E2 = propagate_lg(E, z=0.05, lam=532e-9, dx=2e-6)
    p_l = oam_spectrum(E2, dx=2e-6)
"""
from __future__ import annotations

import os

import numpy as np
from scipy.special import eval_genlaguerre

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_assets")


# ---------------------------------------------------------------------------
def lg_field(n: int = 256, dx: float = 2e-6, w0: float = 1e-4, l: int = 1, p: int = 0,
             lam: float = 532e-9) -> np.ndarray:
    """z=0 处的 LG 模复场（未归一化），坐标以窗口中心为原点。"""
    x = (np.arange(n) - n / 2) * dx
    X, Y = np.meshgrid(x, x)
    r = np.hypot(X, Y)
    phi = np.arctan2(Y, X)
    rho = np.sqrt(2) * r / w0
    amp = rho ** abs(l) * np.exp(-r ** 2 / w0 ** 2) * eval_genlaguerre(p, abs(l), rho ** 2)
    return amp * np.exp(1j * l * phi)


def propagate_lg(field: np.ndarray, z: float, lam: float, dx: float) -> np.ndarray:
    """用角谱法传播 LG 场（直接复用 angular_spectrum 模块）。"""
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from angular_spectrum import propagate_angular_spectrum
    return propagate_angular_spectrum(field, z, lam, dx)


def singularity_check(field: np.ndarray, center: tuple[int, int]) -> float:
    """中心相位奇点处光强 / 峰值光强之比（涡旋应 ~0）。"""
    I = np.abs(field) ** 2
    return float(I[center] / I.max())


def phase_winding(field: np.ndarray, radius_px: int, center: tuple[int, int],
                  npts: int = 720) -> float:
    """沿半径 radius_px 的圆周积分相位梯度，返回绕数（应等于 l）。"""
    cy, cx = center
    t = np.linspace(0, 2 * np.pi, npts, endpoint=False)
    ys = np.clip(np.round(cy + radius_px * np.sin(t)).astype(int), 0, field.shape[0] - 1)
    xs = np.clip(np.round(cx + radius_px * np.cos(t)).astype(int), 0, field.shape[1] - 1)
    dphi = np.angle(field[ys, xs] * np.conj(np.roll(field[ys, xs], 1)))
    return float(np.sum(dphi) / (2 * np.pi))


def oam_spectrum(field: np.ndarray, dx: float, lmax: int = 8) -> dict[int, float]:
    """把场分解到螺旋谐波 exp(i l φ)：c_l = ∫ E(r,φ) e^{−i l φ} dφ dr（离散求和）。"""
    n = field.shape[0]
    x = (np.arange(n) - n / 2) * dx
    X, Y = np.meshgrid(x, x)
    phi = np.arctan2(Y, X)
    r = np.hypot(X, Y)
    mask = r > 0.5 * dx
    E = field * mask
    out = {}
    for l in range(-lmax, lmax + 1):
        c = np.sum(E * np.exp(-1j * l * phi))
        out[l] = float(abs(c) ** 2)
    s = sum(out.values())
    return {k: v / s for k, v in out.items()} if s > 0 else out


def purity_oam(field: np.ndarray, dx: float, l: int) -> float:
    """OAM 模式纯度：|c_l|² 占全部 l 能量的比例。"""
    spec = oam_spectrum(field, dx, lmax=max(8, abs(l) + 4))
    return spec.get(l, 0.0)


def vortex_lens_phase(n: int, dx: float, f: float, l: int, lam: float) -> np.ndarray:
    """螺旋相位板 + 透镜相位：φ = l φ_az − π r²/(λ f)，用于产生聚焦涡旋（环形焦点）。"""
    x = (np.arange(n) - n / 2) * dx
    X, Y = np.meshgrid(x, x)
    r = np.hypot(X, Y)
    phi = np.arctan2(Y, X)
    return np.mod(l * phi - np.pi * r ** 2 / (lam * f), 2 * np.pi)


# ---------------------------------------------------------------------------
def _self_test() -> None:
    lam, dx, n, w0 = 532e-9, 2e-6, 256, 40e-6
    c = (n // 2, n // 2)

    # 1) 拓扑荷为 0 时（p=0,l=0）中心不暗；l≠0 时中心必须暗
    E0 = lg_field(n, dx, w0, l=0, lam=lam)
    E3 = lg_field(n, dx, w0, l=3, lam=lam)
    assert singularity_check(E0, c) > 0.9, "l=0 时中心应是亮的"
    assert singularity_check(E3, c) < 1e-6, "l=3 时中心必须是相位奇点（暗）"

    # 2) 绕数 = l
    for l in (1, 2, -3):
        E = lg_field(n, dx, w0, l=l, lam=lam)
        w = phase_winding(E, radius_px=40, center=c)
        assert abs(w - l) < 0.05, f"绕数 {w:.3f} 应等于 l={l}"

    # 3) OAM 谱纯度
    pur = purity_oam(E3, dx, l=3)
    assert pur > 0.98, f"纯 LG 模的 OAM 纯度应 >0.98，实为 {pur:.3f}"

    # 4) 传播后光强环形结构保持、能量守恒（取窗口内的传播波部分）
    E3p = propagate_lg(E3, 0.02, lam, dx)
    e0, e1 = np.sum(np.abs(E3) ** 2), np.sum(np.abs(E3p) ** 2)
    assert abs(e1 - e0) / e0 < 1e-6, "角谱传播应保能量"
    assert singularity_check(E3p, c) < 1e-3, "传播后仍应有中心奇点"
    pur_p = purity_oam(E3p, dx, l=3)
    assert pur_p > 0.95, f"传播后 OAM 纯度 {pur_p:.3f} 过低"

    # 5) 涡旋透镜相位范围
    ph = vortex_lens_phase(128, dx, f=0.05, l=2, lam=lam)
    assert ph.min() >= 0 and ph.max() < 2 * np.pi

    print(f"[ok] 涡旋：l=3 中心/峰值 = {singularity_check(E3, c):.2e}, "
          f"绕数 = {phase_winding(E3, 40, c):.3f}, 纯度 = {pur:.4f} → {pur_p:.4f}（传播后）")


def _demo() -> None:
    n, dx, lam, w0 = 256, 2e-6, 532e-9, 40e-6
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(2, 3, figsize=(11.5, 7.2))
        for i, l in enumerate((1, 3, -2)):
            E = lg_field(n, dx, w0, l=l, lam=lam)
            ax[0, i].imshow(np.abs(E) ** 2, cmap="inferno")
            ax[0, i].set_title(f"|E|^2, l={l}")
            im = ax[1, i].imshow(np.angle(E), cmap="hsv", vmin=-np.pi, vmax=np.pi)
            ax[1, i].set_title(f"phase, l={l}")
            for a in (ax[0, i], ax[1, i]):
                a.set_xticks([]); a.set_yticks([])
        fig.colorbar(im, ax=ax[1, :], fraction=0.02, label="phase (rad)")
        fig.suptitle("Laguerre-Gaussian vortex modes: hollow intensity + helical phase")
        fig.tight_layout()
        os.makedirs(ASSETS, exist_ok=True)
        out = os.path.join(ASSETS, "code_vortex.png")
        fig.savefig(out, dpi=130, bbox_inches="tight")
        plt.close(fig)
        print(f"[fig] {out}")
    except ImportError:  # pragma: no cover
        print("[warn] matplotlib 不可用，跳过示例图")


if __name__ == "__main__":
    _self_test()
    _demo()
