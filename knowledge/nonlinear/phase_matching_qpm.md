---
title: 相位匹配与准相位匹配（QPM）：从双折射到周期极化
category: nonlinear
tags: [相位匹配, QPM, 准相位匹配, 双折射, 相干长度, 极化周期, 走离, 温度调谐]
summary: 推导相位失配与相干长度，比较角度匹配、温度匹配与 QPM 三种工程路线，给出极化周期计算与带宽/走离的定量关系。
credibility: high
sources:
  - title: Quasi-phase-matching (Wikipedia)
    url: https://en.wikipedia.org/wiki/Quasi-phase-matching
  - title: Birefringence (Wikipedia)
    url: https://en.wikipedia.org/wiki/Birefringence
  - title: RP Photonics, Phase Matching
    url: https://www.rp-photonics.com/phase_matching.html
  - title: RP Photonics, Frequency Doubling
    url: https://www.rp-photonics.com/frequency_doubling.html
---

## 原理

参量过程要求动量守恒，相位失配

$$
\Delta k = k_p-k_s-k_i = \frac{2\pi}{\lambda_p}n_p-\frac{2\pi}{\lambda_s}n_s-\frac{2\pi}{\lambda_i}n_i
$$

效率按 $\mathrm{sinc}^2(\Delta k L/2)$ 衰减。**相干长度**定义为效率第一次回零处的长度的一半：

$$
L_c=\frac{\pi}{|\Delta k|},\qquad \eta\propto\mathrm{sinc}^2\!\left(\frac{\pi L}{2L_c}\right)
$$

**三条工程路线**：

**(1) 角度匹配（双折射）**：利用单轴晶体 $n_e(\theta)$ 的角度依赖。负单轴（$n_e<n_o$，
如 BBO）I 类：

$$
\frac{n_e(\theta,\lambda_p)}{\lambda_p}=\frac{n_o(\lambda_s)}{\lambda_s}+\frac{n_o(\lambda_i)}{\lambda_i},
\qquad
\frac{1}{n_e^2(\theta)}=\frac{\cos^2\theta}{n_o^2}+\frac{\sin^2\theta}{n_e^2}
$$

**(2) 温度匹配**：$n(T)$ 随温度变化，通过控温微调 $\Delta k$（LiNbO₃ 的 $dn/dT$ 较大，
常见于 OPO）。

**(3) 准相位匹配（QPM）**：周期性反转非线性系数的符号，极化周期

$$
\Lambda=\frac{2\pi}{|\Delta k|}=2L_c
$$

每半个相干长度反转一次，使能量持续从泵浦流向谐波。理论上 QPM 效率是完美匹配的
$(2/\pi)^2\approx40.5\%$（因为反转方波的傅里叶分量），但可以用晶体最大的非线性系数
（如 LiNbO₃ 的 $d_{33}$），总体效率常高于双折射匹配。

**QPM 的额外好处**：无走离（可用 $d_{33}$ 且偏振相同方向可设计），可设计任意波长
（通过极化周期），可做啁啾/风扇结构实现宽带。

**带宽**：$\Delta\lambda_{FWHM}\propto\lambda^2/(L\cdot|\partial\Delta k/\partial\lambda|)$，
晶体越长带宽越窄（$\propto1/L$）；群速度失配（GVM）决定超短脉冲的可用长度。

## 设计方法/流程

1. **查材料色散**（Sellmeier），算 $\Delta k(\lambda,\theta,T)$。
2. **选路线**：需要大 $d_{eff}$/无走离 → QPM；需要大口径/高损伤阈值 → 双折射晶体；
   需要精确调谐 → 温度。
3. **求工作点**：角度匹配解 $\theta$；QPM 算 $\Lambda=2\pi/\Delta k$（并用整数倍设计
   极化掩模）。
4. **算效率与带宽**：$\eta\propto d_{eff}^2L^2I\,\mathrm{sinc}^2$；带宽 $\propto1/L$。
5. **评估走离**：走离角 $\rho$ 与孔径 $D$ 给出有效长度 $L_{eff}\sim D/\rho$。
6. **实验验证**：测调谐曲线（角度/温度/波长）与理论对比。

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| $\Lambda$（PPLN，1064→532） | ~6.9 µm | 由 $\Delta k$ 决定 |
| $L_c$ | 3–30 µm | $\pi/|\Delta k|$ |
| 匹配角（BBO 405→810） | ~28.8° | I 类，实测计算值 |
| 走离角（BBO） | ~3°–5° | 限制有效长度 |
| QPM 理论因子 | $(2/\pi)^2=40.5\%$ | 相对完美匹配 |
| 温度调谐 | 0.1–1 nm/K | 材料相关 |
| 带宽（L=10 mm） | 0.1–1 nm（QPM） | $\propto1/L$ |

代码参考：`code/spdc_phase_matching.py`（BBO/KDP 的 Sellmeier、$\theta$ 求解、$\mathrm{sinc}^2$
带宽与角度接受度，自检：405→810 nm 简并角 28.82°）。

**工程算例**：PPLN 倍频 1064→532 nm，$\Delta k=2\pi(n_{2\omega}-n_\omega)/\lambda$
在 25 °C 下约 $9.1\times10^2\ \mathrm{rad/mm}$，对应极化周期
$\Lambda=2\pi/\Delta k\approx6.9$ µm；温度升到 100 °C 时折射率变化使 $\Lambda$ 需求
漂移约 0.1 µm，所以极化掩模要按工作温度设计。晶体长 20 mm 时 $
\mathrm{sinc}^2$
带宽约 0.5 nm，想倍频 fs 脉冲（带宽 >10 nm）必须用啁啾极化或极短晶体。

## 常见问题

* **效率只有理论值的 40%**：可能是 QPM 的 $(2/\pi)^2$ 因子未计入，或极化占空比偏离 50%。
* **长晶体效率不增**：走离/群速度失配使有效长度饱和；用短脉冲时 GVM 更关键。
* **温度漂移导致效率下降**：$\Delta k$ 对 $T$ 敏感，需温控 ±0.1 °C。
* **极化周期算错**：$\Lambda=2\pi/\Delta k$，注意 $\Delta k$ 的单位（rad/m）与倍频时
  的因子 2。
* **晶体损伤**：高峰值功率下表面/体内损伤，需按损伤阈值设计光斑尺寸。

**适用边界**：QPM 的 $(2/\pi)^2$ 因子假设理想方波极化（占空比 50%、无限陡边）。
实际极化工艺的占空比误差 5% 与边缘模糊会让效率再降几个百分点；晶体越长，周期误差
累积越严重（周期误差 0.1 µm 在 20 mm 上就能让相位失配显著）。双折射匹配则受走离
限制，长晶体反而效率饱和。选型时应把"有效长度"而不是"晶体长度"作为优化目标。

**实践清单**：

1. 先查材料色散算出相干长度，判断需要多短的晶体或多长的极化周期；
2. 能用准相位匹配就优先用，因为它允许使用最大的非线性系数且没有走离；
3. 双折射匹配时务必算走离角，走离大的方向有效长度会被孔径限死；
4. 温度匹配要预留控温精度，折射率随温度的漂移在长晶体上会被放大；
5. 超短脉冲还要算群速度失配，脉冲越短可用的晶体越薄。

## 参考来源

1. Wikipedia, *Quasi-phase-matching* — https://en.wikipedia.org/wiki/Quasi-phase-matching
2. Wikipedia, *Birefringence* — https://en.wikipedia.org/wiki/Birefringence
3. RP Photonics, *Phase Matching* — https://www.rp-photonics.com/phase_matching.html
4. RP Photonics, *Frequency Doubling* — https://www.rp-photonics.com/frequency_doubling.html
