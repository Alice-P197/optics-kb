---
title: 时空涡旋（STOV）：相位绕时间维旋转的新自由度
category: vortex
tags: [STOV, 时空涡旋, 横向OAM, 自旋轨道相互作用, 超快光学, 相位奇点, 本机PDF]
summary: 基于本机 PDF《Spatiotemporal vortex pulses》（Bliokh 2021）与《Free-space propagation of STOVs》（Hancock 2019）整理：时空涡旋的构造、横向 OAM 与传播稳定性。
credibility: high
source_type: local

sources:
  - title: Hancock et al., Mode structure and orbital angular momentum of spatiotemporal optical vortex (STOV) pulses (arXiv 2103.03263)
    url: https://arxiv.org/abs/2103.03263
  - title: Optical vortex (Wikipedia)
    url: https://en.wikipedia.org/wiki/Optical_vortex
  - title: Orbital angular momentum of light (Wikipedia)
    url: https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
---

## 原理

传统 OAM 涡旋的相位绕**空间方位角**旋转：$e^{il\phi}$，其中 $\phi=\arctan(y/x)$，
角动量沿传播方向（纵向）。**时空涡旋（spatiotemporal optical vortex, STOV）**把相位奇点
放到**时空平面** $(x,t)$（或 $(x,z)$ 类空平面）里：

$$
E(x,t)\propto\left(\frac{x+i\,c\,t}{w}\right)^{|l|}e^{-\frac{x^2+c^2t^2}{w^2}}e^{-i\omega_0 t}
$$

其相位绕 $(x,t)$ 平面旋转，携带的角动量是**横向**的（垂直于传播方向），这是与普通 OAM
最本质的区别。

据本机 PDF（Bliokh, *Spatiotemporal Vortex Pulses: Angular Momenta and Spin-Orbit
Interaction*, 2021）的分析：STOV 存在标量与矢量（Bessel 型）解；论文计算了自旋与轨道
角动量的**局域密度**与**积分值**，并预言了横向自旋与 OAM 耦合的可观测自旋-轨道相互作用
现象。

据另一篇本机 PDF（Hancock, Zahedpour, Goffin, Milchberg, *Free-space propagation of
spatio-temporal optical vortices*, 2019）：STOV 最初是在**自聚焦崩塌被抑制**的非线性
自引导过程中被发现的一种普适结构；该文进一步证明 STOV 可以在**自由空间中线性产生与
传播**，并用瞬态光栅单发超连续光谱干涉（TG-SSSI）实现了单发振幅/相位成像，验证了
时空中的 OAM 守恒与"时空内能量流"的调制。

**为什么重要**：STOV 把 OAM 从"横向模式"扩展为"时空模式"，让超短脉冲也拥有可设计的
角动量结构；在强场物理（谐波产生、粒子加速）、超快成像与量子光学中都有潜在应用。

## 设计方法/流程

1. **产生**：用相位调制器在频域引入涡旋相位（$e^{il\phi}$ 作用于 $(x,\omega)$ 平面），
   或用脉冲整形器（SLM + 光栅）直接合成 $(x,t)$ 涡旋。
2. **诊断**：需要单发、时空分辨的测量（TG-SSSI、时间分辨干涉、streak camera）。
3. **传播计算**：用二维（$x$-$t$）或三维时空传播模型；注意时空耦合项（时空像差）。
4. **与物质作用**：在非线性介质中观察拓扑荷守恒（倍频时 $l_{2\omega}=2l_\omega$）。
5. **指标**：拓扑荷、脉冲宽度、时空耦合系数、角动量密度分布。

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| 拓扑荷 | $|l|$=1–40（倍频后可达更高） | 受时空分辨率限制 |
| 脉宽 | fs–ps | 时空涡旋必须用脉冲实现 |
| 横向 OAM | 垂直于传播方向 | 与普通 OAM 正交的新分量 |
| 频域奇点位置 | 可控（用于波长调谐） | 见级联非线性倍频研究 |
| 诊断分辨率 | 数十 fs / 数 µm | TG-SSSI 单发 |

**工程算例**：λ=800 nm、脉宽 30 fs、拓扑荷 $l$=3 的 STOV，若时空分辨率做到
$\Delta x$=5 µm、$\Delta t$=3 fs，则一个 $2\pi$ 相位绕行的圆周上约有 10 个采样点，
足够还原相位奇点；若脉宽拉长到 300 fs（$\Delta t$ 分辨率不足），涡旋会退化成
"带横向相位倾斜的普通脉冲"。诊断带宽是 STOV 实验的第一道门槛，这也是为什么文献
普遍采用单发超连续光谱干涉而不是普通相机。

## 常见问题

* **把 STOV 当普通 OAM**：其角动量是横向的，测量方法（如旋转多普勒）不适用。
* **看不到时空耦合**：需要足够短的脉冲与足够高的时空分辨率，否则退化为普通涡旋。
* **传播后结构退化**：时空像差（spatiotemporal astigmatism）导致模式畸变。
* **诊断设备不足**：常规相机只能测强度积分，必须用单发时空干涉。
* **拓扑荷符号约定**：不同文献对 $(x\pm ict)$ 的写法不一致。

## 参考来源

1. 本机 PDF《Mode structure and orbital angular momentum of spatiotemporal optical vortex
   (STOV) pulses》(Bliokh, 2021) —
   `Bliokh_2021_Spatiotemporal_vortex_pulses.pdf`
   （摘要 + 引言 + 角动量分析结论的整理）
2. 本机 PDF《Free-space propagation of spatio-temporal optical vortices (STOVs)》
   (Hancock et al., 2019) —
   `Hancock_2019_Spatiotemporal_optical_vortices.pdf`
3. arXiv:2103.03263 — https://arxiv.org/abs/2103.03263
4. Wikipedia, *Optical vortex* — https://en.wikipedia.org/wiki/Optical_vortex
