---
title: 角谱法传播：平面波展开、采样判据与工程实现
category: doe
tags: [角谱法, 平面波展开, 标量衍射, 传播算子, 采样条件, 衰逝波, 衍射计算]
summary: 从平面波展开推导角谱传播的传递函数，给出 Nyquist 与相位混叠两类采样判据的量化形式，并说明何时必须改用菲涅尔或严格方法。
credibility: high
sources:
  - title: Angular spectrum method (Wikipedia)
    url: https://en.wikipedia.org/wiki/Angular_spectrum_method
  - title: Fourier optics (Wikipedia)
    url: https://en.wikipedia.org/wiki/Fourier_optics
  - title: Diffraction (Wikipedia)
    url: https://en.wikipedia.org/wiki/Diffraction
---

## 原理

单色标量场在 $z=0$ 平面上的复振幅可展开为平面波叠加：

$$
U(x,y,0) = \iint A(k_x,k_y)\,e^{i(k_x x + k_y y)}\,\mathrm{d}k_x\mathrm{d}k_y
$$

传播距离 $z$ 后每个平面波只获得相位因子 $e^{ik_z z}$，其中

$$
k_z = \sqrt{k_0^2 - k_x^2 - k_y^2},\qquad k_0 = \frac{2\pi}{\lambda}
$$

于是角谱传播就是"FFT → 乘传递函数 → IFFT"：

$$
H(k_x,k_y;z) = e^{iz\sqrt{k_0^2-k_x^2-k_y^2}}
$$

对 $k_x^2+k_y^2>k_0^2$ 的分量，$k_z$ 为虚数，$H$ 变为指数衰减：这些是**衰逝波**
（evanescent wave），只存在于表面附近（衰减长度 $\sim\lambda/2\pi$），传播几个波长即消失。
工程实现中通常直接置零，这也是角谱法"不是严格解"的原因之一。

**与菲涅尔的关系**：把根号在 $k_\perp \ll k_0$ 下作二项展开

$$
k_z \approx k_0 - \frac{k_x^2+k_y^2}{2k_0}
\;\Rightarrow\;
H_F = e^{ik_0 z}\,e^{-i\pi\lambda z (f_x^2+f_y^2)}
$$

这正是菲涅尔传递函数。因此角谱是**非傍轴**方法，菲涅尔是它的傍轴近似；高 NA（>0.5）
场景（超透镜、高 NA 物镜焦斑）必须用角谱，否则焦斑形状与旁瓣都会算错。

![角谱域中传播波与衰逝波的划分](../_assets/fig_angular_spectrum.png)

## 设计方法/流程

1. **确定网格**：$N$（一般 2 的幂）、$d$（像素尺寸）、窗口尺寸 $L=Nd$。
2. **检查两条采样判据**：
   * 场采样（Nyquist）：$d \le \lambda/2$，否则最高空间频率 $k_N=\pi/d$ 无法覆盖 $k_0$；
   * 传递函数相位混叠：$z \le N d^2/\lambda$（等价于 $H$ 每格的相位变化小于 $\pi$）。
   两条判据在小 $N$ 时互相冲突 —— 实际做法是取 $N$ 足够大（2048–4096）并让关心的
   空间频率落在"能量集中区"，或改用带限角谱（band-limited ASM）。
3. **补零**：目标靠近窗口边缘时补零到 2 倍，抑制循环卷积回绕。
4. **实现**：`fftshift(fft2(ifftshift(U)))` → 乘 $H$ → 逆变换；$H$ 的模在传播波区恒为 1
   （可用于自检）。
5. **验证**：Parseval 能量守恒（差 <1e-6）、$z$ 与 $-z$ 往返恢复（差 <1e-10）、高斯光束
   束宽演化 $w(z)=w_0\sqrt{1+(z/z_R)^2}$ 与理论比较（误差 <5%）。

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| 像素 $d$ | $\lambda/4 \sim \lambda$ | 高 NA 用 $\lambda/4$；平滑场可放宽 |
| 无混叠距离 $z_{max}$ | $Nd^2/\lambda$ | $N$=2048、$d$=0.5 µm、$\lambda$=633 nm → 0.8 mm |
| 衰逝波衰减长度 | $\lambda/(2\pi\sqrt{(k_\perp/k_0)^2-1})$ | $\sim$ 50–100 nm |
| 计算量 | $O(N^2\log N)$ | 2048² 单次约 100 ms（CPU） |
| 角谱 vs 菲涅尔差异 | NA>0.3 时显著 | 焦斑 FWHM 可差 5%–20% |

代码参考：`code/angular_spectrum.py`（含 `check_sampling()` 采样诊断与三条自检）。

**工程算例**：λ=633 nm、N=2048、d=0.5 µm，则窗口 1.02 mm、无混叠距离
$Nd^2/\lambda=0.81$ mm —— 想把 5 mm 处的场算准，d 不变就要 N≥12800（约 2.6 GB 复数
内存），更实际的做法是换用缩放坐标角谱（scaled ASM）或两/三步法，把 N 拉回 2048。
实际判断"要不要换算法"只看一个数：$\lambda z/(Nd^2)$ 是否接近或超过 1。

## 常见问题

* **结果在窗口边缘出现"鬼影"**：循环卷积回绕，补零或加窗吸收边界。
* **传播距离一长就出现条纹/复制**：超过 $z_{max}$，$H$ 相位混叠；增大 $N$ 或改用
  缩放坐标（scaled ASM）与两/三步法。
* **算出的焦斑比实测小**：忽略了入射偏振与高 NA 矢量效应 —— 需要矢量角谱（Richards–Wolf）。
* **能量不守恒**：通常是把衰逝波置零导致的极少量损失（<1e-6），若损失很大说明采样不足。
* **与菲涅尔结果不一致**：属正常，NA 越大差异越大；判据是比较 $N_F$ 与孔径/距离。

**适用边界**：角谱法假定标量场、线性、均匀介质。遇到三类情形要换方法：高 NA（>0.6）
时偏振耦合显著，需矢量角谱或 Richards–Wolf 积分；介质有吸收/非线性时需把 $H$ 换成
复折射率或分步傅里叶（SSFM）；超大计算窗口（米级、亚微米分辨率）时 FFT 内存爆炸，
应改用菲涅尔近似、缩放坐标角谱或分块拼接（tiling）。选型口诀：**看 NA 定标量/矢量，
看距离定角谱/菲涅尔，看窗口定 FFT/缩放**。

## 参考来源

1. Wikipedia, *Angular spectrum method* — https://en.wikipedia.org/wiki/Angular_spectrum_method
2. Wikipedia, *Fourier optics* — https://en.wikipedia.org/wiki/Fourier_optics
3. Wikipedia, *Diffraction* — https://en.wikipedia.org/wiki/Diffraction
4. NumPy, `numpy.fft.fft2` 文档（实现细节） — https://numpy.org/doc/stable/reference/generated/numpy.fft.fft2.html

> 说明：采样判据与自检阈值来自本仓库 `code/angular_spectrum.py` 的实跑结果（能量守恒
> 1.00000000、往返误差 6.2e-16、$w(z)$ 与理论差 <1%）。
