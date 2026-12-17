---
title: 二次谐波转换效率：小信号标度律、耗尽与走离
category: nonlinear
tags: [SHG, 倍频效率, 转换效率, 耗尽, 走离, 聚焦, 相位失配, 数值解]
summary: 给出 SHG 效率的小信号公式与各标度律（L²、I、d²）、tanh 耗尽模型、走离与聚焦优化，并说明数值实现与验证方法。
credibility: high
sources:
  - title: Second-harmonic generation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Second-harmonic_generation
  - title: RP Photonics, Frequency Doubling
    url: https://www.rp-photonics.com/frequency_doubling.html
  - title: Nonlinear optics (Wikipedia)
    url: https://en.wikipedia.org/wiki/Nonlinear_optics
---

## 原理

平面波、慢变振幅近似、**未耗尽**（泵浦几乎不变）时：

$$
I_{2\omega}=\frac{2\omega^2 d_{eff}^2 L^2}{\varepsilon_0 c^3 n_\omega^2 n_{2\omega}}\,I_\omega^2\;
\mathrm{sinc}^2\!\left(\frac{\Delta k L}{2}\right)
$$

$$
\Rightarrow\quad \eta=\frac{I_{2\omega}}{I_\omega}
\propto d_{eff}^2\,L^2\,I_\omega\;\mathrm{sinc}^2\!\left(\frac{\Delta kL}{2}\right)
$$

三条标度律（工程最常用）：
* $\eta\propto L^2$（小信号、无失配）；
* $\eta\propto I_\omega$（所以用脉冲激光）；
* $\eta\propto d_{eff}^2$（晶体选择）。

**有耗尽时**（$\Delta k=0$、无吸收/走离）解析解为

$$
\eta=\tanh^2(\kappa L),\qquad \kappa=\sqrt{\eta_{small}}/L
$$

即效率饱和趋向 100%（基频完全转换为倍频）。这是"单通倍频"的理论上限。

**相位失配**使 $\eta$ 按 $\mathrm{sinc}^2$ 振荡：第一零点在 $L=2L_c=2\pi/\Delta k$。

**走离（walk-off）**：双折射匹配时泵浦与倍频光以角 $\rho$ 分离，有效作用长度

$$
L_{eff}\approx\frac{\sqrt\pi\,w_0}{\rho}\quad(\text{或}\ \min(L,D/\rho))
$$

**聚焦优化**（Boyd–Kleinman）：对给定晶体长度，存在最优聚焦（共焦参数 $b\approx2.84L$），
把效率提高数倍；过强聚焦会因走离与衍射降低效率。

## 设计方法/流程

1. **定晶体**：按 $d_{eff}$、透明范围、损伤阈值选（KDP/BBO/KTP/PPLN）。
2. **算相位匹配**：角度或 QPM，得到工作温度/角度/周期。
3. **估效率**：先用小信号公式，若 $\eta>10\%$ 改用 $\tanh^2$ 模型。
4. **走离检查**：$L_{eff}=D/\rho$；走离严重时换非临界匹配（NCPM，$\rho=0$）或 QPM。
5. **聚焦设计**：按 Boyd–Kleinman 选 $w_0$ 与晶体长度比。
6. **数值验证**：用 RK4 解耦合波方程，与小信号解析式对比（低转换时一致）。
7. **实测**：测转换效率 vs 泵浦功率（应线性→饱和）与 vs 晶体长度（应 L²→饱和）。

## 关键参数与量级

| 晶体 | $d_{eff}$ | 1064→532 效率（10 mm, 100 MW/cm²） |
|---|---|---|
| KDP | 0.3 pm/V | ~1% |
| BBO | 2.0 pm/V | ~30% |
| KTP | 3.2 pm/V | ~50% |
| PPLN（QPM） | 14–17 pm/V | >60%（可用更长晶体） |

| 量 | 典型值 |
|---|---|
| 脉冲峰值功率密度 | 10–1000 MW/cm² |
| 转换效率（优化） | 30%–70%（单通） |
| 走离角 | 0°–5°（NCPM 为 0） |
| 最优聚焦 $b/L$ | ~2.84（Boyd–Kleinman） |
| 带宽 | 0.1–10 nm（$\propto1/L$） |

代码参考：`code/nonlinear_shg.py`（小信号解析 + RK4 耗尽解 + $\mathrm{sinc}^2$，自检：
$L^2$ 标度 ×4.00、$d^2$ 标度 ×4.00、耗尽解与 $\tanh^2$ 差 <0.02）。

![SHG 效率与长度/相位失配的关系（由 code/nonlinear_shg.py 生成）](../_assets/code_shg.png)

**工程算例**：BBO、$d_{eff}$=2 pm/V、$L$=5 mm、$n$=1.6，泵浦 $I$=100 MW/cm²
（$10^{12}\ \mathrm{W/m^2}$）：代入小信号公式得 $\eta\approx6.4\%$，
$\tanh^2$ 修正后 6.2%，与 RK4 数值解一致 —— 这个量级说明"单通倍频 10% 左右是
常见起点"，要上 50% 必须提高泵浦密度或换更大 $d_{eff}$ 的晶体/波导。

## 常见问题

* **实测效率远低于 $L^2$ 预测**：走离、泵浦耗尽、晶体吸收、光束质量 $M^2>1$。
* **效率随功率线性增长后饱和**：进入耗尽区，用 $\tanh^2$ 模型；再高会出现"背转换"。
* **换更长的晶体没提升**：$L>L_{eff}$ 后无效；或带宽变窄导致超短脉冲效率下降。
* **相位匹配角算对但效率低**：晶体切割/温控偏差、偏振未对准（$d_{eff}$ 依赖偏振）。
* **损伤**：表面损伤阈值通常低于体损伤，注意光斑与清洁。

**适用边界**：小信号公式要求 $\eta\ll1$ 且泵浦无耗尽；$\tanh^2$ 模型要求
$\Delta k=0$、无走离、无吸收；两者都假设平面波。真实系统还要乘上光束质量因子
（$M^2>1$ 时有效泵浦密度下降）、走离因子、菲涅尔反射损失与晶体吸收。工程上常用
"实测效率 / 理论效率"反推综合修正因子，通常落在 0.3–0.7，可作为快速估算的起点。

**实践清单**：

1. 先用小信号公式估效率，超过百分之十就必须换耗尽模型；
2. 用功率扫描验证标度关系，效率随功率线性增长说明还在小信号区；
3. 用晶体长度扫描找饱和点，长度再增加而效率不涨就是走离或耗尽；
4. 聚焦要按经验比例设计，过度聚焦反而因走离与衍射降低效率；
5. 实测效率除以理论效率得到综合修正因子，后续估算直接复用这个因子。

## 参考来源

1. Wikipedia, *Second-harmonic generation* — https://en.wikipedia.org/wiki/Second-harmonic_generation
2. RP Photonics, *Frequency Doubling* — https://www.rp-photonics.com/frequency_doubling.html
3. Wikipedia, *Nonlinear optics* — https://en.wikipedia.org/wiki/Nonlinear_optics
4. Wikipedia, *Quasi-phase-matching* — https://en.wikipedia.org/wiki/Quasi-phase-matching
