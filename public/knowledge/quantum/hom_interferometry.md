---
title: Hong–Ou–Mandel 干涉与双光子干涉度量
category: quantum
tags: [HOM干涉, 双光子干涉, 聚束, 不可区分性, 分束器, 符合计数, 量子度量]
summary: 讲清 HOM 效应的数学来源（玻色聚束与路径不可区分）、dip 的物理含义与测量方法，以及在光子源表征/量子门中的用途。
credibility: high
sources:
  - title: Hong–Ou–Mandel effect (Wikipedia)
    url: https://en.wikipedia.org/wiki/Hong%E2%80%93Ou%E2%80%93Mandel_effect
  - title: Beam splitter (Wikipedia)
    url: https://en.wikipedia.org/wiki/Beam_splitter
  - title: The SWAP test and the Hong-Ou-Mandel effect are equivalent (arXiv 1303.6814)
    url: https://arxiv.org/abs/1303.6814
  - title: Verifying entanglement in the Hong-Ou-Mandel dip (arXiv 1101.0846)
    url: https://arxiv.org/abs/1101.0846
---

## 原理

两个全同光子同时从两侧进入 50:50 分束器，输出态为

$$
|1,1\rangle_{in}\;\to\;\frac{i}{\sqrt2}\left(|2,0\rangle+|0,2\rangle\right)
$$

推导：分束器变换 $\hat a^\dagger\to(\hat c^\dagger+i\hat d^\dagger)/\sqrt2$，
$\hat b^\dagger\to(i\hat c^\dagger+\hat d^\dagger)/\sqrt2$，作用在 $|1,1\rangle=\hat a^\dagger\hat b^\dagger|0\rangle$ 上，
两项交叉项的符号相反（来自分束器的幺正性），**相消**，只剩下 $|2,0\rangle$ 与 $|0,2\rangle$：

$$
\hat a^\dagger\hat b^\dagger\to\frac{i}{2}\left(\hat c^{\dagger2}+\hat d^{\dagger2}\right)
$$

即两光子总是"一起"从同一端口出射 —— **聚束（bunching）**，符合计数出现 **dip**（下凹到 0）。

**dip 的宽度**由两光子的相干时间/带宽决定：

$$
\Delta\tau_{HOM}\sim\frac{1}{\Delta\omega}
$$

**可见度**衡量两光子的不可区分性：

$$
V=1-\frac{C_{min}}{C_{bg}}
$$

$V=1$ 表示完全不可区分（同源、同偏振、同谱、同时），$V<1$ 来自时间延迟、偏振失配、
光谱差异、多光子成分。

**为什么重要**：
* 是**光子不可区分性**的直接度量（量子计算里 two-qubit gate 的核心资源）；
* 可用于验证纠缠（与 SWAP test 等价）；
* 是测量光子带宽/相干时间的手段。

## 设计方法/流程

1. **光源**：SPDC 光子对（信号/闲频），或独立单光子源。
2. **干涉仪**：50:50 分束器（光纤或自由空间），两臂延迟线（压电位移台，分辨率 <10 nm）。
3. **偏振与光谱匹配**：偏振控制器 + 窄带滤波，保证不可区分性。
4. **扫描延迟**：记录符合计数 vs 延迟，得到 HOM dip。
5. **拟合**：用高斯/Lorentz 拟合 dip 宽度，得到相干时间；由可见度判不可区分性。
6. **稳定性**：隔振、温控；光纤干涉仪需偏振稳定。

## 关键参数与量级

| 参数 | 典型值 | 说明 |
|---|---|---|
| dip 宽度 | 数十–数百 fs | 由带宽决定（3 nm → ~300 fs） |
| 可见度 | 90%–99% | 优化后 |
| 延迟扫描范围 | 0–2 ps | 压电位移台 |
| 符合计数率 | $10^3$–$10^5$/s | 与源亮度相关 |
| 分束器 | 50:50 光纤/自由空间 | 保偏光纤更稳 |
| 偏振消光比 | >100:1 | 否则可见度下降 |

**工程算例**：SPDC 源带宽 3 nm（810 nm 处约 1.4 THz），HOM dip 宽度
$\Delta\tau\approx1/\Delta\nu\approx0.7$ ps，对应光程差 210 µm —— 压电位移台
行程 ±50 µm 就够扫完整个 dip，但要求步进 <100 nm（约 1/7 个 dip 宽度）才能拟合出
可见度。实测可见度 95% 意味着仍有 5% 的"可区分"成分，通常来自多光子发射
（泵浦功率偏高）与偏振不完美。

## 常见问题

* **dip 可见度低**：偏振/光谱不匹配、多光子成分（泵浦功率过高）、探测器暗计数。
* **dip 位置漂移**：温漂/振动，需要主动稳定。
* **dip 不对称**：两光子光谱不同（信号与闲频波长不同），需在分束器前做光谱补偿。
* **把 HOM dip 当"单光子证明"**：dip 只证明不可区分性，单光子性要看 $g^{(2)}$。
* **光纤双折射**：导致偏振漂移，用偏振控制器或保偏光纤。

**实践清单**：

1. 先用偏振控制器把两臂偏振调到一致，偏振不匹配会直接压低可见度；
2. 用窄带滤波保证光谱重叠，信号光与闲频光波长不同时要做色散补偿；
3. 扫描步长取干涉宽度的十分之一以内，否则拟合出的宽度偏大；
4. 用连续光做粗对准，再用脉冲光精扫，能显著缩短调试时间；
5. 隔振与温控不能省，几小时的测量中漂移会让凹陷位置偏移。

另一个实用经验是：先用连续光与可调延迟做粗定标，找到零点位置后再换脉冲光精扫。
这是因为连续光的干涉包络宽、容易找，而脉冲光凹陷窄、对延迟台的分辨率要求高。
测量时还应同时记录单路计数率，一旦单路计数明显下降，说明光路被遮挡或耦合变差，
此时的凹陷不可信。

## 参考来源

1. Wikipedia, *Hong–Ou–Mandel effect* — https://en.wikipedia.org/wiki/Hong%E2%80%93Ou%E2%80%93Mandel_effect
2. Wikipedia, *Beam splitter* — https://en.wikipedia.org/wiki/Beam_splitter
3. *The SWAP test and the Hong-Ou-Mandel effect are equivalent*, arXiv:1303.6814 — https://arxiv.org/abs/1303.6814
4. *Verifying entanglement in the Hong-Ou-Mandel dip*, arXiv:1101.0846 — https://arxiv.org/abs/1101.0846
