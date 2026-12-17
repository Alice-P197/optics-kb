#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""spdc_phase_matching.py — 自发参量下转换（SPDC）的相位匹配曲线

原理
----
SPDC：一个泵浦光子（ω_p, k_p）在非线性晶体中自发分裂为信号光与闲频光，
        ω_p = ω_s + ω_i ,    k_p = k_s + k_i   （相位匹配）
相位失配

        Δk = k_p − k_s − k_i = 2π [ n_p(θ,λ_p)/λ_p − n_s/λ_s − n_i/λ_i ]

谱振幅 ∝ sinc(Δk L/2)，转换效率 ∝ sinc²(Δk L/2)。

双折射相位匹配（负单轴晶体，如 BBO，n_e < n_o）：
* **I 类**：泵浦为 e 光，下转换两光子同为 o 光
      n_e(θ, λ_p)/λ_p = n_o(λ_s)/λ_s + n_o(λ_i)/λ_i
  其中 n_e(θ) 由折射率椭球给出：
      1/n_e²(θ) = cos²θ/n_o² + sin²θ/n_e²
      ⟹ n_e(θ) = n_o n_e / √(n_o² sin²θ + n_e² cos²θ)
* **II 类**：泵浦 e 光，信号 o 光 + 闲频 e 光（或反之）

BBO 的 Sellmeier（Eimerl 1987，λ 单位 µm）：
    n_o² = 2.7359 + 0.01878/(λ² − 0.01822) − 0.01354 λ²
    n_e² = 2.3753 + 0.01224/(λ² − 0.01667) − 0.01516 λ²

典型量级：405 nm 泵浦 BBO I 类，简并点（810 nm/810 nm）θ ≈ 28.5°；L=1 mm 时
角度接受带宽 ~0.5–1 mrad·mm 量级（实际由 ΔkL/2 = ±0.44π 决定）。
"""
from __future__ import annotations

import os

import numpy as np

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_assets")

# ---------------------------------------------------------------------------
# 材料色散
# ---------------------------------------------------------------------------
def bbo_index(lam_um: np.ndarray | float, axis: str = "o") -> np.ndarray:
    """BBO 主折射率（Eimerl 1987 Sellmeier），λ 单位 µm。"""
    l2 = np.asarray(lam_um, float) ** 2
    if axis == "o":
        return np.sqrt(2.7359 + 0.01878 / (l2 - 0.01822) - 0.01354 * l2)
    return np.sqrt(2.3753 + 0.01224 / (l2 - 0.01667) - 0.01516 * l2)


def kdp_index(lam_um: np.ndarray | float, axis: str = "o") -> np.ndarray:
    """KDP 主折射率（常用 Sellmeier 近似，λ 单位 µm）。"""
    l2 = np.asarray(lam_um, float) ** 2
    if axis == "o":
        return np.sqrt(2.259276 + 0.01008956 / (l2 - 0.012942625) + 0.0)
    return np.sqrt(2.132668 + 0.008637494 / (l2 - 0.012281043))


MATERIALS = {"BBO": bbo_index, "KDP": kdp_index}


def n_extraordinary(lam, theta_deg, index_fn, sign: int = -1) -> np.ndarray:
    """非常光折射率 n_e(θ)。**lam 单位 m**（内部换算成 µm 查 Sellmeier）。"""
    lam_um = np.asarray(lam, float) * 1e6
    no = index_fn(lam_um, "o")
    ne = index_fn(lam_um, "e")
    th = np.radians(theta_deg)
    return no * ne / np.sqrt((no * np.sin(th)) ** 2 + (ne * np.cos(th)) ** 2)


# ---------------------------------------------------------------------------
# 相位匹配
# ---------------------------------------------------------------------------
def signal_idler(lam_p, lam_s):
    """能量守恒：λ_i = 1/(1/λ_p − 1/λ_s)。"""
    lam_s = np.asarray(lam_s, float)
    return 1.0 / (1.0 / lam_p - 1.0 / lam_s)


def phase_mismatch(lam_p, lam_s, theta_deg, material="BBO", pol="type-I") -> np.ndarray:
    """Δk = k_p − k_s − k_i（单位 rad/m）。所有波长为 m。"""
    fn = MATERIALS[material]
    lam_s = np.asarray(lam_s, float)
    lam_i = signal_idler(lam_p, lam_s)
    um = lambda x: np.asarray(x, float) * 1e6        # noqa: E731  Sellmeier 用 µm
    if pol == "type-I":
        k_p = 2 * np.pi * n_extraordinary(lam_p, theta_deg, fn) / lam_p
        k_s = 2 * np.pi * fn(um(lam_s), "o") / lam_s
        k_i = 2 * np.pi * fn(um(lam_i), "o") / lam_i
    else:  # type-II：信号 o，闲频 e
        k_p = 2 * np.pi * n_extraordinary(lam_p, theta_deg, fn) / lam_p
        k_s = 2 * np.pi * fn(um(lam_s), "o") / lam_s
        k_i = 2 * np.pi * n_extraordinary(lam_i, theta_deg, fn) / lam_i
    return k_p - k_s - k_i


def pm_angle(lam_p, lam_s, material="BBO", pol="type-I", n_iter: int = 60):
    """数值求相位匹配角 θ（deg）：对每个 λ_s 二分/牛顿求解 Δk(θ)=0。"""
    lam_s = np.atleast_1d(np.asarray(lam_s, float))
    out = np.full(lam_s.shape, np.nan)
    for k, ls in enumerate(lam_s):
        lam_i = float(1.0 / (1.0 / lam_p - 1.0 / ls)) if ls > lam_p else np.inf
        if not (lam_p < ls < 10.0e-6 and 0.0 < lam_i < 10.0e-6):
            continue
        lo, hi = 0.0, 90.0
        f_lo = float(phase_mismatch(lam_p, ls, lo, material, pol))
        f_hi = float(phase_mismatch(lam_p, ls, hi, material, pol))
        if f_lo * f_hi > 0:
            continue
        for _ in range(n_iter):
            mid = 0.5 * (lo + hi)
            f_mid = float(phase_mismatch(lam_p, ls, mid, material, pol))
            if f_lo * f_mid <= 0:
                hi = mid
            else:
                lo, f_lo = mid, f_mid
        out[k] = 0.5 * (lo + hi)
    return out


def degenerate_wavelength(lam_p: float) -> float:
    return 2 * lam_p


def sinc2(x):
    """sinc²(x) = (sin x / x)²，x=0 时为 1。"""
    x = np.asarray(x, float)
    return (np.sinc(x / np.pi)) ** 2


def spectrum(lam_p, lam_s, theta_deg, L, material="BBO", pol="type-I"):
    """光谱强度 ∝ sinc²(Δk L/2)。"""
    dk = phase_mismatch(lam_p, lam_s, theta_deg, material, pol)
    return sinc2(dk * L / 2.0)


def _fwhm_span(lam_p, theta_deg, L, material, pol, lam_s0, span, npts):
    ls = np.linspace(lam_s0 * (1 - span), lam_s0 * (1 + span), npts)
    s = spectrum(lam_p, ls, theta_deg, L, material, pol)
    s = s / s.max()
    below = np.where(s < 0.5)[0]
    if below.size == 0:
        return float("nan")
    left = ls[below[below < npts // 2]]
    right = ls[below[below > npts // 2]]
    if left.size == 0 or right.size == 0:
        return float("nan")
    return float(right[0] - left[-1])


def fwhm(lam_p, theta_deg, L, material="BBO", pol="type-I", lam_s0=None,
         span=0.12, npts=2001):
    """简并点附近的光谱 FWHM（m）。薄晶体谱很宽，会自动扩大扫描范围。"""
    if lam_s0 is None:
        lam_s0 = degenerate_wavelength(lam_p)
    for sp in (span, 0.3, 0.45):
        v = _fwhm_span(lam_p, theta_deg, L, material, pol, lam_s0, sp, npts)
        if np.isfinite(v):
            return v
    return float("nan")


def coherence_length(dk: float) -> float:
    """相干长度 L_c = 2π/|Δk|。"""
    return 2 * np.pi / abs(dk) if dk != 0 else np.inf


def poling_period(dk: float) -> float:
    """QPM 极化周期 Λ = 2π/|Δk|（与相干长度同值）。"""
    return 2 * np.pi / abs(dk)


# ---------------------------------------------------------------------------
def _self_test() -> None:
    lam_p = 0.405e-6
    # 1) 能量守恒
    li = signal_idler(lam_p, 0.810e-6)
    assert abs(li - 0.810e-6) < 1e-15

    # 2) 简并点相位匹配角：BBO I 类 405 nm → 810 nm，θ 应在 25–32°
    th = pm_angle(lam_p, [0.810e-6], "BBO", "type-I")[0]
    assert 24 < th < 33, f"简并匹配角 {th:.2f}° 不合理"

    # 3) 匹配点处 Δk ≈ 0
    dk = float(phase_mismatch(lam_p, 0.810e-6, th, "BBO", "type-I"))
    assert abs(dk) < 1e-3 * 2 * np.pi / lam_p, f"Δk={dk:.3e}"

    # 4) sinc²(0)=1，且在 ΔkL=2π 处为 0
    assert abs(sinc2(0.0) - 1.0) < 1e-15
    assert sinc2(np.pi) < 1e-20

    # 5) 光谱随晶体长度变窄（FWHM 单调减小）
    f1 = fwhm(lam_p, th, 0.5e-3)
    f4 = fwhm(lam_p, th, 4e-3)
    assert f4 < f1, f"谱宽应随 L 变窄：{f1:.3e} -> {f4:.3e}"
    assert 0.5e-9 < f4 < 200e-9, f"FWHM={f4*1e9:.1f} nm 量级异常"

    # 6) 调谐曲线：BBO I 类的 θ 在简并点附近取极大（两侧下降），量级 20–35°
    ls = np.array([0.700, 0.760, 0.810, 0.880, 0.980]) * 1e-6
    ths = pm_angle(lam_p, ls)
    ok = np.isfinite(ths)
    assert ok.sum() >= 4, f"可解点太少：{ths}"
    valid = ths[ok]
    assert valid.min() > 20 and valid.max() < 35, f"角度范围异常 {valid}"
    imax = int(np.argmax(valid))
    assert 1 <= imax <= len(valid) - 2, f"极大值应在序列中段（简并点附近），实为 {imax}"

    # 7) 相干长度/极化周期一致
    Lc = coherence_length(2 * np.pi / 1e-4)
    assert abs(poling_period(2 * np.pi / 1e-4) - Lc) < 1e-18
    assert abs(Lc - 1e-4) < 1e-12

    print(f"[ok] SPDC：BBO I 类 405→810 nm 简并角 θ={th:.2f}°，Δk={dk:.2e} rad/m；"
          f"FWHM(L=0.5mm)={f1*1e9:.1f} nm → (L=4mm)={f4*1e9:.1f} nm；"
          f"调谐范围 {valid.min():.1f}–{valid.max():.1f}°")


def _demo() -> None:
    lam_p = 0.405e-6
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 3, figsize=(13.5, 3.8))

        ls = np.linspace(0.55e-6, 1.55e-6, 700)
        for pol, color in (("type-I", "#2c6ea8"), ("type-II", "#b03a2e")):
            th = pm_angle(lam_p, ls, "BBO", pol)
            ax[0].plot(ls * 1e9, th, lw=1.9, color=color, label=pol)
        ax[0].axvline(810, ls="--", c="gray", lw=1.0)
        ax[0].set_xlabel("signal λ (nm)"); ax[0].set_ylabel("θ (deg)")
        ax[0].set_title("(a) BBO tuning, λp=405 nm"); ax[0].legend(fontsize=8)
        ax[0].grid(alpha=0.3)

        th0 = pm_angle(lam_p, [0.810e-6], "BBO", "type-I")[0]
        for L, color in ((0.5e-3, "#1e8449"), (2e-3, "#b8860b"), (5e-3, "#b03a2e")):
            s = spectrum(lam_p, ls, th0, L, "BBO", "type-I")
            ax[1].plot(ls * 1e9, s, lw=1.6, color=color, label=f"L={L*1e3:.1f} mm")
        ax[1].set_xlabel("signal λ (nm)"); ax[1].set_ylabel("sinc²(ΔkL/2)")
        ax[1].set_title("(b) spectrum vs crystal length"); ax[1].legend(fontsize=8)
        ax[1].grid(alpha=0.3)

        dth = np.linspace(-2, 2, 400)
        for L, color in ((0.5e-3, "#1e8449"), (2e-3, "#b8860b")):
            dk = phase_mismatch(lam_p, 0.810e-6, th0 + dth, "BBO", "type-I")
            ax[2].plot(dth, sinc2(dk * L / 2), lw=1.8, color=color,
                       label=f"L={L*1e3:.1f} mm")
        ax[2].set_xlabel("Δθ (deg)"); ax[2].set_ylabel("normalized efficiency")
        ax[2].set_title("(c) angular acceptance"); ax[2].legend(fontsize=8)
        ax[2].grid(alpha=0.3)

        fig.suptitle("SPDC phase matching (BBO, type-I/II)", y=1.02)
        fig.tight_layout()
        os.makedirs(ASSETS, exist_ok=True)
        out = os.path.join(ASSETS, "code_spdc.png")
        fig.savefig(out, dpi=130, bbox_inches="tight")
        plt.close(fig)
        print(f"[fig] {out}")
    except ImportError:  # pragma: no cover
        print("[warn] matplotlib 不可用，跳过示例图")


if __name__ == "__main__":
    _self_test()
    _demo()
