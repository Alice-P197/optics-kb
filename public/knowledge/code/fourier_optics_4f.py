#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""fourier_optics_4f.py — 4f 相干光学信息处理系统

原理
----
4f 系统由两个焦距 f 的透镜组成，物面在 L1 前焦面、频谱面在公共焦面、像面在 L2 后焦面
（总长 4f）。对相干光：

    频谱面：  U_f(fx, fy) ∝ FFT{ U_obj }(fx = x/(λf), fy = y/(λf))
    像  面：  U_img(x, y) ∝ U_obj(−x, −y)  （倒像；加两次傅里叶变换）

在频谱面放置滤波函数 H(fx, fy)（振幅/相位掩模），则

    U_img = IFFT{ H · FFT{ U_obj } }

这就是最早的“光学计算机”：低通（去高频噪点）、高通/边缘增强、方向滤波、相位板
（Zernike 相衬）、匹配滤波（相关识别）都在这一层实现。

实现要点
--------
1. **补零（padding）**：FFT 默认周期延拓，物在窗口边缘时高频会“绕回”。补到 2 倍
   以上可显著抑制；
2. **二次相位**：透镜引入 exp(−iπr²/(λf))，两次透镜的相位在 4f 几何下相互抵消，
   所以可直接用 FFT/IFFT 的两步模型；
3. **采样**：频谱面坐标 fx = m/(N dx)，对应频谱面物理坐标 x_f = m λ f/(N dx)；
4. **能量**：无滤波时 Parseval 守恒（IFFT∘FFT = 恒等，只差倒像）。

用法
----
    from fourier_optics_4f import four_f, lowpass_filter, highpass_filter
    out = four_f(obj, filter_fn=lowpass_filter(cutoff=0.2))
"""
from __future__ import annotations

import os

import numpy as np

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_assets")


# ---------------------------------------------------------------------------
def pad_to_2x(field: np.ndarray, factor: int = 2):
    n = field.shape[0]
    N = n * factor
    out = np.zeros((N, N), complex)
    o = (N - n) // 2
    out[o:o + n, o:o + n] = field
    return out, o


def crop_center(field: np.ndarray, n: int, offset: int):
    o = offset
    return field[o:o + n, o:o + n]


def four_f(obj: np.ndarray, filter_fn=None, pad: int = 2, return_spectrum: bool = False,
           invert: bool = True):
    """4f 系统传播（两步傅里叶）。

    Parameters
    ----------
    obj : (n,n) 复场（物面）
    filter_fn : 可调用对象，接收 (FX, FY) 归一化频率网格（−0.5..0.5，未 fftshift），
                返回复数掩模
    pad : 补零倍数（1 = 不补）
    invert : True 时按物理约定把输出取倒像（4f 的两次变换使像面坐标为 −x）

    Returns
    -------
    img : 与输入同尺寸的像面复场（倒像，invert=True）
    spec : 可选，频谱面场（补零后尺寸，DC 在 [0,0]）
    """
    obj = np.asarray(obj, complex)
    n = obj.shape[0]
    if pad > 1:
        P, off = pad_to_2x(obj, pad)
    else:
        P, off = obj.copy(), 0
    N = P.shape[0]
    spec = np.fft.fft2(P)                      # DC 在 [0,0]，避免 fftshift 往返的奇偶偏移
    if filter_fn is not None:
        f = np.fft.fftfreq(N)
        FX, FY = np.meshgrid(f, f)
        spec = spec * filter_fn(FX, FY)
    img_p = np.fft.ifft2(spec)
    if invert:
        img_p = img_p[::-1, ::-1]              # 4f 两次变换 → 倒像（物理坐标约定）
    img = crop_center(img_p, n, off) if pad > 1 else img_p
    return (img, spec) if return_spectrum else img


def lowpass_filter(cutoff: float, soft: float = 0.02):
    """圆形低通（截止为归一化频率，0..0.5）。"""
    def f(FX, FY):
        r = np.hypot(FX, FY)
        return (r <= cutoff).astype(float) if soft <= 0 else 0.5 * (
            1 - np.tanh((r - cutoff) / soft))
    return f


def highpass_filter(cutoff: float, soft: float = 0.02):
    """圆形高通（边缘增强）。"""
    def f(FX, FY):
        r = np.hypot(FX, FY)
        return 1 - 0.5 * (1 - np.tanh((r - cutoff) / soft)) if soft > 0 else \
            (r > cutoff).astype(float)
    return f


def slit_filter(angle_deg: float, width: float = 0.05):
    """方向狭缝滤波：只保留与 angle 垂直的条纹方向（演示方向滤波）。"""
    a = np.radians(angle_deg)

    def f(FX, FY):
        proj = FX * np.cos(a) + FY * np.sin(a)
        return (np.abs(proj) <= width).astype(float)
    return f


def zernike_phase_plate(amplitude: float = 1.0, phase_quad: float = 3.0):
    """Zernike 相衬板（简化）：在频谱面加 π/2 相移 + 二次相位，演示边缘增强。"""
    def f(FX, FY):
        r = np.hypot(FX, FY)
        m = (r <= 0.5).astype(complex)
        return m * amplitude * np.exp(1j * (np.pi / 2 * phase_quad * r ** 2))
    return f


def grating_object(n: int = 256, period_px: int = 16, angle_deg: float = 0.0):
    """制作正弦/方波光栅物（用于演示低通/高通效果）。"""
    x = np.arange(n) - n / 2
    X, Y = np.meshgrid(x, x)
    a = np.radians(angle_deg)
    u = X * np.cos(a) + Y * np.sin(a)
    return 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * u / period_px))


def two_point_object(n: int = 256, sep_px: int = 40):
    """两个点光源（演示分辨率/低通）。"""
    o = np.zeros((n, n), complex)
    c = n // 2
    o[c, c - sep_px // 2] = 1.0
    o[c, c + sep_px // 2] = 1.0
    return o


def energy(field: np.ndarray) -> float:
    return float(np.sum(np.abs(field) ** 2))


# ---------------------------------------------------------------------------
def _self_test() -> None:
    n = 128
    # 1) 无滤波：4f 输出 = 倒像（两次傅里叶）。用**非对称**物，否则倒像与自身重合看不出差别。
    obj = np.zeros((n, n), complex)
    c = n // 2
    obj[c - 10, c - 30] = 1.0                 # 单点
    obj[c + 20, c + 5] = 0.6                  # 另一处
    obj[c + 20, c + 6] = 0.3
    img = four_f(obj, None, pad=2)
    err = np.linalg.norm(img - obj[::-1, ::-1]) / np.linalg.norm(obj)
    assert err < 1e-10, f"无滤波 4f 应等于倒像，误差 {err:.2e}"

    # 2) 能量守恒（无滤波）
    assert abs(energy(img) - energy(obj)) / energy(obj) < 1e-10

    # 3) 低通后高频被削、能量下降
    img_lp = four_f(obj, lowpass_filter(0.15), pad=2)
    assert energy(img_lp) < energy(obj)

    # 4) 光栅：低通后调制深度下降；高通后均值接近 0
    g = grating_object(n, 16, 0.0)
    lp = four_f(g, lowpass_filter(0.02), pad=2)
    mod_in = g.max() - g.min()
    mod_out = np.abs(lp).max() - np.abs(lp).min()
    assert mod_out < mod_in, f"低通应削弱光栅对比 {mod_in:.2f} -> {mod_out:.2f}"
    hp = four_f(g, highpass_filter(0.05), pad=2)
    assert abs(np.mean(np.abs(hp))) < abs(np.mean(np.abs(g))), "高通应去直流"

    # 5) 方向滤波：水平光栅（条纹沿 x 周期）的谱峰在 (±1/16, 0)，
    #    因此「只留 FY≈0 的狭缝」才通过它。用零均值光栅去掉占主导的直流项。
    g_ac = g - g.mean()
    pass_fy = energy(four_f(g_ac, slit_filter(90.0, 0.06), pad=2))
    block_fy = energy(four_f(g_ac, slit_filter(0.0, 0.06), pad=2))
    assert pass_fy > 5 * block_fy, f"方向选择失效 {pass_fy:.2e} vs {block_fy:.2e}"

    # 6) 频谱坐标位置：光栅周期 16 px 的峰值应出现在 |fx| = 1/16
    _, spec = four_f(g, None, pad=2, return_spectrum=True)
    N = spec.shape[0]
    mag = np.abs(spec)
    # 去掉直流及其邻域（补零窗口的硬边会造成 DC 附近的 sinc 泄漏，比真实光栅峰还高）
    mag[:5, :5] = 0; mag[-5:, :5] = 0; mag[:5, -5:] = 0; mag[-5:, -5:] = 0
    py, px = np.unravel_index(np.argmax(mag), mag.shape)
    fx = px / N if px <= N // 2 else (px - N) / N
    assert abs(abs(fx) - 1 / 16) < 0.01, f"光栅峰位 {fx:.4f}，应 ≈1/16={1/16:.4f}"

    print(f"[ok] 4f：倒像误差 {err:.1e}，能量守恒，低通/高通/方向滤波均生效；"
          f"光栅(16px)谱峰 fx={abs(fx):.4f}（理论 {1/16:.4f}）；"
          f"方向狭缝能量比 {pass_fy/max(block_fy,1e-30):.1f}×")


def _demo() -> None:
    n = 256
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        g = grating_object(n, 16, 20.0)
        cases = [("object", g, None),
                 ("low-pass", None, lowpass_filter(0.03)),
                 ("high-pass", None, highpass_filter(0.04)),
                 ("slit (vertical)", None, slit_filter(0.0, 0.05))]
        fig, ax = plt.subplots(2, 4, figsize=(13, 6.2))
        for i, (name, fixed, filt) in enumerate(cases):
            if fixed is None:
                img = four_f(g, filt, pad=2)
            else:
                img = fixed
            ax[0, i].imshow(np.abs(img), cmap="gray")
            ax[0, i].set_title(name, fontsize=9)
            ax[0, i].set_xticks([]); ax[0, i].set_yticks([])
            ax[1, i].imshow(np.log10(np.abs(np.fft.fftshift(np.fft.fft2(img))) + 1e-3),
                            cmap="magma")
            ax[1, i].set_title("spectrum", fontsize=8)
            ax[1, i].set_xticks([]); ax[1, i].set_yticks([])
        fig.suptitle("4f coherent optical processor: spatial filtering", y=1.0)
        fig.tight_layout()
        os.makedirs(ASSETS, exist_ok=True)
        out = os.path.join(ASSETS, "code_fourier_4f.png")
        fig.savefig(out, dpi=130, bbox_inches="tight")
        plt.close(fig)
        print(f"[fig] {out}")
    except ImportError:  # pragma: no cover
        print("[warn] matplotlib 不可用，跳过示例图")


if __name__ == "__main__":
    _self_test()
    _demo()
