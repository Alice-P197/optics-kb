---
title: DOE 衍射效率的标量理论：二值化上限、台阶量化与适用边界
category: doe
tags: [衍射效率, 标量衍射理论, 二值光栅, 闪耀光栅, 相位量化, 40.5%, 加工误差]
summary: 用傅里叶系数推导二值/多台阶相位光栅的衍射效率，给出 40.5% 二值上限与 sinc² 量化律，并说明标量理论何时失效。
credibility: high
sources:
  - title: Diffraction grating (Wikipedia)
    url: https://en.wikipedia.org/wiki/Diffraction_grating
  - title: Diffraction (Wikipedia)
    url: https://en.wikipedia.org/wiki/Diffraction
  - title: Zone plate (Wikipedia)
    url: https://en.wikipedia.org/wiki/Zone_plate
---

## 原理

标量理论下，周期为 $\Lambda$ 的相位光栅（透过率 $t(x)$）的各级衍射效率等于傅里叶系数模方：

$$
c_m=\frac{1}{\Lambda}\int_0^{\Lambda}t(x)\,e^{-i2\pi m x/\Lambda}\,\mathrm{d}x,
\qquad \eta_m=|c_m|^2
$$

**二值相位光栅**：台阶深度为 $h$，相邻台阶的相位差
$\Delta\varphi=\frac{2\pi}{\lambda}(n-1)h$，占空比（相位段占比）为 $d$。两级振幅为
$e^{i\Delta\varphi}$ 与 $1$，故

$$
c_0=d\,e^{i\Delta\varphi}+(1-d),\qquad
c_m=d\,\mathrm{sinc}(md)\left(e^{i\Delta\varphi}-1\right)e^{-i\pi md}\ (m\neq0)
$$

$$
\Rightarrow\quad \eta_m=4d^2\,\mathrm{sinc}^2(md)\,\sin^2\!\frac{\Delta\varphi}{2}
$$

取 $d=1/2$、$\Delta\varphi=\pi$ 得 $\eta_0=0$，$\eta_{\pm1}=(2/\pi)^2=40.53\%$ —— 这就是
**二值化 40.5% 上限**。

**多台阶（$N=2^q$ 级）闪耀光栅**的 $+1$ 级效率：

$$
\eta_{+1}=\left[\frac{\sin(\pi/N)}{\pi/N}\right]^2=\mathrm{sinc}^2(1/N)
$$

$N=2,4,8,16$ 分别对应 40.5%、81.1%、95.0%、98.7%。连续闪耀光栅（$N\to\infty$）理论
效率 100%，所需台阶深度

$$
h=\frac{\lambda}{n-1}
$$

**适用边界**：标量理论要求周期 $\Lambda\gg\lambda$ 且衍射角小。经验判据
$\Lambda\ge5\lambda$ 时误差通常 <5%；$\Lambda\sim\lambda$、高 NA、强偏振依赖时误差可达
数十个百分点，必须用 RCWA / FDTD 等严格方法。

![二值光栅各级效率与多台阶量化效率](../_assets/fig_doe_efficiency.png)

## 设计方法/流程

1. 选拓扑：二值（易加工、效率 ≤40.5%）、多台阶（$N$=$2^q$ 需 $q$ 次套刻）、连续浮雕
   （灰度/激光直写，效率最高）。
2. 由目标效率反推 $N$：$\eta>\eta_{target}$ → $N\ge\pi/\arcsin(\sqrt{\eta})$。
3. 定台阶深度：$h=\lambda/[(n-1)N]$；熔石英（$n=1.457$ @532 nm）全程 1.16 µm。
4. 分配给各台阶的宽度按相位分布 $\varphi(x,y)$ 量化（见 `code/gs_phase_retrieval.py`
   的 `quantize_phase`）。
5. 加工误差评估：侧壁角误差使有效占空比偏离 50%、刻蚀深度误差直接改变 $\Delta\varphi$；
   深度误差 $\delta h$ 引起效率 $\propto\cos^2(\pi\delta h/h_{\pi})$ 量级下降。
6. 用严格方法（RCWA）复核最小特征尺寸小于 $2\lambda$ 的结构。

## 关键参数与量级

| 结构 | 理论效率 | 加工方式 | 备注 |
|---|---|---|---|
| 二值相位光栅 | 40.5%（±1 级各） | 单次光刻 | 0 级可完全抑制 |
| 4 台阶 | 81.1% | 2 次套刻 | 套刻误差敏感 |
| 8 台阶 | 95.0% | 3 次套刻 | DOE 常用平衡点 |
| 16 台阶 | 98.7% | 4 次套刻 | 高精度需求 |
| 连续闪耀 | 100% | 灰度/直写/纳米压印 | 实际 90–97% |
| 熔石英全程深度 | 1.16 µm @532 nm | — | $h=\lambda/(n-1)$ |
| 深度误差容忍 | $\pm5\%$ → 效率损失 <1.5% | — | $\pm10\%$ 损失 ~6% |

代码参考：`code/doe_grating.py`（解析公式 + FFT 数值对照，自检：二值 ±1 级 40.53%、
0 级 3.7e-33）。

**工程算例**：532 nm、熔石英 $n=1.457$，二值相位板要 $
\Delta\varphi=\pi$，深度
$h=\lambda/[2(n-1)]=582$ nm；若刻蚀偏深 5%（611 nm），$\Delta\varphi=1.05\pi$，
零级效率从 0 升到 $(2d-1)^2+4d(1-d)\cos^2(\Delta\varphi/2)\approx0.6\%$ ——
这正是"零级压不下去"的最常见原因。多台阶时把 $h$ 按 $N$ 等分，8 台阶每级 72.7 nm，
套刻错位 20 nm 就相当于相位误差 $9°$。

## 常见问题

* **仿真效率 95%，实测只有 60%**：常见原因是侧壁角（非垂直）、套刻错位、边缘粗糙度散射、
  镀膜反射；先用严格方法算一遍"实际面形"。
* **零级压不下去**：深度误差导致 $\Delta\varphi\neq\pi$，$\eta_0=(1-2d)^2+4d(1-d)\cos^2(\Delta\varphi/2)$
  对深度非常敏感，需把 $\Delta\varphi$ 控制在 $\pi\pm0.05$ rad。
* **周期接近波长时理论效率偏高**：标量理论失效，需 RCWA。
* **偏振敏感**：高深宽比结构对 TE/TM 效率不同，标量理论无法区分。
* **宽谱使用**：深度按中心波长设计，带宽内效率按 $\cos^2$ 型下降。

**实践清单**（按优先级排序）：

1. 先算周期与波长之比，小于五就不要相信标量效率，直接排严格仿真；
2. 再算台阶数与量化效率，八级通常就是成本与性能的平衡点；
3. 用深度误差反推零级泄漏，深度控制不住就先解决工艺再做设计；
4. 侧壁角与套刻误差要在仿真里显式建模，否则实测一定会低一大截；
5. 交付前用严格方法复核最小特征尺寸处的效率，并写明测试口径。

最后补充一个容易被忽略的效率项：**界面反射**。每增加一个空气与介质的界面，就会损失
约百分之四的反射（垂直入射、折射率一点五左右），双面就是百分之八。这也是为什么
高指标衍射元件通常要做增透镀膜，而镀膜本身的相位又会叠加到设计相位上，必须一起
标定。把这几项写成一张效率预算表，实测与仿真对不上的时候逐项排查，比反复重跑算法
有效得多。

## 参考来源

1. Wikipedia, *Diffraction grating* — https://en.wikipedia.org/wiki/Diffraction_grating
2. Wikipedia, *Diffraction* — https://en.wikipedia.org/wiki/Diffraction
3. Wikipedia, *Zone plate* — https://en.wikipedia.org/wiki/Zone_plate
4. RP Photonics, *Diffraction Gratings* — https://www.rp-photonics.com/diffraction_gratings.html
