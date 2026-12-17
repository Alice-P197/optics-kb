---
title: SPDC 纠缠源：偏振纠缠、相位匹配与 heralded 单光子
category: quantum
tags: [SPDC, 纠缠源, 偏振纠缠, Bell态, heralded单光子, 符合计数, 相位匹配]
summary: 从两光子态出发说明 SPDC 如何产生偏振/能量-时间纠缠，给出 Bell 态制备、heralded 单光子与纯度指标，并列出实验链路的关键器件。
credibility: high
sources:
  - title: Spontaneous parametric down-conversion (Wikipedia)
    url: https://en.wikipedia.org/wiki/Spontaneous_parametric_down-conversion
  - title: Quantum entanglement (Wikipedia)
    url: https://en.wikipedia.org/wiki/Quantum_entanglement
  - title: Generation of polarization entanglement from spatially-correlated photons in spontaneous parametric down-conversion (arXiv 0711.4177)
    url: https://arxiv.org/abs/0711.4177
  - title: Entanglement, complementarity, and vacuum fields in spontaneous parametric down-conversion (arXiv 1705.06030)
    url: https://arxiv.org/abs/1705.06030
---

## 原理

SPDC 产生的两光子态（一阶微扰）可写成

$$
|\Psi\rangle\propto\iint \mathrm{d}\omega_s\,\mathrm{d}\omega_i\;
\Phi(\omega_s,\omega_i)\,\hat a^\dagger_s(\omega_s)\hat a^\dagger_i(\omega_i)|0\rangle
$$

其中联合谱振幅

$$
\Phi(\omega_s,\omega_i)\propto E_p(\omega_s+\omega_i)\;\mathrm{sinc}\!\left(\frac{\Delta k L}{2}\right)
$$

**II 类 SPDC**（信号/闲频正交偏振）可写成偏振纠缠形式：

$$
|\Psi\rangle=\frac{1}{\sqrt2}\left(|H\rangle_s|V\rangle_i+e^{i\varphi}|V\rangle_s|H\rangle_i\right)
$$

通过半波片/HWP + 相位补偿可制备四个 Bell 态。这是最常用的"桌上型纠缠源"。

**能量-时间纠缠**：泵浦为连续光时，两光子在时间上高度关联（同时产生），
$\Delta t\sim1/\Delta\omega$ 由泵浦带宽与晶体长度共同决定；可用时间-能量不确定性关系
验证 EPR 佯谬。

**heralded 单光子**：探测闲频光子作为"宣布"信号，信号光即为近似单光子态。其纯度用
$g^{(2)}(0)$ 衡量：

$$
g^{(2)}(0)=\frac{\langle \hat n(\hat n-1)\rangle}{\langle\hat n\rangle^2}\approx
\frac{2p_{pair}}{(\eta p_{pair})}\ \ (\text{多对发射主导时})
$$

其中 $p_{pair}$ 为每脉冲对产生概率。降低泵浦功率可提高纯度，但宣布率下降（
典型的"纯度-亮度"权衡）。

## 设计方法/流程

1. **选晶体/类型**：II 类 BBO（405 nm 泵浦，810 nm 简并）做偏振纠缠；PPLN 波导做
   高亮度通信波段源。
2. **算相位匹配**：简并角/极化周期（见 `code/spdc_phase_matching.py`）。
3. **补偿走离**：II 类两偏振走离不同，用补偿晶体（如半波片 + 另一块 BBO）修正
   $|HV\rangle$ 与 $|VH\rangle$ 的相对相位。
4. **模式匹配**：单模光纤收集提高空间模式纯度（同时损失收集效率）。
5. **滤波**：窄带滤波（3–10 nm）去除泵浦残余与多模。
6. **符合测量**：两个探测器 + 符合电路（时间窗 ns），测符合计数、$g^{(2)}$、可见度。
7. **态层析**：QWP+HWP+PBS 做 16 组投影，重构密度矩阵，算保真度与 concurrence。

## 关键参数与量级

| 参数 | 典型值 | 说明 |
|---|---|---|
| 泵浦 | 405 nm, 50–200 mW | 连续 |
| 简并波长 | 810 nm | $\omega_p/2$ |
| 符合计数 | $10^4$–$10^6$ /s | 取决于功率与耦合 |
| Bell 态保真度 | >0.95（优化） | 高于 0.5 经典极限 |
| $g^{(2)}(0)$（heralded） | 0.01–0.2 | 越低越接近单光子 |
| 干涉可见度 | >90% | 需相位稳定 |
| 相位漂移 | < $\lambda/10$ | 需温控/隔振 |

**工程算例**：405 nm、100 mW 连续泵浦 2 mm BBO，每秒钟产生约 $10^6$ 对（量级）；
单模光纤收集 20%、滤波 90%、探测器 65%，单路计数约 $1.2\times10^5$/s，符合计数
约 $7.8\times10^4$/s。若要 $g^{(2)}(0)<0.05$，需把每脉冲对产生概率压到
$p_{pair}\approx0.02$ 以下，对应泵浦功率降到约 10 mW，符合计数随之降到
$10^4$ /s 量级 —— 这就是"纯度-亮度"权衡的定量版。

## 常见问题

* **Bell 态保真度不足**：走离补偿不准、波片角度误差、偏振相关损耗。
* **$g^{(2)}(0)$ 偏高**：多对发射，降低泵浦功率或用光子数分辨探测器。
* **干涉可见度随温度变化**：光纤/晶体温漂，需要主动相位锁定。
* **收集效率低**：晶体出射角大，需大 NA 透镜 + 多模到单模转换。
* **泵浦残余导致误计数**：加窄带滤波 + 空间滤波。

**实践清单**：

1. 先算相位匹配确定简并角，再据此选晶体切割角与泵浦偏振；
2. 二类相位匹配必须做走离补偿，否则两个偏振分量的相位关系会漂；
3. 收集端模式匹配决定亮度，单模光纤能提高纯度但会牺牲计数率；
4. 泵浦功率按纯度要求反推，不要一味追求符合计数；
5. 态层析前先做偏振基校准，波片角度误差会系统性地压低保真度。

最后提醒一个工程细节：泵浦光的剩余成分是纠缠实验里最隐蔽的噪声来源。泵浦波长通常
离信号光很远，容易被滤光片挡住，但泵浦的散射光与荧光会在带内产生计数，抬高符合
本底并压低可见度。规范做法是空间滤波加窄带滤波双管齐下，并在测量前后各测一次
本底，把本底扣除写进数据处理流程。

## 参考来源

1. Wikipedia, *Spontaneous parametric down-conversion* — https://en.wikipedia.org/wiki/Spontaneous_parametric_down-conversion
2. Wikipedia, *Quantum entanglement* — https://en.wikipedia.org/wiki/Quantum_entanglement
3. *Generation of polarization entanglement from spatially-correlated photons in spontaneous parametric down-conversion*, arXiv:0711.4177 — https://arxiv.org/abs/0711.4177
4. *Entanglement, complementarity, and vacuum fields in spontaneous parametric down-conversion*, arXiv:1705.06030 — https://arxiv.org/abs/1705.06030
