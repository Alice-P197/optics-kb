---
title: 自发参量下转换（SPDC）：相位匹配、光谱与光子对特性
category: nonlinear
tags: [SPDC, 参量下转换, 相位匹配, 纠缠光子, 简并, 光谱带宽, 符合计数]
summary: 讲解 SPDC 的能量/动量守恒、I/II 类相位匹配与调谐曲线，给出光谱带宽、角度接受度与光子对产率的量级，并连接量子光学应用。
credibility: high
sources:
  - title: Spontaneous parametric down-conversion (Wikipedia)
    url: https://en.wikipedia.org/wiki/Spontaneous_parametric_down-conversion
  - title: Quasi-phase-matching (Wikipedia)
    url: https://en.wikipedia.org/wiki/Quasi-phase-matching
  - title: Entanglement and conservation of orbital angular momentum in spontaneous parametric down-conversion (arXiv quant-ph/0503029)
    url: https://arxiv.org/abs/quant-ph/0503029
---

## 原理

SPDC 是一个泵浦光子在非线性晶体中"自发"分裂为信号光与闲频光的过程，由真空涨落种子，
因此是**纯量子过程**。守恒关系：

$$
\omega_p=\omega_s+\omega_i,\qquad \mathbf{k}_p=\mathbf{k}_s+\mathbf{k}_i
$$

相位失配 $\Delta k=k_p-k_s-k_i$，双光子联合谱振幅

$$
\Phi(\omega_s,\omega_i)\propto E_p(\omega_s+\omega_i)\;\mathrm{sinc}\!\left(\frac{\Delta k L}{2}\right)
$$

即**泵浦谱**与**相位匹配函数**的乘积 —— 这是"工程化纠缠源"的核心公式。

**I 类**：信号与闲频同偏振（都为 o 光），泵浦为 e 光（负单轴晶体）；
**II 类**：信号与闲频正交偏振，可天然产生偏振纠缠，也用于"偏振-频率"超纠缠。

**简并点**：$\omega_s=\omega_i=\omega_p/2$（如 405 nm → 810+810 nm）。

**调谐**：改变角度 $\theta$ 或温度，$\Delta k$ 改变 → 出射波长改变（调谐曲线）。
**带宽**：$\Delta\lambda\propto1/L$；晶体越薄带宽越宽（fs 泵浦常用薄晶体做宽带纠缠）。

**光子对产率**（量级）：连续泵浦 100 mW、405 nm、1 mm BBO，收集效率 10% 时，
符合计数可达 $10^4$–$10^5$/s 量级；用 PPLN 波导可高 2–3 个数量级。

**典型应用**：
* 宣布式单光子源、纠缠光子对（偏振/OAM/时间）；
* HOM 干涉、量子态层析；
* 压缩态（OPA/OPO 的种子）；
* 量子成像/鬼成像。

![BBO I 类 SPDC 相位匹配调谐曲线与接受带宽](../_assets/fig_spdc_phase_matching.png)

## 设计方法/流程

1. **定泵浦**：波长（405/355/532 nm 常见）、功率、是否脉冲（脉冲需考虑 GVM）。
2. **选晶体与类型**：I 类（同偏振）或 II 类（正交偏振）；BBO（宽带、紫外）、PPLN
   （高亮度、通信波段）。
3. **算相位匹配**：解 $\theta$ 或算 QPM 周期；确定简并点与调谐范围。
4. **算带宽与角谱**：$\mathrm{sinc}^2$ 给带宽；单模光纤收集时角谱决定耦合效率。
5. **评估产率/纯度**：产率 ∝ 泵浦功率 × $d_{eff}^2$ × $L$；纯度（ heralded 单光子性）
   受多对发射影响，需降低泵浦功率或做光子数分辨。
6. **探测**：单光子探测器（SNSPD/APD）+ 符合电路（时间窗 ns 量级）。

## 关键参数与量级

| 参数 | 典型值 | 说明 |
|---|---|---|
| 泵浦 | 405 nm, 50–200 mW | 连续；脉冲用 fs |
| 晶体 | BBO 1–5 mm / PPLN 10–50 mm | 波导效率更高 |
| 简并角（BBO I 类 405） | ~28.8° | 计算值，实测接近 |
| 光谱带宽（L=4 mm） | ~68 nm（本仓库计算） | $\propto1/L$ |
| 符合计数 | $10^4$–$10^6$/s | 与泵浦/耦合相关 |
| 符合时间窗 | 0.5–2 ns | 由探测器抖动决定 |
| 单光子探测效率 | APD 50%–70%；SNSPD >90% | 通信波段 |

代码参考：`code/spdc_phase_matching.py`（Sellmeier、$\theta$ 求解、$\mathrm{sinc}^2$
谱、FWHM 与角度接受度）。

**工程算例**：BBO I 类、405 nm 泵浦、$L$=2 mm，本仓库代码算出简并角 28.8°、
光谱 FWHM 约 110 nm（L=4 mm 时 68 nm）。若用 3 nm 窄带滤波把带宽压到 0.5 nm，收集
到的光子对比例约 $0.5/110\approx0.5\%$，符合计数率随之下降两个数量级 ——
"要纯度还是要亮度"从滤波这一步就开始权衡。

## 常见问题

* **调谐曲线算出来不单调**：BBO I 类的 $\theta$ 在简并点附近取极大，属正常。
* **带宽比预期窄很多**：晶体长度或收集角决定；用薄晶体 + 大收集角可加宽。
* **符合计数低**：收集角失配（晶体出射角大）、滤波器带宽太窄、对准误差。
* **多对发射导致纯度下降**：降低泵浦功率，或用光子数分辨探测器。
* **II 类需要补偿走离**：两偏振走离不同，常用补偿晶体或双晶体结构。

**实践清单**：

1. 先定泵浦波长与晶体类型，再解相位匹配得到简并角或极化周期；
2. 用光谱仪验证调谐曲线，角度偏差零点一度就能让波长偏几十纳米；
3. 收集端用大数值孔径透镜提高角谱收集效率，再用单模光纤换模式纯度；
4. 滤波带宽决定纯度与亮度的折衷，先把带宽需求说清楚再选滤光片；
5. 符合计数要做偶然符合扣除，时间窗按抖动三倍设置比较稳妥。

## 参考来源

1. Wikipedia, *Spontaneous parametric down-conversion* — https://en.wikipedia.org/wiki/Spontaneous_parametric_down-conversion
2. Wikipedia, *Quasi-phase-matching* — https://en.wikipedia.org/wiki/Quasi-phase-matching
3. *Entanglement and conservation of orbital angular momentum in spontaneous parametric down-conversion*, arXiv:quant-ph/0503029 — https://arxiv.org/abs/quant-ph/0503029
4. Wikipedia, *Optical parametric oscillator* — https://en.wikipedia.org/wiki/Optical_parametric_oscillator
