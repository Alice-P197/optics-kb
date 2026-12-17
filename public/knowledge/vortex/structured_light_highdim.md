---
title: 高维结构光：超越 OAM 的自由度编码
category: vortex
tags: [结构光, 高维, 自由度, 空间模式, 经典纠缠, 信息容量, 本机PDF]
summary: 基于本机 PDF《Towards higher-dimensional structured light》（LSA 2022）整理的视角笔记：把 OAM 之外的偏振、路径、频率、时间等自由度纳入统一框架，并给出高维编码的机会与工程瓶颈。
credibility: high
source_type: local

sources:
  - title: Towards higher-dimensional structured light (DOI 10.1038/s41377-022-00897-3)
    url: https://doi.org/10.1038/s41377-022-00897-3
  - title: Orbital angular momentum of light (Wikipedia)
    url: https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
  - title: Jones calculus (Wikipedia)
    url: https://en.wikipedia.org/wiki/Jones_calculus
---

## 原理

本机 PDF《Towards higher-dimensional structured light》（He, Shen, Forbes；
Light: Science & Applications 2022, 11:205）是一篇 perspective，核心主张是：**OAM 只是
结构光众多自由度中的一个**，把多个自由度联合起来才能进入"高维结构光"。

物理上"自由度（DoF）"指可独立编码的场参数，每个 DoF 都有一个"字母表"（alphabet），
其维度决定可编码的比特数 $n=\log_2 d$。综述讨论的 DoF 包括：

* **空间模式**：OAM（$l$）、HG/LG 模、Bessel 模、矢量模（偏振空间分布）；
* **偏振（SAM）**：2 维；
* **路径**：多芯光纤/多端口，$N$ 维；
* **频率/波长**：$M$ 维（波分复用）；
* **时间/脉冲模式**：时间 bins、频率梳；
* **横向位置/动量**：像素级编码。

联合编码的希尔伯特空间维度是乘积

$$
d_{total}=\prod_i d_i
$$

这就是"高维"的来源：OAM（$d\approx100$）× 偏振（2）× 路径（4）可达 800 维。

**量子与经典的统一**：同样的模式基既可以承载单光子 qudit（量子信息），也可以承载
经典光场（结构光通信、成像）。综述强调"创建、探测、控制"三个环节在高维下都变得更难：

* 创建：需要空间光调制器/超表面/多平面光转换（MPLC）；
* 探测：模式串扰随维度上升，需要自适应/机器学习辅助解调；
* 控制：大气湍流、光纤模式耦合会破坏高维基的正交性。

**关键限制**：维度不是越高越好。模式数受**孔径-带宽积**（etendue）限制：在给定孔径与
NA 内可分的模式数约为 $N\approx(A/\lambda^2)\cdot\Omega$ 量级；此外探测端模式分辨的
信噪比随维度增加而下降。

## 设计方法/流程

1. **列 DoF 清单**：把可用自由度与各自维度写清楚，估计总维度 $d_{total}$ 与每维串扰。
2. **选基**：OAM 基（正交、易产生）vs 像素基（灵活、易串扰）vs 矢量基（偏振-空间耦合）。
3. **创建**：SLM + 多平面光转换（MPLC）可同时激发多个模式；超表面可一次性编码。
4. **传输**：评估湍流/光纤耦合引起的模式串扰矩阵 $C_{ij}$，用 MIMO 均衡补偿。
5. **探测**：模式投影（SLM + 单模光纤）、模式解复用器、或深度学习直接分类。
6. **系统预算**：维度 × 每维信噪比 × 串扰 → 净信息容量，取最优维度。

## 关键参数与量级

| 自由度 | 典型维度 | 备注 |
|---|---|---|
| OAM $l$ | 10–100（实用） | 实验 >10⁴ 但需大孔径 |
| 偏振 | 2（或 2×2 矢量） | 易实现 |
| 路径/芯 | 4–19（多芯光纤） | 与光纤工艺相关 |
| 频率 | 数十–上百（DWDM） | 成熟 |
| 时间 bin | 8–64 | 受探测器抖动限制 |
| 总维度（联合） | 10²–10³ | 理论乘积，实测受串扰限制 |
| 模式串扰 | −10 至 −20 dB（自由空间） | 湍流下显著恶化 |

**工程算例**：OAM（$d$=10）× 偏振（2）× 4 芯光纤（4）= 80 维，理论每光子
$\log_2 80\approx6.3$ bit；但实测串扰 −12 dB 时，80 维系统的模式间泄漏使有效维度
降到约 20（$\approx4.3$ bit），净增益远小于名义值。工程经验：**先把串扰做到
−20 dB 以下再谈堆维度**，否则维度越高反而越差。

## 常见问题

* **盲目堆维度**：串扰与探测复杂度指数上升，净容量可能反而下降。
* **把手性/偏振与 OAM 当独立**：矢量涡旋中二者耦合（总角动量 $\sigma+l$），不能简单相乘。
* **忽视探测端**：产生容易、探测难，高维系统瓶颈通常在探测。
* **模式基不正交**：孔径截断破坏正交性，导致不可逆串扰。
* **湍流下性能崩塌**：需要自适应光学或 MIMO 数字补偿。

## 参考来源

1. 本机 PDF《Towards higher-dimensional structured light》, He, Shen, Forbes,
   Light Sci. Appl. 11:205 (2022) —
   `He_2022_Higher_dimensional_structured_light.pdf`
   （本条目据其摘要与导言整理，未复制原文段落）
2. DOI: https://doi.org/10.1038/s41377-022-00897-3
3. Wikipedia, *Orbital angular momentum of light* — https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
4. Wikipedia, *Jones calculus* — https://en.wikipedia.org/wiki/Jones_calculus
