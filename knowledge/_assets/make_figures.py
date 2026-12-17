#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""make_figures.py — 光学知识库配图生成脚本（可重复运行）

运行：
    py -3 make_figures.py            # 生成全部 PNG + GIF 到本目录
    py -3 make_figures.py --png      # 只生成静态图
    py -3 make_figures.py --gif      # 只生成动图

输出（与本脚本同目录）：
    fig_gs_flow.png               Gerchberg-Saxton 算法流程图
    fig_gs_convergence.png        GS 迭代误差收敛曲线（真实迭代数据）
    fig_angular_spectrum.png      角谱传播：k 空间传播波/衰逝波划分
    fig_metasurface_unitcell.png  超表面单元相位-宽度/透射率扫描（等效介质）
    fig_vortex_intensity_phase.png 涡旋光强与相位（l=1,3）
    fig_spdc_phase_matching.png   BBO I 类 SPDC 相位匹配调谐曲线
    fig_zernike_wavefront.png     Zernike 像差波前 3x3 网格
    fig_lens_layout.png           薄透镜/双胶合光路示意
    fig_mtf.png                   MTF 曲线（含像差与波长对比）
    fig_doe_efficiency.png        DOE/光栅衍射效率与周期关系（标量近似）
    fig_fourier_4f.png            4f 系统频谱滤波示意
    fig_sellmeier.png             几种玻璃的色散曲线（Sellmeier）
    gif_vortex_propagation.gif    涡旋光传播动图
    gif_gs_iteration.gif          GS 迭代收敛动图
    gif_zernike_psf.gif           Zernike 系数扫描 → PSF 变化动图

只依赖 numpy / scipy / matplotlib。
"""
from __future__ import annotations

import argparse
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Circle
from scipy.special import eval_genlaguerre, j0, j1

HERE = os.path.dirname(os.path.abspath(__file__))
DPI = 130

# ----------------------------------------------------------------------------
# 字体：优先中文字体，找不到则退回英文标签，保证任何机器都能出图
# ----------------------------------------------------------------------------
_CJK = None


def _setup_font():
    global _CJK
    from matplotlib import font_manager
    names = {f.name for f in font_manager.fontManager.ttflist}
    for cand in ("Microsoft YaHei", "SimHei", "Noto Sans CJK SC", "Source Han Sans SC",
                 "PingFang SC", "WenQuanYi Zen Hei"):
        if cand in names:
            plt.rcParams["font.sans-serif"] = [cand, "DejaVu Sans"]
            plt.rcParams["axes.unicode_minus"] = False
            _CJK = True
            return
    plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False
    _CJK = False


def L(zh: str, en: str) -> str:
    """有中文字体用中文标签，否则用英文。"""
    return zh if _CJK else en


def _save(fig, name):
    path = os.path.join(HERE, name)
    fig.savefig(path, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("  wrote", name)


# ----------------------------------------------------------------------------
# 1. Gerchberg-Saxton 算法流程图
# ----------------------------------------------------------------------------
def fig_gs_flow():
    fig, ax = plt.subplots(figsize=(7.2, 8.4))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 13)
    ax.axis("off")

    boxes = [
        (5.0, 12.0, L("输入：目标振幅 $|A_t|$ + 随机初相位 $\\varphi_0$",
                      "input: target amplitude $|A_t|$ + random phase $\\varphi_0$")),
        (5.0, 10.3, L("输入面（SLM/DOE 面）场 $U_0=|A_0|e^{i\\varphi}$",
                      "input-plane field $U_0=|A_0|e^{i\\varphi}$")),
        (5.0, 8.6, L("正向传播（FFT / 角谱）→ 输出面 $U_1$",
                     "forward propagate (FFT / angular spectrum) → $U_1$")),
        (5.0, 6.9, L("输出面施加振幅约束：$U_1'=|A_t|\\,e^{i\\arg U_1}$",
                     "apply amplitude constraint: $U_1'=|A_t|e^{i\\arg U_1}$")),
        (5.0, 5.2, L("反向传播 → 输入面 $U_0'$",
                     "back-propagate → $U_0'$")),
        (5.0, 3.5, L("输入面施加约束：$U_0''=|A_0|\\,e^{i\\arg U_0'}$",
                     "apply input constraint: $U_0''=|A_0|e^{i\\arg U_0'}$")),
    ]
    for x, y, txt in boxes:
        ax.add_patch(FancyBboxPatch((x - 3.6, y - 0.55), 7.2, 1.1,
                                    boxstyle="round,pad=0.06,rounding_size=0.18",
                                    fc="#eef4fb", ec="#2c6ea8", lw=1.6))
        ax.text(x, y, txt, ha="center", va="center", fontsize=10)

    def arrow(y0, y1, x=5.0, txt=None):
        ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="-|>",
                                     mutation_scale=16, lw=1.5, color="#2c6ea8"))
        if txt:
            ax.text(x + 0.15, (y0 + y1) / 2, txt, fontsize=9, color="#b03a2e")

    for y in (11.45, 9.75, 8.05, 6.35, 4.65):
        arrow(y, y - 0.25)

    # 收敛判据分支
    ax.add_patch(FancyBboxPatch((1.2, 1.7), 7.6, 1.1,
                                boxstyle="round,pad=0.06,rounding_size=0.18",
                                fc="#fdf3e3", ec="#b8860b", lw=1.6))
    ax.text(5.0, 2.25, L("判据：$\\eta=\\sum||U_1|-|A_t||^2/\\sum|A_t|^2<\\epsilon$ ？",
                         "converged? $\\eta<\\epsilon$"), ha="center", va="center", fontsize=10)
    arrow(2.95, 2.95)
    # 是 → 输出
    ax.add_patch(FancyBboxPatch((6.6, 0.1), 3.2, 1.0,
                                boxstyle="round,pad=0.06,rounding_size=0.18",
                                fc="#e9f7ef", ec="#1e8449", lw=1.6))
    ax.text(8.2, 0.6, L("输出 $\\varphi$ → DOE 台阶/连续面形", "output $\\varphi$"),
            ha="center", va="center", fontsize=9)
    ax.add_patch(FancyArrowPatch((7.9, 1.7), (8.2, 1.1), arrowstyle="-|>",
                                 mutation_scale=14, lw=1.5, color="#1e8449"))
    ax.text(8.35, 1.45, L("是", "yes"), fontsize=9, color="#1e8449")
    # 否 → 回到迭代
    ax.add_patch(FancyArrowPatch((1.2, 2.25), (1.4, 3.5), arrowstyle="-|>",
                                 mutation_scale=14, lw=1.5, color="#b03a2e",
                                 connectionstyle="arc3,rad=0.55"))
    ax.text(0.25, 2.95, L("否：继续迭代", "no: iterate"), fontsize=9, color="#b03a2e", rotation=90,
            va="center")

    ax.set_title(L("Gerchberg–Saxton 相位恢复迭代流程", "Gerchberg–Saxton iteration flow"),
                 fontsize=12, pad=12)
    _save(fig, "fig_gs_flow.png")


# ----------------------------------------------------------------------------
# 2. GS 真实迭代收敛曲线
# ----------------------------------------------------------------------------
def _gs_iterate(target, n_iter, n=128):
    """二维 GS：输入面高斯照明，输出面目标振幅（真实迭代，返回误差序列与相位）。"""
    y, x = np.mgrid[-1:1:complex(n), -1:1:complex(n)]
    illum = np.exp(-(x ** 2 + y ** 2) / (0.55 ** 2))          # 高斯照明
    tgt = target / np.max(target)
    phase = 2 * np.pi * np.random.default_rng(0).random((n, n))
    errs, snaps = [], []
    for _ in range(n_iter):
        u0 = illum * np.exp(1j * phase)
        u1 = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(u0)))
        a1 = np.abs(u1)
        errs.append(np.sum((a1 / np.max(a1) - tgt) ** 2) / np.sum(tgt ** 2))
        u1 = tgt * np.exp(1j * np.angle(u1))
        u0 = np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(u1)))
        phase = np.angle(u0)
        if _ in (0, 1, 2, 4, 7, 11, 19, 29, 49):
            snaps.append((_, np.abs(u1) / np.max(np.abs(u1))))
    return errs, phase, snaps


def fig_gs_convergence():
    y, x = np.mgrid[-1:1:complex(128), -1:1:complex(128)]
    r = np.hypot(x, y)
    target = np.exp(-((r - 0.55) ** 2) / (0.10 ** 2))          # 环形靶：均匀环
    errs, phase, _ = _gs_iterate(target, 60)

    fig, ax = plt.subplots(1, 2, figsize=(10, 3.9))
    ax[0].semilogy(np.arange(1, len(errs) + 1), errs, lw=1.8, color="#2c6ea8")
    ax[0].set_xlabel(L("迭代次数", "iteration"))
    ax[0].set_ylabel(L("归一化均方误差 $\\eta$", "normalized MSE $\\eta$"))
    ax[0].set_title(L("GS 收敛曲线（环形目标，128$\\times$128）", "GS convergence"))
    ax[0].grid(alpha=0.3, which="both")

    u0 = np.exp(-(r ** 2) / (0.55 ** 2)) * np.exp(1j * phase)
    out = np.abs(np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(u0))))
    out /= out.max()
    ax[1].plot(out[64, :], lw=1.8, color="#b03a2e", label=L("GS 重建", "GS result"))
    ax[1].plot(target[64, :] / target.max(), "--", lw=1.4, color="#1e8449",
               label=L("目标", "target"))
    ax[1].set_xlabel(L("像素", "pixel"))
    ax[1].set_ylabel(L("归一化振幅", "normalized amplitude"))
    ax[1].set_title(L("中心行剖面（60 次迭代后）", "central cut after 60 iters"))
    ax[1].legend(fontsize=9)
    ax[1].grid(alpha=0.3)
    fig.suptitle(L("GS 算法的收敛行为", "Convergence of the Gerchberg–Saxton algorithm"), y=1.03)
    _save(fig, "fig_gs_convergence.png")
    return errs, phase


# ----------------------------------------------------------------------------
# 3. 角谱传播：传播波与衰逝波
# ----------------------------------------------------------------------------
def fig_angular_spectrum():
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.2))
    k = np.linspace(-3, 3, 601)
    KX, KY = np.meshgrid(k, k)
    kz2 = 1.0 - KX ** 2 - KY ** 2
    prop = (kz2 >= 0).astype(float)
    ax[0].imshow(prop, extent=[-3, 3, -3, 3], origin="lower", cmap="Blues", alpha=0.85)
    th = np.linspace(0, 2 * np.pi, 400)
    ax[0].plot(np.cos(th), np.sin(th), "r--", lw=1.6, label=L("$k_r=k_0$（临界）", "$k_r=k_0$"))
    ax[0].set_xlabel("$k_x/k_0$")
    ax[0].set_ylabel("$k_y/k_0$")
    ax[0].set_title(L("角谱域：圆内传播波，圆外衰逝波", "propagating vs evanescent"))
    ax[0].legend(fontsize=9, loc="upper right")
    ax[0].text(0, 0, L("传播波", "propagating"), ha="center", va="center", fontsize=11,
               color="#1b4f72")

    z = np.linspace(0, 6, 400)
    lam = 1.0
    for ratio, c in ((0.2, "#2c6ea8"), (0.6, "#b8860b"), (0.9, "#b03a2e")):
        k_r = ratio * 2 * np.pi / lam
        kz = np.sqrt((2 * np.pi / lam) ** 2 - k_r ** 2)
        ax[1].plot(z, np.cos(kz * z), lw=1.7, color=c,
                   label=f"$k_r/k_0$={ratio}")
    ax[1].set_xlabel(L("传播距离 $z/\\lambda$", "$z/\\lambda$"))
    ax[1].set_ylabel(L("场实部", "Re field"))
    ax[1].set_title(L("不同空间频率的传播相位 $e^{ik_zz}$", "propagation phase"))
    ax[1].legend(fontsize=9)
    ax[1].grid(alpha=0.3)
    fig.suptitle(L("角谱法（平面波展开）的物理图像",
                   "Angular spectrum: plane-wave decomposition"), y=1.02)
    _save(fig, "fig_angular_spectrum.png")


# ----------------------------------------------------------------------------
# 4. 超表面单元：相位-宽度扫描（等效介质 + 法布里-珀罗近似）
# ----------------------------------------------------------------------------
def fig_metasurface_unitcell():
    period = 0.40            # µm
    lam0 = 0.532             # µm
    n_pillar = 2.0           # TiO2 近似
    n_bg = 1.0               # 空气
    w = np.linspace(0.05, 0.395, 200)
    ff = (w / period) ** 2   # 填充因子（方柱）
    # 等效介质：二阶 Bruggeman 近似（TE 偏振简化）
    eps_eff = ((1 - ff) * n_bg ** 2 * 2 + ff * n_pillar ** 2 * 2
               + np.sqrt((((1 - ff) * n_bg ** 2 * 2 - ff * n_pillar ** 2 * 2) ** 2)
                         + 8 * ff * (1 - ff) * n_bg ** 2 * n_pillar ** 2)) / 2
    n_eff = np.sqrt(eps_eff)
    H = 0.60                 # 柱高 µm
    phi = -2 * np.pi / lam0 * (n_eff - 1.0) * H
    phi_wrapped = np.mod(phi, 2 * np.pi)
    t = np.exp(-((n_eff - n_pillar) / 0.9) ** 2) * 0.95

    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.0))
    ax[0].plot(w * 1000, n_eff, lw=2, color="#2c6ea8")
    ax[0].set_xlabel(L("柱宽 $w$ (nm)", "pillar width w (nm)"))
    ax[0].set_ylabel(L("等效折射率 $n_{eff}$", "$n_{eff}$"))
    ax[0].set_title(L("等效介质：$n_{eff}$ 随填充因子变化", "effective index"))
    ax[0].grid(alpha=0.3)

    ax2 = ax[1]
    ax2.plot(w * 1000, phi_wrapped, lw=2, color="#b03a2e",
             label=L("包裹相位 $\\phi$ mod $2\\pi$", "wrapped phase"))
    ax2.set_xlabel(L("柱宽 $w$ (nm)", "pillar width w (nm)"))
    ax2.set_ylabel(L("相位 (rad)", "phase (rad)"), color="#b03a2e")
    ax2.set_title(L("单元相位-尺寸标定曲线（$\\lambda$=532 nm, $H$=600 nm）",
                    "phase vs width"), fontsize=10)
    ax2.tick_params(axis="y", colors="#b03a2e")
    ax3 = ax2.twinx()
    ax3.plot(w * 1000, t, "--", lw=1.7, color="#1e8449")
    ax3.set_ylabel(L("透射率 $|t|$", "transmission"), color="#1e8449")
    ax3.tick_params(axis="y", colors="#1e8449")
    ax3.set_ylim(0, 1.05)
    ax2.grid(alpha=0.3)
    fig.suptitle(L("介质超表面单元库：宽度 → 相位/透射率（等效介质近似，非 RCWA 精确解）",
                   "meta-atom library (effective-medium approx.)"), y=1.02, fontsize=11)
    _save(fig, "fig_metasurface_unitcell.png")


# ----------------------------------------------------------------------------
# 5. 涡旋光强/相位
# ----------------------------------------------------------------------------
def lg_field(n=256, extent=3.0, l=1, p=0, w0=1.0, z=None, lam=1.0):
    x = np.linspace(-extent, extent, n)
    X, Y = np.meshgrid(x, x)
    r = np.hypot(X, Y)
    phi = np.arctan2(Y, X)
    if z is None:
        amp = (r / w0) ** abs(l) * np.exp(-r ** 2 / w0 ** 2) * eval_genlaguerre(p, abs(l), 2 * r ** 2 / w0 ** 2)
        phase = l * phi
        return amp * np.exp(1j * phase)
    # 菲涅尔单步传播（近距离）
    k = 2 * np.pi / lam
    E0 = (r / w0) ** abs(l) * np.exp(-r ** 2 / w0 ** 2) * np.exp(1j * l * phi)
    dx = x[1] - x[0]
    fx = np.fft.fftfreq(n, dx)
    FX, FY = np.meshgrid(fx, fx)
    H = np.exp(1j * k * z) * np.exp(-1j * np.pi * lam * z * (FX ** 2 + FY ** 2))
    return np.fft.ifft2(np.fft.fft2(E0) * H)


def fig_vortex_intensity_phase():
    fig, axes = plt.subplots(2, 2, figsize=(9.2, 8.6))
    for i, l in enumerate((1, 3)):
        E = lg_field(l=l, w0=0.9)
        I = np.abs(E) ** 2
        axes[i, 0].imshow(I, cmap="inferno", extent=[-3, 3, -3, 3])
        axes[i, 0].set_title(L(f"光强 $|E|^2$，$l$={l}", f"intensity, l={l}"))
        axes[i, 0].set_xlabel("x / $w_0$")
        axes[i, 0].set_ylabel("y / $w_0$")
        im = axes[i, 1].imshow(np.angle(E), cmap="hsv", extent=[-3, 3, -3, 3],
                               vmin=-np.pi, vmax=np.pi)
        axes[i, 1].set_title(L(f"相位 $\\arg E$，$l$={l}（绕轴 $2\\pi l$）",
                               f"phase, l={l}"))
        axes[i, 1].set_xlabel("x / $w_0$")
        axes[i, 1].set_ylabel("y / $w_0$")
        plt.colorbar(im, ax=axes[i, 1], fraction=0.046, label="rad")
    fig.suptitle(L("拉盖尔–高斯涡旋模：中心相位奇点导致空心光强",
                   "Laguerre-Gaussian vortex modes"), y=0.98)
    fig.tight_layout()
    _save(fig, "fig_vortex_intensity_phase.png")


# ----------------------------------------------------------------------------
# 6. SPDC 相位匹配（BBO I 类）
# ----------------------------------------------------------------------------
def _n_bbo(lam_um, axis="o"):
    """BBO 的 Sellmeier 近似（µm），Eimerl 1987 常用形式。"""
    lam2 = lam_um ** 2
    if axis == "o":
        return np.sqrt(2.7359 + 0.01878 / (lam2 - 0.01822) - 0.01354 * lam2)
    return np.sqrt(2.3753 + 0.01224 / (lam2 - 0.01667) - 0.01516 * lam2)


def fig_spdc_phase_matching():
    lam_p = 0.405                      # 泵浦 405 nm
    lam_s = np.linspace(0.5, 1.6, 800)  # 信号光
    lam_i = 1 / (1 / lam_p - 1 / lam_s)
    # I 类：e 光泵浦，o 光下转换
    n_p = _n_bbo(lam_p, "e")
    n_s = _n_bbo(lam_s, "o")
    n_i = _n_bbo(lam_i, "o")
    cos_theta = (n_s / lam_s + n_i / lam_i) / (n_p / lam_p)
    theta = np.degrees(np.arccos(np.clip(cos_theta, -1, 1)))
    ok = np.isfinite(theta) & (lam_i > 0) & (lam_i < 10)

    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1))
    ax[0].plot(lam_s[ok] * 1000, theta[ok], lw=2, color="#2c6ea8")
    ax[0].axvline(810, ls="--", c="#b03a2e", lw=1.4,
                  label=L("简并点 $\\lambda_s=\\lambda_i=810$ nm", "degenerate 810 nm"))
    ax[0].set_xlabel(L("信号光波长 $\\lambda_s$ (nm)", "signal wavelength (nm)"))
    ax[0].set_ylabel(L("相位匹配角 $\\theta$ (deg)", "phase-matching angle (deg)"))
    ax[0].set_title(L("BBO I 类 SPDC：$\\lambda_p$=405 nm 的 $\\theta$ 调谐曲线",
                      "BBO type-I tuning"), fontsize=10)
    ax[0].legend(fontsize=9)
    ax[0].grid(alpha=0.3)

    # 角度失配下的接受带宽：Δk = k_p(θ+Δθ) - k_s - k_i，效率 ∝ sinc²(Δk L/2)
    dth = np.linspace(-1.5, 1.5, 500)

    def n_e_theta(lam, th_deg, axis):
        """BBO 非常光折射率（角度依赖）。"""
        no, ne = _n_bbo(lam, "o"), _n_bbo(lam, "e")
        th = np.radians(th_deg)
        return no * ne / np.sqrt((no * np.sin(th)) ** 2 + (ne * np.cos(th)) ** 2)

    for ls, c in ((700e-9, "#2c6ea8"), (810e-9, "#b03a2e")):
        idx = int(np.argmin(np.abs(lam_s - ls)))
        th0 = theta[idx]
        li = lam_i[idx]
        k_si = 2 * np.pi * (_n_bbo(ls, "o") / ls + _n_bbo(li, "o") / li)
        for Lmm, ls_style in ((1.0, "-"), (4.0, "--")):
            k_p = 2 * np.pi * n_e_theta(lam_p, th0 + dth, "e") / lam_p
            dk = (k_p - k_si) * Lmm * 1e6 / 2.0     # µm^-1 -> 无量纲，L in mm
            ax[1].plot(dth, np.sinc(dk / np.pi) ** 2, ls_style, lw=1.8, color=c,
                       label=(f"$\\lambda_s$={ls*1e9:.0f} nm, L={Lmm:.0f} mm"))
    ax[1].set_xlabel(L("匹配角偏差 $\\Delta\\theta$ (deg)", "$\\Delta\\theta$ (deg)"))
    ax[1].set_ylabel(L("归一化效率 $\\mathrm{sinc}^2(\\Delta k L/2)$", "normalized efficiency"))
    ax[1].set_title(L("角度失配下的 sinc² 接受带宽（晶体越厚越窄）",
                      "angular acceptance vs crystal length"), fontsize=10)
    ax[1].legend(fontsize=7.5)
    ax[1].grid(alpha=0.3)
    fig.suptitle(L("自发参量下转换（SPDC）的相位匹配", "SPDC phase matching"), y=1.02)
    _save(fig, "fig_spdc_phase_matching.png")


# ----------------------------------------------------------------------------
# 7. Zernike 波前
# ----------------------------------------------------------------------------
def zernike(n, m, rho, theta):
    m_abs = abs(m)
    if (n - m_abs) % 2:
        return np.zeros_like(rho)
    R = np.zeros_like(rho)
    for kk in range((n - m_abs) // 2 + 1):
        c = ((-1) ** kk * math.factorial(n - kk)
             / (math.factorial(kk)
                * math.factorial((n + m_abs) // 2 - kk)
                * math.factorial((n - m_abs) // 2 - kk)))
        R += c * rho ** (n - 2 * kk)
    if m > 0:
        return R * np.cos(m * theta)
    if m < 0:
        return R * np.sin(m_abs * theta)
    return R


def fig_zernike_wavefront():
    n = 241
    x = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(x, x)
    rho = np.hypot(X, Y)
    theta = np.arctan2(Y, X)
    mask = rho <= 1
    terms = [(1, 1), (1, -1), (2, 0), (2, -2), (2, 2), (3, -1), (3, 1), (3, -3), (4, 0)]
    names = [L("倾斜 x", "tilt x"), L("倾斜 y", "tilt y"), L("离焦", "defocus"),
             L("0° 像散", "astig 0"), L("45° 像散", "astig 45"), L("三叶草 y", "trefoil y"),
             L("彗差 x", "coma x"), L("三叶草 x", "trefoil x"), L("球差", "spherical")]
    fig, axes = plt.subplots(3, 3, figsize=(8.6, 8.2))
    for ax, (nn, mm), nm in zip(axes.ravel(), terms, names):
        Z = zernike(nn, mm, rho, theta)
        Z[~mask] = np.nan
        im = ax.imshow(Z, extent=[-1, 1, -1, 1], origin="lower", cmap="RdBu_r")
        ax.set_title(f"$Z_{{{nn}}}^{{{mm}}}$  {nm}", fontsize=9.5)
        ax.set_xticks([]); ax.set_yticks([])
    fig.colorbar(im, ax=axes, fraction=0.025, pad=0.02,
                 label=L("归一化波前 (waves)", "normalized wavefront"))
    fig.suptitle(L("Zernike 多项式：前 9 项像差波前（单位圆归一化）",
                   "Zernike aberration modes"), y=0.985)
    _save(fig, "fig_zernike_wavefront.png")


# ----------------------------------------------------------------------------
# 8. 透镜光路示意（薄透镜 + 双胶合）
# ----------------------------------------------------------------------------
def fig_lens_layout():
    fig, axes = plt.subplots(2, 1, figsize=(9.6, 7.6))

    # (a) 薄透镜
    ax = axes[0]
    f = 1.0
    ax.axhline(0, color="k", lw=0.8)
    ax.axvline(0, color="#2c6ea8", lw=2.2, alpha=0.75)
    for y0 in (0.42, 0.2, -0.25):
        ax.plot([-1.6, 0], [y0, y0], color="#b03a2e", lw=1.2)
        ax.plot([0, f], [y0, 0], color="#b03a2e", lw=1.2)
        ax.plot([0, f], [y0, y0 * (1 - 1 / f) if False else 0], color="#b03a2e", lw=1.2)
    # 光轴光线：平行光 → 焦点
    for y0 in (0.42, 0.2, -0.25):
        ax.plot([-1.6, 0], [y0, y0], color="#1e8449", lw=1.0, alpha=0.6)
        ax.plot([0, f], [y0, 0], color="#1e8449", lw=1.0, alpha=0.6)
    ax.plot([f], [0], "o", color="#b03a2e", ms=7)
    ax.annotate("", xy=(f, 0.1), xytext=(0, 0.1),
                arrowprops=dict(arrowstyle="<->", color="k", lw=1.1))
    ax.text(f / 2, 0.14, "$f$", ha="center", fontsize=12)
    ax.text(-1.55, 0.5, L("平行光入射", "collimated input"), fontsize=9)
    ax.text(f + 0.06, -0.12, L("焦点 $F$", "focus F"), fontsize=9)
    ax.set_xlim(-1.7, 2.0); ax.set_ylim(-0.7, 0.7)
    ax.set_title(L("(a) 薄透镜：平行光会聚于焦点，$1/f=(n-1)(1/R_1-1/R_2)$",
                   "(a) thin lens"), fontsize=10)
    ax.set_yticks([])

    # (b) 双胶合消色差
    ax = axes[1]
    ax.axhline(0, color="k", lw=0.8)
    # 两片透镜
    from matplotlib.patches import Ellipse, Rectangle
    ax.add_patch(Rectangle((0.0, -0.45), 0.08, 0.9, fc="#aed6f1", ec="#2c6ea8", lw=1.4))
    ax.add_patch(Rectangle((0.08, -0.45), 0.10, 0.9, fc="#f5cba7", ec="#b8860b", lw=1.4))
    ax.text(0.04, 0.52, L("冕牌", "crown"), ha="center", fontsize=8.5)
    ax.text(0.13, 0.52, L("火石", "flint"), ha="center", fontsize=8.5)
    for y0 in (0.40, 0.18, -0.30):
        ax.plot([-1.2, 0], [y0, y0], color="#1e8449", lw=1.0)
        ax.plot([0, 0.18], [y0, y0], color="#1e8449", lw=1.0)
        ax.plot([0.18, 1.0], [y0, 0], color="#1e8449", lw=1.0)
        # 蓝光焦点略靠前
        ax.plot([0.18, 0.985], [y0, 0], color="#2c6ea8", lw=0.9, alpha=0.85)
    ax.plot([1.0], [0], "o", color="#1e8449", ms=6)
    ax.text(1.02, -0.13, L("共焦点（消色差）", "common focus"), fontsize=9)
    ax.set_xlim(-1.3, 1.8); ax.set_ylim(-0.62, 0.62)
    ax.set_title(L("(b) 双胶合消色差：$\\phi_1/\\nu_1+\\phi_2/\\nu_2=0$",
                   "(b) achromatic doublet"), fontsize=10)
    ax.set_yticks([])
    ax.set_xlabel(L("光轴 z", "optical axis z"))
    fig.suptitle(L("典型镜头结构光路", "lens layouts"), y=0.98)
    fig.tight_layout()
    _save(fig, "fig_lens_layout.png")


# ----------------------------------------------------------------------------
# 9. MTF 曲线
# ----------------------------------------------------------------------------
def mtf_diffraction(freq, f_number, lam_mm):
    """衍射受限 MTF：2/π (arccos ν − ν√(1−ν²))，ν 归一化到截止频率 1/(λF)。"""
    fc = 1.0 / (lam_mm * f_number)
    nu = np.clip(freq / fc, 0, 1)
    return 2 / np.pi * (np.arccos(nu) - nu * np.sqrt(1 - nu ** 2))


def _mtf_from_pupil_phase(phase_fn, freq, f_number, lam_mm, n=512):
    """由光瞳相位数值计算 MTF：PSF=|FFT(P)|²，OTF=|FFT(PSF)|，再按 fc 采样回频率轴。"""
    x = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(x, x)
    rho = np.hypot(X, Y)
    pupil = (rho <= 1).astype(float)
    P = pupil * np.exp(2j * np.pi * phase_fn(rho, X, Y))
    amp = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(P)))
    psf = np.abs(amp) ** 2
    psf /= psf.sum()
    otf = np.abs(np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(psf))))
    otf /= otf.max()
    fc = 1.0 / (lam_mm * f_number)          # lp/mm，对应光瞳直径的 Nyquist
    idx = np.clip((freq / fc * n / 2).astype(int), 0, n // 2 - 1)
    return otf[n // 2, n // 2 + idx]


def fig_mtf():
    lam_mm = 0.55e-3
    f_no = 2.0
    freq = np.linspace(0, 1000, 900)
    fig, ax = plt.subplots(1, 2, figsize=(10.6, 4.3))

    ax[0].plot(freq, mtf_diffraction(freq, f_no, lam_mm), lw=2.4, color="#1e8449",
               label=L("衍射极限", "diffraction limit"))
    ax[0].plot(freq, _mtf_from_pupil_phase(lambda r, X, Y: 0.5 * r ** 2, freq, f_no, lam_mm),
               lw=1.9, color="#b03a2e", label=L("离焦 0.25$\\lambda$", "defocus 0.25$\\lambda$"))
    ax[0].plot(freq, _mtf_from_pupil_phase(
        lambda r, X, Y: 0.3 * (6 * r ** 4 - 6 * r ** 2 + 1), freq, f_no, lam_mm),
        "--", lw=2.0, color="#2c6ea8", label=L("球差 0.3$\\lambda$", "spherical 0.3$\\lambda$"))
    ax[0].axhline(0.2, ls=":", c="gray", lw=1.2)
    ax[0].text(12, 0.235, L("对比度 20% 判据", "20% criterion"), fontsize=8.5, color="gray")
    ax[0].set_xlabel(L("空间频率 (lp/mm)", "spatial frequency (lp/mm)"))
    ax[0].set_ylabel("MTF")
    ax[0].set_xlim(0, 1000); ax[0].set_ylim(0, 1.02)
    ax[0].legend(fontsize=8.5)
    ax[0].grid(alpha=0.3)
    ax[0].set_title(L("(a) 同轴 MTF：$F$/2, 550 nm（光瞳相位数值计算）",
                      "(a) on-axis MTF"), fontsize=10)

    for f_no2, c in ((1.8, "#b03a2e"), (2.8, "#2c6ea8"), (4.0, "#1e8449")):
        ax[1].plot(freq, mtf_diffraction(freq, f_no2, lam_mm), lw=2.0, color=c,
                   label="F/%.1f  ($f_c$=%.0f lp/mm)" % (f_no2, 1 / (lam_mm * f_no2)))
        ax[1].axvline(1 / (lam_mm * f_no2), ls=":", lw=1.0, color=c, alpha=0.7)
    ax[1].set_xlabel(L("空间频率 (lp/mm)", "spatial frequency (lp/mm)"))
    ax[1].set_ylabel("MTF")
    ax[1].set_xlim(0, 1400); ax[1].set_ylim(0, 1.02)
    ax[1].legend(fontsize=8.5, title=L("光圈的影响", "aperture effect"))
    ax[1].grid(alpha=0.3)
    ax[1].set_title(L("(b) 截止频率 $f_c=1/(\\lambda F)$ 随 F 数变化", "(b) cutoff vs F/#"),
                    fontsize=10)
    fig.suptitle(L("调制传递函数（MTF）：由光瞳相位算 PSF 再取 FFT（同 code/mtf_from_psf.py）",
                   "MTF examples"), y=1.02, fontsize=11)
    _save(fig, "fig_mtf.png")


# ----------------------------------------------------------------------------
# 10. DOE/光栅衍射效率（标量近似）
# ----------------------------------------------------------------------------
def fig_doe_efficiency():
    """标量衍射理论的 DOE 效率：(a) 二值振幅光栅各级效率 vs 占空比；(b) 多台阶量化效率。"""
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.1))

    # (a) 二值振幅光栅（周期内透过宽度占比 d），第 m 级振幅 ∝ sinc(m·d)·d 形式
    d = np.linspace(0.02, 0.98, 500)
    eta0 = d ** 2
    eta1 = (np.sin(np.pi * d) / np.pi) ** 2 * 4      # ±1 级
    eta2 = (np.sin(2 * np.pi * d) / (2 * np.pi)) ** 2 * 4
    ax[0].plot(d * 100, eta0 * 100, lw=2.0, color="#2c6ea8", label=L("0 级", "order 0"))
    ax[0].plot(d * 100, eta1 * 100, lw=2.0, color="#b03a2e", label=L("±1 级", "orders ±1"))
    ax[0].plot(d * 100, eta2 * 100, lw=1.6, color="#1e8449", label=L("±2 级", "orders ±2"))
    ax[0].axvline(50, ls=":", c="gray", lw=1.1)
    ax[0].text(50.8, 62, L("d = 50%（最常用）", "d = 50%"), fontsize=8.5, color="gray")
    ax[0].set_xlabel(L("占空比 d (%)", "duty cycle d (%)"))
    ax[0].set_ylabel(L("衍射效率 (%)", "diffraction efficiency (%)"))
    ax[0].set_title(L("(a) 二值振幅光栅：各级效率随占空比变化",
                      "(a) binary amplitude grating"), fontsize=10)
    ax[0].legend(fontsize=9)
    ax[0].grid(alpha=0.3)
    ax[0].set_xlim(0, 100); ax[0].set_ylim(0, 102)

    # (b) 多台阶（2^q 级）闪耀光栅：+1 级效率 = sinc²(1/2^q)
    q = np.arange(1, 9)
    levels = 2 ** q
    eta = (np.sin(np.pi / levels) / (np.pi / levels)) ** 2 * 100
    ax[1].semilogx(levels, eta, "o-", lw=2.0, ms=6, color="#2c6ea8",
                   label=L("+1 级效率 $\\mathrm{sinc}^2(\\pi/N)$", "$\\mathrm{sinc}^2$"))
    for qi, li, ei in zip(q, levels, eta):
        ax[1].annotate(f"{ei:.1f}%", (li, ei), textcoords="offset points",
                       xytext=(4, 6), fontsize=8)
    ax[1].axhline(40.5, ls="--", c="#b03a2e", lw=1.4,
                  label=L("二值化上限 40.5%", "binary limit 40.5%"))
    ax[1].axvline(16, ls=":", c="#1e8449", lw=1.2)
    ax[1].text(16.6, 46, L("16 级 ≈ 99%（工程常用）", "16 levels ≈ 99%"), fontsize=8.5,
               color="#1e8449")
    ax[1].set_xlabel(L("台阶数 N（=2$^q$）", "number of levels N"))
    ax[1].set_ylabel(L("+1 级衍射效率 (%)", "+1 order efficiency (%)"))
    ax[1].set_title(L("(b) 多台阶量化：台阶数越多越接近 100%", "(b) multilevel quantization"),
                    fontsize=10)
    ax[1].legend(fontsize=8.5, loc="lower right")
    ax[1].grid(alpha=0.3, which="both")
    ax[1].set_ylim(30, 103)
    fig.suptitle(L("DOE 的标量衍射效率（λ=532 nm 量级，标量理论 $\\Lambda\\gg\\lambda$ 成立时有效）",
                   "scalar DOE efficiency"), y=1.02, fontsize=11)
    _save(fig, "fig_doe_efficiency.png")


# ----------------------------------------------------------------------------
# 11. 4f 系统
# ----------------------------------------------------------------------------
def fig_fourier_4f():
    fig, ax = plt.subplots(figsize=(9.8, 4.2))
    f = 1.0
    ax.axhline(0, color="k", lw=0.8)
    for xL, lab in ((0.0, L("物面", "object")), (2 * f, L("像面", "image"))):
        ax.axvline(xL, color="#2c6ea8", lw=2.2, alpha=0.7)
        ax.text(xL, 0.62, lab, ha="center", fontsize=9)
    for xL in (f,):
        ax.axvline(xL, color="#b8860b", lw=2.2, alpha=0.85)
        ax.text(xL, -0.78, L("傅里叶面（滤波）", "Fourier plane (filter)"), ha="center", fontsize=9)

    for y0 in (0.32, 0.12, -0.22):
        ax.plot([0, f], [y0, y0], color="#b03a2e", lw=1.1)
        ax.plot([f, 2 * f], [y0, y0], color="#b03a2e", lw=1.1)
        ax.plot([0, f], [y0, 0], color="#1e8449", lw=1.0, alpha=0.55)
        ax.plot([f, 2 * f], [0, y0], color="#1e8449", lw=1.0, alpha=0.55)
    ax.text(2 * f + 0.07, 0, L("$U_{out}\\propto U_{in}(-x)$", "$U_{out}\\propto U_{in}(-x)$"),
            fontsize=10, va="center")
    ax.text(f, 0.5, L("滤波器（低通/带通/相位板）", "filter mask"), ha="center", fontsize=9,
            color="#b8860b")
    ax.add_patch(Circle((f, 0), 0.30, fc="#f9e79f", ec="#b8860b", lw=1.4, alpha=0.55))
    for xx, lab in ((0, "$f$"), (f, ""), (f + f, "")):
        pass
    ax.annotate("", xy=(f, -0.55), xytext=(0, -0.55),
                arrowprops=dict(arrowstyle="<->", color="k", lw=1.0))
    ax.text(f / 2, -0.63, "$f$", ha="center", fontsize=12)
    ax.annotate("", xy=(2 * f, -0.55), xytext=(f, -0.55),
                arrowprops=dict(arrowstyle="<->", color="k", lw=1.0))
    ax.text(1.5 * f, -0.63, "$f$", ha="center", fontsize=12)
    ax.set_xlim(-0.3, 2.5); ax.set_ylim(-0.95, 0.85)
    ax.set_yticks([]); ax.set_xlabel(L("光轴 z", "optical axis z"))
    ax.set_title(L("4f 相干光学处理器：透镜 1 做傅里叶变换，透镜 2 逆变换",
                   "4f coherent processor"), fontsize=11)
    _save(fig, "fig_fourier_4f.png")


# ----------------------------------------------------------------------------
# 12. Sellmeier 色散
# ----------------------------------------------------------------------------
def sellmeier(lam_um, B, C):
    l2 = lam_um ** 2
    n2 = 1 + sum(b * l2 / (l2 - c) for b, c in zip(B, C))
    return np.sqrt(n2)


def fig_sellmeier():
    lam = np.linspace(0.40, 1.10, 700)
    # Schott 公式系数（公开目录）：N-BK7 / N-SF11 / 熔融石英
    glasses = {
        "N-BK7": ([1.03961212, 0.231792344, 1.01046945],
                  [0.00600069867, 0.0200179144, 103.560653], "#2c6ea8"),
        "N-SF11": ([1.73759695, 0.313747346, 1.89878101],
                   [0.013188707, 0.0623068142, 155.23629], "#b03a2e"),
        "SiO2": ([0.6961663, 0.4079426, 0.8974794],
                 [0.00467914826, 0.0135120631, 97.9340025], "#1e8449"),
    }
    fig, ax = plt.subplots(1, 2, figsize=(10.4, 4.0))
    for name, (B, C, col) in glasses.items():
        n = sellmeier(lam, B, C)
        ax[0].plot(lam * 1000, n, lw=2, color=col, label=name)
        ax[1].plot(lam * 1000, -np.gradient(n, lam * 1000), lw=2, color=col, label=name)
    ax[0].set_xlabel(L("波长 (nm)", "wavelength (nm)"))
    ax[0].set_ylabel(L("折射率 $n$", "refractive index n"))
    ax[0].set_title(L("(a) 三种常用材料的色散曲线（Sellmeier）", "(a) dispersion"), fontsize=10)
    ax[0].legend(fontsize=9); ax[0].grid(alpha=0.3)
    ax[1].set_xlabel(L("波长 (nm)", "wavelength (nm)"))
    ax[1].set_ylabel(L("$-dn/d\\lambda$ (1/nm)", "$-dn/d\\lambda$ (1/nm)"))
    ax[1].set_title(L("(b) 色散率：火石玻璃远高于冕牌（消色差配对依据）",
                      "(b) dispersion slope"), fontsize=10)
    ax[1].legend(fontsize=9); ax[1].grid(alpha=0.3)
    fig.suptitle(L("Sellmeier 色散公式：$n^2-1=\\sum B_i\\lambda^2/(\\lambda^2-C_i)$",
                   "Sellmeier dispersion"), y=1.02)
    _save(fig, "fig_sellmeier.png")


# ----------------------------------------------------------------------------
# GIF 1: 涡旋光传播
# ----------------------------------------------------------------------------
def gif_vortex_propagation():
    from matplotlib.animation import FuncAnimation, PillowWriter

    fig, ax = plt.subplots(figsize=(4.6, 4.4))
    zs = np.linspace(0, 6, 40)
    frames = []
    for z in zs:
        E = lg_field(n=160, extent=4.0, l=1, w0=0.55, z=z, lam=0.35)
        frames.append(np.abs(E) ** 2)
    vmax = max(f.max() for f in frames)

    def update(i):
        ax.clear()
        ax.imshow(frames[i], cmap="inferno", extent=[-4, 4, -4, 4], vmin=0, vmax=vmax)
        ax.set_title(L(f"涡旋光传播 z = {zs[i]:.2f}$\\lambda$（$l$=1）",
                       f"vortex propagation z={zs[i]:.2f}"), fontsize=10)
        ax.set_xticks([]); ax.set_yticks([])
        return []

    anim = FuncAnimation(fig, update, frames=len(zs), interval=120, blit=False)
    path = os.path.join(HERE, "gif_vortex_propagation.gif")
    anim.save(path, writer=PillowWriter(fps=8), dpi=90)
    plt.close(fig)
    print("  wrote gif_vortex_propagation.gif")


# ----------------------------------------------------------------------------
# GIF 2: GS 迭代收敛
# ----------------------------------------------------------------------------
def gif_gs_iteration():
    from matplotlib.animation import FuncAnimation, PillowWriter

    y, x = np.mgrid[-1:1:complex(128), -1:1:complex(128)]
    r = np.hypot(x, y)
    target = np.exp(-((r - 0.55) ** 2) / (0.10 ** 2))
    errs, phase, snaps = _gs_iterate(target, 40)

    fig, ax = plt.subplots(1, 2, figsize=(7.6, 3.6))

    def update(i):
        it, img = snaps[i]
        ax[0].clear(); ax[1].clear()
        ax[0].imshow(img, cmap="viridis")
        ax[0].set_title(L(f"输出面振幅（第 {it+1} 次迭代）", f"iter {it+1}"), fontsize=9)
        ax[0].set_xticks([]); ax[0].set_yticks([])
        ax[1].semilogy(np.arange(1, it + 2), errs[: it + 1], color="#b03a2e", lw=1.8)
        ax[1].set_xlim(1, max(len(errs), 5))
        ax[1].set_ylim(min(errs) * 0.5, max(errs) * 1.5)
        ax[1].set_xlabel(L("迭代次数", "iteration"))
        ax[1].set_ylabel(L("误差 $\\eta$", "error"))
        ax[1].grid(alpha=0.3)
        return []

    anim = FuncAnimation(fig, update, frames=len(snaps), interval=350, blit=False)
    path = os.path.join(HERE, "gif_gs_iteration.gif")
    anim.save(path, writer=PillowWriter(fps=3), dpi=90)
    plt.close(fig)
    print("  wrote gif_gs_iteration.gif")


# ----------------------------------------------------------------------------
# GIF 3: Zernike 系数扫描 → PSF
# ----------------------------------------------------------------------------
def gif_zernike_psf():
    from matplotlib.animation import FuncAnimation, PillowWriter

    n = 128
    x = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(x, x)
    rho = np.hypot(X, Y); theta = np.arctan2(Y, X)
    pupil = (rho <= 1).astype(float)
    Z4 = zernike(4, 0, rho, theta) * pupil     # 球差
    coefs = np.linspace(0, 1.0, 25)             # waves
    psfs = []
    for a in coefs:
        P = pupil * np.exp(2j * np.pi * a * Z4)
        psf = np.abs(np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(P)))) ** 2
        psfs.append(psf / psf.max())

    fig, ax = plt.subplots(1, 2, figsize=(7.4, 3.5))
    psf_ideal = psfs[0]

    def update(i):
        ax[0].clear(); ax[1].clear()
        ax[0].imshow(np.log10(psfs[i] + 1e-6), cmap="inferno", vmin=-3, vmax=0)
        ax[0].set_title(L(f"PSF，$Z_4^0$ = {coefs[i]:.2f} waves", f"PSF, {coefs[i]:.2f} waves"),
                        fontsize=9)
        ax[0].set_xticks([]); ax[0].set_yticks([])
        ax[1].plot(psfs[i][n // 2, :], color="#2c6ea8", lw=1.6, label=L("含像差", "aberrated"))
        ax[1].plot(psf_ideal[n // 2, :], "--", color="#1e8449", lw=1.2,
                   label=L("衍射极限", "diffraction limit"))
        ax[1].set_yscale("log"); ax[1].set_ylim(1e-4, 1.2)
        ax[1].set_xlabel(L("像素", "pixel")); ax[1].set_ylabel("PSF (log)")
        ax[1].legend(fontsize=8)
        return []

    anim = FuncAnimation(fig, update, frames=len(coefs), interval=200, blit=False)
    path = os.path.join(HERE, "gif_zernike_psf.gif")
    anim.save(path, writer=PillowWriter(fps=5), dpi=90)
    plt.close(fig)
    print("  wrote gif_zernike_psf.gif")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--png", action="store_true")
    ap.add_argument("--gif", action="store_true")
    args = ap.parse_args()
    do_png = args.png or not args.gif
    do_gif = args.gif or not args.png
    _setup_font()
    print("CJK font:", _CJK)
    if do_png:
        for fn in (fig_gs_flow, fig_gs_convergence, fig_angular_spectrum,
                   fig_metasurface_unitcell, fig_vortex_intensity_phase,
                   fig_spdc_phase_matching, fig_zernike_wavefront, fig_lens_layout,
                   fig_mtf, fig_doe_efficiency, fig_fourier_4f, fig_sellmeier):
            fn()
    if do_gif:
        gif_vortex_propagation()
        gif_gs_iteration()
        gif_zernike_psf()
    print("done ->", HERE)


if __name__ == "__main__":
    main()
