---
title: SLM 与 DMD 的相位调制与编码：器件特性决定算法上限
category: doe
tags: [SLM, DMD, 相位调制, 液晶, 编码, 二值化, 脉冲宽度调制, 光场调控]
summary: 对比液晶 SLM 与 DMD 的调制机理、可用自由度与编码方式，说明"器件响应曲线+编码策略"如何限制 GS/全息算法的实际效果。
credibility: high
source_type: local

sources:
  - title: Spatial light modulator (Wikipedia)
    url: https://en.wikipedia.org/wiki/Spatial_light_modulator
  - title: Binarized Gerchberg Saxton Algorithm for Hologram Generation Using a Digital Micromirror Device (arXiv 1910.00658)
    url: https://arxiv.org/abs/1910.00658
  - title: Gerchberg–Saxton algorithm (Wikipedia)
    url: https://en.wikipedia.org/wiki/Gerchberg%E2%80%93Saxton_algorithm
---

## 原理

**液晶 SLM（LCOS）**：通过电压改变液晶分子取向，调制的是**相位延迟**

$$
\varphi(V)=\frac{2\pi}{\lambda}\,\Delta n(V)\,d,\qquad \Delta n(V)=n_e(V)-n_o
$$

典型 LCOS：像素 3–8 µm、相位行程 $2\pi$（或 $2.5\pi$）@532 nm、8 bit 量化（256 级）、
填充因子 90%+、刷新 60–120 Hz。因为调制的是相位，可以**直接显示 GS 算出的相位图**，
效率与保真度最好；缺点是偏振相关、响应慢（ms）、有相位闪烁与电压漂移。

**DMD**：微镜阵列（如 1920×1080，镜面 7.6–10.8 µm），每镜只有两个状态（+12°/−12°），
本质是**二值振幅**器件。要产生连续相位必须靠编码：

* **二值全息 + 载频**：把相位量化到 0/$\pi$，用误差扩散/超像素提高等效台阶；
* **脉冲宽度调制（PWM）**：在一个刷新周期内让镜片以不同占空比翻转，时间平均得到灰度；
* **Lee 编码 / 双相位编码**：用相邻两个二值像素的组合表示复振幅（幅度+相位）。

DMD 的优势是速度快（kHz 级）、偏振无关、波段宽（UV–IR）；代价是效率低（二值编码
理论极限 40.5%，双相位约 10%–30%）、需要计算编码。

**器件对算法的影响**：GS 假设相位连续且可任意取值，而实际器件给出的是
$\varphi_{quant}=\mathrm{round}(\varphi\cdot 2^b/2\pi)\cdot 2\pi/2^b$（$b$ 为 bit 数）。
相位量化误差等效为随机相位噪声，$b=8$ 时误差 RMS 约 $2\pi/(2^b\sqrt{12})\approx0.007$ rad，
影响很小；$b=3$（8 台阶）时上升到 0.23 rad，必须做"量化感知优化"。

![GS 相位 → DOE 台阶/器件编码](../_assets/fig_gs_flow.png)

## 设计方法/流程

1. **测器件响应曲线**：用干涉仪/衍射法标定 $\varphi(V)$ 与相位行程（是否覆盖 $2\pi$）、
   线性度、像素串扰。响应曲线直接决定 gamma 校正表。
2. **选编码**：LCOS 直接显示相位（需 gamma 校正 + 偏振对准）；DMD 用二值编码 + 载频。
3. **算法适配**：设计时把器件模型放进迭代——每轮把相位量化到器件台阶，再继续迭代
   （"quantization-aware GS"），实测效率可提升 3–8 个百分点。
4. **零级与共轭像处理**：SLM 的像素填充率造成零级漏光，可用相位斜坡（载频）把目标
   移开零级；DMD 的二值对称性产生共轭像，用 Lee 编码或空间载频分离。
5. **校准与漂移补偿**：LCOS 有温度/电压漂移，长时间实验需定期重标定或闭环反馈。
6. **验证**：测衍射效率（目标区能量/入射能量）、均匀性、零级抑制比、偏振对比度。

## 关键参数与量级

| 参数 | LCOS-SLM | DMD |
|---|---|---|
| 像素 | 3–8 µm | 7.6–10.8 µm |
| 阵列 | 1920×1080 常见 | 1920×1080 / 1280×800 |
| 调制量 | 相位 0–2π（8 bit） | 二值振幅 |
| 刷新率 | 60–120 Hz | 1–32 kHz |
| 衍射效率 | 60%–90%（相位型） | 10%–40%（编码后） |
| 波段 | 可见–近红外（液晶吸收） | UV–IR（铝镜） |
| 偏振依赖 | 强（需线偏振） | 无 |
| 相位误差 RMS | 0.02–0.05 rad | 编码误差主导 |

代码参考：`code/gs_phase_retrieval.py` 的 `quantize_phase()`（任意台阶数的量化与量化后
重建评估）。

## 常见问题

* **SLM 显示相位但实测像质差**：gamma/响应曲线未标定，实际相位行程不足 $2\pi$。
* **零级亮斑无法消除**：像素填充率与相位不连续导致；用载频偏移或闪耀光栅叠加。
* **DMD 效率太低**：二值编码的固有限制，改用双相位/Lee 编码或换相位型器件。
* **散斑严重**：激光相干性 + 多像素相位随机 → 时间平均（多帧平均）或部分相干照明。
* **长时间漂移**：LCOS 温漂，需闭环（相机反馈 + 相位补偿）。
* **偏振串扰**：SLM 对非设计偏振调制失效，加偏振片与波片校准。

## 参考来源

1. 本机 PDF《光学算法工程师SLM-DMD学习清单》— `光学算法工程师SLM-DMD学习清单.pdf`
   （器件与系统、编码复用章节；本条目为摘要整理）
2. Wikipedia, *Spatial light modulator* — https://en.wikipedia.org/wiki/Spatial_light_modulator
3. *Binarized Gerchberg Saxton Algorithm for Hologram Generation Using a Digital Micromirror Device*, arXiv:1910.00658 — https://arxiv.org/abs/1910.00658
4. Wikipedia, *Gerchberg–Saxton algorithm* — https://en.wikipedia.org/wiki/Gerchberg%E2%80%93Saxton_algorithm
