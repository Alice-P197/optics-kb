---
title: 超表面单元库设计：等效介质、相位标定与查找表
category: metasurface
tags: [超表面单元, meta-atom, 等效介质理论, Bruggeman, 相位标定, 查找表, TiO2]
summary: 给出从单元几何到相位的两条计算路径（等效介质近似与严格仿真），说明单元库构建、相位覆盖判据与查找表使用中的工程细节。
credibility: high
sources:
  - title: Effective medium approximations (Wikipedia)
    url: https://en.wikipedia.org/wiki/Effective_medium_approximations
  - title: Metamaterial (Wikipedia)
    url: https://en.wikipedia.org/wiki/Metamaterial
  - title: Rigorous coupled-wave analysis (Wikipedia)
    url: https://en.wikipedia.org/wiki/Rigorous_coupled-wave_analysis
---

## 原理

**等效介质近似（EMA）**把亚波长柱阵列视为均匀介质。二维两相混合的 Bruggeman 方程：

$$
f\frac{\varepsilon_p-\varepsilon_{eff}}{\varepsilon_p+2\varepsilon_{eff}}+
(1-f)\frac{\varepsilon_b-\varepsilon_{eff}}{\varepsilon_b+2\varepsilon_{eff}}=0
$$

其中 $f=(w/\Lambda)^2$ 为方柱面填充因子。展开为二次方程

$$
2\varepsilon_{eff}^2-B\varepsilon_{eff}-\varepsilon_p\varepsilon_b=0,\quad
B=f(2\varepsilon_p-\varepsilon_b)+(1-f)(2\varepsilon_b-\varepsilon_p)
$$

取正根 $\varepsilon_{eff}=(B+\sqrt{B^2+8\varepsilon_p\varepsilon_b})/4$。

得到 $n_{eff}$ 后，传播相位

$$
\varphi(w)=-\frac{2\pi}{\lambda}\,[n_{eff}(w)-1]\,H
$$

**覆盖 $2\pi$ 的高度条件**：

$$
H\ge\frac{\lambda}{n_p-1}
$$

@532 nm：TiO₂（$n=2.4$）需 380 nm，实际取 500–700 nm（留余量并兼顾透射率）。

**EMA 的适用条件**：$\Lambda<\lambda/(2n_{eff})$，即单元周期远小于介质内波长。当单元
接近 Mie 共振（柱内出现多极共振）时，EMA 失效，必须用 RCWA/FDTD 严格求解。工程上
EMA 用于快速初筛，最终单元库一定是严格仿真得到的。

**透射率估计**：把柱看作等效平板，用单界面 + 法布里-珀罗：

$$
t=\frac{t_{12}t_{23}e^{i\beta}}{1+r_{12}r_{23}e^{2i\beta}},\qquad
\beta=\frac{2\pi n_{eff}H}{\lambda}
$$

![单元相位-尺寸标定曲线与透射率](../_assets/fig_metasurface_unitcell.png)

## 设计方法/流程

1. **定材料与周期**：可见光常选 TiO₂/ Si₃N₄，周期 300–450 nm（$<\lambda/n$）。
2. **定高度**：$H\ge\lambda/(n_p-1)$，并用严格仿真检查透射率与共振位置。
3. **扫参数建库**：柱宽 $w$（或长宽 $L_x,L_y$）扫描 20–50 点，记录 $(\varphi,T)$；
   要求相位覆盖 $2\pi$ 且相位对 $w$ 单调（便于查表）。
4. **排序与插值**：按相位排序建立查找表，对每个目标相位取最近单元；密集采样使
   相位误差 <0.1 rad。
5. **严格复核**：对库中首尾单元跑 RCWA，检查与 EMA 的偏差；偏差大则以 RCWA 数据
   为准重建库。
6. **把库用于阵列**：逐单元查表 → 得到几何图 → 导入版图。

## 关键参数与量级

| 参数 | 典型值 | 说明 |
|---|---|---|
| 周期 $\Lambda$ | 300–450 nm（可见） | $\lambda/2$ 附近 |
| 柱宽范围 | 60–380 nm | 与周期配合 |
| 柱高 $H$ | 500–700 nm | 覆盖 $2\pi$ |
| $n_{eff}$ 范围 | 1.0–2.4（TiO₂） | 由 $f$ 决定 |
| $H_{min}$ | 380 nm（TiO₂@532） | $\lambda/(n_p-1)$ |
| 相位采样点数 | 20–50 | 决定查表误差 |
| 透射率 | 70%–98% | 取决于共振位置 |
| EMA 误差 | <5%（$\Lambda<\lambda/(2n)$） | 共振区可达 30%+ |

代码参考：`code/metasurface_unitcell.py`（Bruggeman 等效介质 + 相位/透射率扫描 +
查找表自检：相位覆盖 8.81 rad、查表误差 <0.034 rad）。

**工程算例**：TiO$_2$（$n=2.4$）、λ=532 nm，取 $\Lambda=400$ nm、$H=600$ nm。
由 $H_{min}=\lambda/(n-1)=380$ nm 可覆盖 $2\pi$，实际 600 nm 留了 1.6 倍余量；
柱宽从 60 nm 扫到 380 nm，$n_{eff}$ 从约 1.02 升到 2.35，相位从 0 累积到 8.8 rad
（约 1.4 个 $2\pi$）。查表时 24 个单元的平均相位步长 $8.8/24\approx0.37$ rad，
最坏误差半个步长 $0.18$ rad；要压到 0.05 rad 以下，单元数需 ≥90。

## 常见问题

* **相位覆盖不足 2π**：柱高不够或材料折射率低，按 $H\ge\lambda/(n_p-1)$ 加高。
* **相位不单调**：出现共振导致相位回卷，查表会选错单元；避开共振区或改用严格仿真库。
* **EMA 与严格解差很多**：单元尺寸接近 $\lambda/n$，必须用 RCWA；EMA 只作初筛。
* **透射率低**：单元共振/散射强，调整柱高使共振远离工作波长。
* **单元间串扰**：周期过小或相位梯度大（局部周期近似失效），需整体严格仿真验证。
* **高 NA 时效率下降**：大偏折角单元需要更小周期和更严格优化（拓扑优化）。

**适用边界**：等效介质近似在"单元周期小于介质内波长"时有效，通常要求
$\Lambda<\lambda/(2n_{eff})$；一旦单元进入 Mie 共振区（柱内出现多极共振），
$n_{eff}$ 的概念本身失效，相位随尺寸剧烈跳变，必须用 RCWA 建库。另一个常被忽略的
限制是**单元间耦合**：当相邻单元相位差很大（例如高 NA 超透镜边缘）时，"每个单元
独立"的假设破裂，库里的相位不再等于实际相位，需整面严格仿真或做迭代修正。

**实践清单**：

1. 先用等效介质快速扫出相位覆盖，确认高度够用；
2. 再用严格仿真核对首尾单元，偏差大就以严格数据重建库；
3. 建库时同时记录透射率，低透射率单元即使相位对也要剔除；
4. 查表要按相位排序并检查单调性，出现回卷说明落进了共振区；
5. 库的采样密度按目标相位误差反推，一般每个周期不少于二十四点。

## 参考来源

1. Wikipedia, *Effective medium approximations* — https://en.wikipedia.org/wiki/Effective_medium_approximations
2. Wikipedia, *Metamaterial* — https://en.wikipedia.org/wiki/Metamaterial
3. Wikipedia, *Rigorous coupled-wave analysis* — https://en.wikipedia.org/wiki/Rigorous_coupled-wave_analysis
4. *Metasurface Holography over 90% Efficiency in the Visible via Nanoparticle-Embedded-Resin Printing*, arXiv:2109.01141 — https://arxiv.org/abs/2109.01141
