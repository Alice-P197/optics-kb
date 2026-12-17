---
title: 光学涡旋三十年：从拓扑荷到多重奇点（综述笔记）
category: vortex
tags: [光学涡旋, OAM综述, 拓扑荷, 多重奇点, 可调涡旋, 光镊, 非线性, 本机PDF]
summary: 基于本机 PDF《Optical vortices 30 years on》（Light: Science & Applications 2019）整理的综述笔记：涡旋研究的三条主线、可调涡旋技术分类与应用谱系。
credibility: high
source_type: local

sources:
  - title: Optical vortices 30 years on: OAM manipulation from topological charge to multiple singularities (DOI 10.1038/s41377-019-0194-2)
    url: https://doi.org/10.1038/s41377-019-0194-2
  - title: Orbital angular momentum of light (Wikipedia)
    url: https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
  - title: Optical vortex (Wikipedia)
    url: https://en.wikipedia.org/wiki/Optical_vortex
---

## 原理

本机 PDF《Optical vortices 30 years on: OAM manipulation from topological charge to
multiple singularities》（Shen, Wang, Xie, Min, Fu, Liu, Gong, Yuan；
Light: Science & Applications 2019, 8:90）是涡旋领域引用量很高的综述。其核心叙事线索是：

1. **起点**：Coullet 等在 1989 年类比超流涡旋，提出激光腔内可存在"光学涡旋"；1992 年
   Allen 等证明带 $e^{il\phi}$ 相位的光束每光子携带 $l\hbar$ 的 OAM，把宏观光学与
   量子光学联系起来。
2. **技术演化**：从"产生固定 $l$"到"可调涡旋"（tunable vortex technologies）—— 综述把
   可调手段分为腔内法与腔外法两大类（SLM、Q-plate、超表面、模式转换、非线性等）。
3. **前沿**：从"单一拓扑荷"走向"多重奇点"（multiple singularities）—— 即一个光束内
   编码多个相位奇点/多个 OAM 模式，用于更高维的经典与量子信息处理。

涡旋的数学核心仍是

$$
U\propto u(r,z)e^{il\phi},\qquad \oint\nabla\phi\cdot\mathrm{d}\mathbf{l}=2\pi l
$$

综述强调的应用谱系：

* **光镊/微粒操控**：环形光强适合捕获低折射率粒子，OAM 可驱动粒子旋转；
* **高维量子纠缠**：$l$ 构成无限维离散基，可用于 qudit 编码；
* **非线性光学**：涡旋在倍频/和频中遵循拓扑荷守恒（$l_{2\omega}=2l_\omega$ 等）；
* **自旋-轨道相互作用**：SAM 与 OAM 的耦合（q-plate、超表面）；
* **光通信**：OAM 复用提升容量。

## 设计方法/流程

阅读/使用该综述的工程化路径：

1. **定位需求**：需要"固定 $l$"还是"可调 $l$"？需要"单奇点"还是"多奇点"？
2. **查技术路线表**：综述对每类产生/调控手段给出原理、效率与限制，可作为选型依据。
3. **看应用指标**：光镊关注环形光强的梯度力；量子关注模式纯度与串扰；通信关注
   湍流下的串扰矩阵。
4. **回到原始文献**：综述的参考文献表是进入具体方向的索引（本条目只做结构梳理，
   不复述其结论）。

## 关键参数与量级

| 维度 | 量级/说明 |
|---|---|
| 时间跨度 | 1989（提出）→ 1992（OAM 定量）→ 2019（30 年综述） |
| 拓扑荷 | 从 $l=\pm1$ 到 $l>10^4$（螺旋相位镜实验） |
| 模式维度 | 理论上无限（受孔径/NA 限制，实用数十–数百） |
| 可调速率 | SLM 60–120 Hz；声光/电光器件 MHz |
| 应用波段 | UV–THz 均有报道 |

**阅读路线建议**：先把综述的"可调涡旋技术"一节当作选型表用 —— 需要动态可编程查 SLM
行，需要高功率/高效率查 DOE/SPP 行，需要超薄/集成查超表面行；再按应用回查
（光镊看环形光强的梯度力，量子看模式纯度与串扰，非线性看拓扑荷守恒）。综述引用的
上千篇文献不必全读，按"产生—传输—探测—应用"四段各挑 3–5 篇即可建立完整图景。

## 常见问题

* **把"涡旋"与"矢量光束"混为一谈**：矢量光束是偏振的空间分布（SAM 场），涡旋是
  相位奇点（OAM）；二者可叠加成矢量涡旋。
* **误用"拓扑荷守恒"**：只在特定非线性过程（如 $\chi^{(2)}$ 倍频）与特定对称性下成立，
  一般过程需具体分析。
* **忽略 Gouy 相位**：传播中涡旋"旋转"来自 Gouy 相位，实验中若只看强度会忽略。
* **模式纯度与串扰混淆**：纯度是单模能量占比，串扰是模式间泄漏矩阵，指标不同。

## 参考来源

1. 本机 PDF《Optical vortices 30 years on: OAM manipulation from topological charge to
   multiple singularities》, Shen et al., Light Sci. Appl. 8:90 (2019) —
   `Shen_2019_Optical_vortices_30_years.pdf`
   （本条目据其摘要与引言整理为结构笔记，未复制原文段落）
2. DOI: https://doi.org/10.1038/s41377-019-0194-2
3. Wikipedia, *Orbital angular momentum of light* — https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
4. Wikipedia, *Optical vortex* — https://en.wikipedia.org/wiki/Optical_vortex
