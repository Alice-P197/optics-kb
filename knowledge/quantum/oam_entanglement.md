---
title: 超高阶 OAM 纠缠：从 |l|=1 到 10010 的实验极限
category: quantum
tags: [OAM纠缠, 高阶拓扑荷, 螺旋相位镜, Bell不等式, 量子数极限, 本机PDF]
summary: 基于本机 PDF《Quantum entanglement of angular momentum states with quantum numbers up to 10010》（Fickler 2016）整理：如何产生并验证 >10000 阶 OAM 纠缠，以及高量子数实验的难点。
credibility: high
source_type: local

sources:
  - title: Orbital angular momentum of photons and the entanglement of Laguerre-Gaussian modes (arXiv 1607.05114)
    url: https://arxiv.org/abs/1607.05114
  - title: Orbital angular momentum of light (Wikipedia)
    url: https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
  - title: Four-photon orbital angular momentum entanglement (arXiv 1508.01480)
    url: https://arxiv.org/abs/1508.01480
---

## 原理

本机 PDF《Quantum entanglement of angular momentum states with quantum numbers up to
10010》（Fickler, Campbell, Buchler, Lam, Zeilinger, 2016）解决的问题是：
**量子力学对"量子数上限"有没有预言？** 由于 OAM 没有已知上限，可以实验上把 $l$ 推到
极端值来检验量子力学。

* **产生**：使用**螺旋相位镜（spiral phase mirror, SPM）** —— 反射式相位元件，可印刻
  前所未有的高阶 OAM（>10000 量子）。
* **纠缠**：产生"一个光子的 OAM（>10000）与另一个光子的偏振"之间的纠缠，即
  $$
  |\Psi\rangle=\frac{1}{\sqrt2}\left(|l\rangle_{A}|H\rangle_{B}+|-l\rangle_{A}|V\rangle_{B}\right)
  $$
  这类"OAM-偏振"混合纠缠可用偏振测量间接验证高 $l$ 的相干性。
* **验证**：通过测量偏振（partner photon）与 OAM 的关联，以及在互补基下的干涉，
  证明纠缠存在（违背 Bell 型不等式）。
* **意义**：把"宏观量子数"与"量子纠缠"两个概念推到极端 —— 每个光子携带
  $10010\hbar\approx1.05\times10^{-32}$ J·s 的角动量，仍保持量子相干。

**为什么难**：
1. 高阶 OAM 的光束尺寸大（环半径 $\propto\sqrt{l}$），需要大口径光学元件；
2. 相位误差随 $l$ 放大（$l$ 倍），对元件面形精度要求极高；
3. 模式串扰随 $l$ 增大，探测器需覆盖大环；
4. 高 $l$ 的模式在传输中更容易受孔径截断影响。

## 设计方法/流程

1. **产生高阶 OAM**：SPM（反射式，可做大口径）优于 SLM（像素化限制）。
2. **制备纠缠**：SPDC + SPM 印刻；或用后选择（post-selection）方案。
3. **模式匹配**：大环需要大口径透镜与探测器（或成像到相机）。
4. **测量**：partner 光子做偏振投影；信号光子用干涉/模式投影验证 $l$。
5. **误差分析**：相位误差 $\delta\varphi=l\,\delta\theta$，$l$=10000 时 0.01° 的转角误差
   就是 1.7 rad 的相位误差 —— 元件精度必须极高。
6. **统计**：符合计数与 Bell 参数 $S$ 的统计误差。

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| 最高 $|l|$ | 10010 | 本工作纪录（2016） |
| 每光子 OAM | $l\hbar\sim1.05\times10^{-32}$ J·s | $l$=10010 |
| 环半径 | $\propto\sqrt{l}$ | $l$=10⁴ 时环很大 |
| 元件精度 | 面形误差 <$\lambda/100$ | 相位误差被 $l$ 放大 |
| Bell 参数 | $S>2$ | 验证纠缠 |
| 光源 | SPDC | 与 SPM 配合 |

**工程算例**：$l$=10010 的光束环半径约为 $w\sqrt{l/2}$ 量级：取 $w$=1 mm 时约
70 mm（远大于常见光学元件口径），这正是该实验必须用大口径螺旋相位镜的原因；
同时面形误差 $\lambda/100$ 带来的相位误差被放大 $l$ 倍到 100 个波长，所以这类实验
的难点不在光源而在**元件精度与大孔径**。

## 常见问题

* **高阶 OAM 模式被孔径截断**：环半径太大，需要大口径光学系统。
* **相位误差被 $l$ 放大**：元件面形/对准误差乘以 $l$，是主要限制。
* **模式串扰导致纠缠可见度下降**：需要模式滤波。
* **探测器覆盖不足**：高阶模式的环超出探测器有效区。
* **误以为"高阶 = 更好"**：高阶对损耗/湍流更敏感，实际应用中低阶更稳健。

**实践清单**：

1. 先评估元件口径能否容纳高阶模式的环半径，口径不够直接截断模式；
2. 面形与转角误差会被拓扑荷放大，高阶实验要用更高精度的相位元件；
3. 探测端要能覆盖大环，用成像加模式投影比单点扫描更实际；
4. 统计误差要算够，贝尔参数接近阈值时需要大量符合计数；
5. 高阶模式对损耗更敏感，链路中每增加一个元件都要重新评估保真度。

## 参考来源

1. 本机 PDF《Quantum entanglement of angular momentum states with quantum numbers up to
   10010》, Fickler et al. (2016) —
   `Fickler_2016_Quantum_entanglement_OAM_10010.pdf`
   （本条目据其摘要与引言整理，未复制原文段落）
2. *Orbital angular momentum of photons and the entanglement of Laguerre-Gaussian modes*, arXiv:1607.05114 — https://arxiv.org/abs/1607.05114
3. Wikipedia, *Orbital angular momentum of light* — https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
4. *Four-photon orbital angular momentum entanglement*, arXiv:1508.01480 — https://arxiv.org/abs/1508.01480
