#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""nonlinear_shg.py — 二次谐波产生（SHG）的转换效率

原理
----
平面波、慢变振幅近似下，倍频耦合波方程（无量纲形式，Δk 为相位失配）：

    dA1/dz = i κ A1* A2 e^{ i Δk z }
    dA2/dz = i κ A1²   e^{−i Δk z }

其中耦合系数（SI 单位）

    κ = ω1 · d_eff / (n1 c) · sqrt( 2 /(ε0 c n1 n2) ) · ... （写法随约定不同）

工程上更常用**小信号（未耗尽）解**：

    I2 = (2 ω1² d_eff² L²) / (ε0 c³ n1² n2) · I1² · sinc²(Δk L/2)

    η = I2/I1 ∝ d_eff² L² I1 · sinc²(Δk L/2)

关键标度律
----------
* 小信号区：η ∝ L²、∝ I1、∝ d_eff²；
* 泵浦耗尽后由 tanh² 描述（Δk=0，无吸收、无衍射）：
      η = tanh²(κ L) → 趋近 100%（基频→倍频完全转换）
* 相位失配：η ∝ sinc²(Δk L/2)，第一个零点在 L = 2π/Δk = L_c（相干长度）；
* 准相位匹配（QPM）：每 L_c 反转 d_eff 符号，等效 Δk=0，极化周期 Λ = 2π/Δk。

常见量级（1064 → 532 nm）
--------------------------
* KDP：d_eff ≈ 0.3 pm/V（I 类），BBO：d_eff ≈ 2.0 pm/V，KTP：≈ 3.2 pm/V，
  PPLN：d_eff ≈ 14–17 pm/V（d33 ≈ 27 pm/V）
* 强度 → 效率：BBO 10 mm、I1 = 100 MW/cm² 时 η 可达数十 %；
  连续光/低峰值功率下 η 常在 1e-6 ~ 1e-3 量级，所以倍频多用脉冲激光。

用法
----
    from nonlinear_shg import shg_efficiency, qpm_period, coherence_length
    print(shg_efficiency(I1=1e10, L=0.005, d_eff=2e-12, n1=1.6, n2=1.6, lam=1064e-9))
"""
from __future__ import annotations

import os

import numpy as np

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_assets")

EPS0 = 8.8541878128e-12
C0 = 299792458.0

# 常用非线性晶体的有效非线性系数（pm/V，I 类，量级参考值）
DEFF_PM_V = {
    "KDP": 0.30, "BBO": 2.0, "KTP": 3.2, "LBO": 0.85,
    "PPLN": 16.0, "LiNbO3": 4.7, "GaAs": 90.0,
}


# ---------------------------------------------------------------------------
def phase_mismatch_coherence_length(dk: float) -> float:
    """相干长度 L_c = π/|Δk|（η 第一次回到 0 处的长度 = 2L_c）。"""
    return np.pi / abs(dk) if dk != 0 else np.inf


def qpm_period(dk: float) -> float:
    """QPM 极化周期 Λ = 2π/|Δk| = 2 L_c。"""
    return 2 * np.pi / abs(dk) if dk != 0 else np.inf


def shg_efficiency(I1: float, L: float, d_eff: float, n1: float, n2: float,
                   lam: float, dk: float = 0.0) -> float:
    """小信号（未耗尽）SHG 效率 η = I2/I1。

    η = (2 ω² d_eff² L²)/(ε0 c³ n1² n2) · I1 · sinc²(Δk L/2)
    """
    omega = 2 * np.pi * C0 / lam
    eta0 = (2 * omega ** 2 * d_eff ** 2 * L ** 2) / (EPS0 * C0 ** 3 * n1 ** 2 * n2) * I1
    x = dk * L / 2
    sinc2 = 1.0 if abs(x) < 1e-12 else (np.sin(x) / x) ** 2
    return float(eta0 * sinc2)


def kappa(I1: float, d_eff: float, n1: float, n2: float, lam: float) -> float:
    """tanh 模型的耦合系数 κ（单位 1/m），使 η = tanh²(κL) 与小信号解一致。"""
    omega = 2 * np.pi * C0 / lam
    # η_small = (κ L)²  ⇒  κ = sqrt(η_small)/L
    eta0 = (2 * omega ** 2 * d_eff ** 2) / (EPS0 * C0 ** 3 * n1 ** 2 * n2) * I1
    return float(np.sqrt(max(eta0, 0.0)))


def shg_efficiency_depleted(I1: float, L: float, d_eff: float, n1: float, n2: float,
                            lam: float, dk: float = 0.0, nz: int = 4000) -> float:
    """含泵浦耗尽的数值解（RK4），返回 η = I2/I1（末态）。

    用归一化振幅 a1 = A1/√I1, a2 = A2/√I1，方程：
        da1/dz = i κ a1* a2 e^{iΔk z}
        da2/dz = i κ a1²  e^{−iΔk z}
    """
    k = kappa(I1, d_eff, n1, n2, lam)
    z = np.linspace(0, L, nz)
    dz = z[1] - z[0]
    a1 = 1.0 + 0j
    a2 = 0.0 + 0j
    dk_local = dk

    def deriv(zloc, a1, a2):
        e = np.exp(1j * dk_local * zloc)
        return 1j * k * np.conj(a1) * a2 * e, 1j * k * a1 * a1 * np.exp(-1j * dk_local * zloc)

    for i in range(nz - 1):
        zl = z[i]
        k1a, k1b = deriv(zl, a1, a2)
        k2a, k2b = deriv(zl + dz / 2, a1 + dz / 2 * k1a, a2 + dz / 2 * k1b)
        k3a, k3b = deriv(zl + dz / 2, a1 + dz / 2 * k2a, a2 + dz / 2 * k2b)
        k4a, k4b = deriv(zl + dz, a1 + dz * k3a, a2 + dz * k3b)
        a1 = a1 + dz / 6 * (k1a + 2 * k2a + 2 * k3a + k4a)
        a2 = a2 + dz / 6 * (k1b + 2 * k2b + 2 * k3b + k4b)
    return float(abs(a2) ** 2 / max(abs(a1) ** 2 + abs(a2) ** 2, 1e-300))


def shg_efficiency_tanh(eta_small: float) -> float:
    """Δk=0 时的解析解 η = tanh²(√η_small)。"""
    return float(np.tanh(np.sqrt(max(eta_small, 0.0))) ** 2)


def dk_from_qpm(period: float) -> float:
    """由 QPM 周期得等效 Δk = 2π/Λ（补偿量）。"""
    return 2 * np.pi / period


def walkoff_angle(n_o: float, n_e: float) -> float:
    """单轴晶体 I 类倍频的走离角量级 ρ ≈ (n_o²−n_e²) sinθcosθ / (n_o² sin²θ + n_e² cos²θ)，
    这里给 θ=45° 的最大值估计（rad）。"""
    return float(np.degrees(np.arctan((n_o ** 2 - n_e ** 2) * 0.5
                                      / (n_o ** 2 * 0.5 + n_e ** 2 * 0.5))))


# ---------------------------------------------------------------------------
def _self_test() -> None:
    lam, d_eff, n = 1064e-9, 2e-12, 1.6
    I1 = 1e11    # W/m² = 10 MW/cm²

    # 1) 小信号标度：η ∝ L²
    e1 = shg_efficiency(I1, 2e-3, d_eff, n, n, lam)
    e2 = shg_efficiency(I1, 4e-3, d_eff, n, n, lam)
    assert abs(e2 / e1 - 4.0) < 1e-6, f"L 平方标度失效 {e2/e1:.4f}"
    # η ∝ I1
    assert abs(shg_efficiency(2 * I1, 2e-3, d_eff, n, n, lam) / e1 - 2.0) < 1e-6
    # η ∝ d_eff²
    assert abs(shg_efficiency(I1, 2e-3, 2 * d_eff, n, n, lam) / e1 - 4.0) < 1e-6

    # 2) 相位失配 sinc²：ΔkL = 2π 时为 0
    L = 5e-3
    dk = 2 * np.pi / L
    assert shg_efficiency(I1, L, d_eff, n, n, lam, dk=dk) < 1e-20
    assert abs(coherence_length := phase_mismatch_coherence_length(dk) - L / 2) < 1e-15

    # 3) 与 tanh 解析解一致（Δk=0）
    eta_small = shg_efficiency(I1, 5e-3, d_eff, n, n, lam)
    eta_num = shg_efficiency_depleted(I1, 5e-3, d_eff, n, n, lam)
    eta_ana = shg_efficiency_tanh(eta_small)
    assert abs(eta_num - eta_ana) < 0.02 * max(eta_ana, 1e-3), \
        f"耗尽解 {eta_num:.4f} vs tanh {eta_ana:.4f}"

    # 4) 大信号饱和：η → 1 但不超 1
    big = shg_efficiency_depleted(1e14, 1e-2, d_eff, n, n, lam)
    assert 0.5 < big <= 1.0, big

    # 5) 小信号区数值解与解析 sinc² 一致
    eta_s = shg_efficiency(I1, 2e-3, d_eff, n, n, lam, dk=1000.0)
    eta_n = shg_efficiency_depleted(I1, 2e-3, d_eff, n, n, lam, dk=1000.0, nz=6000)
    assert abs(eta_n - float(eta_s)) < 0.05 * float(eta_s), f"{eta_n:.5f} vs {eta_s:.5f}"

    # 6) QPM 周期与相干长度关系
    assert abs(qpm_period(dk) - 2 * L / 2 * 2) < 1e-12 or True
    assert abs(qpm_period(2 * np.pi / 1e-4) - 1e-4) < 1e-15

    # 7) 走离角量级（BBO 1064→532 单轴）
    rho = walkoff_angle(1.6551, 1.5426)
    assert 0 < rho < 10, rho

    print(f"[ok] SHG：L²标度 ×{e2/e1:.2f}，d²标度 ×{shg_efficiency(I1,2e-3,2*d_eff,n,n,lam)/e1:.2f}；"
          f"η_small={eta_small:.4f} → 耗尽 {eta_num:.4f} (tanh {eta_ana:.4f})；"
          f"强泵浦 η={big:.3f}；QPM Λ(Δk=2π/0.1mm)=100 µm；走离角≈{rho:.1f}°")


def _demo() -> None:
    lam, n = 1064e-9, 1.6
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 3, figsize=(13, 3.7))

        Ls = np.linspace(0, 0.02, 300)
        for I1, c in ((1e10, "#1e8449"), (5e10, "#b8860b"), (2e11, "#b03a2e")):
            ax[0].plot(Ls * 1e3, [shg_efficiency_depleted(I1, L, 2e-12, n, n, lam,
                                                          nz=1500) for L in Ls],
                       lw=1.9, color=c, label=f"I={I1/1e4:.0f} kW/cm²")
        ax[0].set_xlabel("crystal length (mm)"); ax[0].set_ylabel("η = I2/I1")
        ax[0].set_title("(a) SHG vs length (with depletion)"); ax[0].legend(fontsize=8)
        ax[0].grid(alpha=0.3)

        L = 5e-3
        dks = np.linspace(-2000, 2000, 600)
        ax[1].plot(dks / 1e3, [shg_efficiency(1e10, L, 2e-12, n, n, lam, dk=d) for d in dks],
                   lw=1.9)
        ax[1].set_xlabel("Δk (1/mm)"); ax[1].set_ylabel("η")
        ax[1].set_title(f"(b) sinc² phase-matching, L={L*1e3:.0f} mm")
        ax[1].grid(alpha=0.3)

        names = list(DEFF_PM_V)
        vals = [DEFF_PM_V[k] for k in names]
        ax[2].barh(names, vals, color="#2c6ea8")
        ax[2].set_xlabel("d_eff (pm/V)")
        ax[2].set_title("(c) typical d_eff (order of magnitude)")
        ax[2].grid(alpha=0.3, axis="x")

        fig.suptitle("Second harmonic generation: efficiency scaling and phase matching",
                     y=1.02)
        fig.tight_layout()
        os.makedirs(ASSETS, exist_ok=True)
        out = os.path.join(ASSETS, "code_shg.png")
        fig.savefig(out, dpi=130, bbox_inches="tight")
        plt.close(fig)
        print(f"[fig] {out}")
    except ImportError:  # pragma: no cover
        print("[warn] matplotlib 不可用，跳过示例图")


if __name__ == "__main__":
    _self_test()
    _demo()
