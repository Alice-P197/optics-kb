---
title: 超表面原理：广义 Snell 定律、相位调控与两类相位机制
category: metasurface
tags: [超表面, 超构表面, 广义斯涅尔定律, 相位梯度, 介质天线, 平面光学, 波前调控]
summary: 从惠更斯原理与相位梯度出发解释超表面如何用亚波长单元重构波前，比较传播相位、几何相位与共振相位三种机制的物理限制。
credibility: high
sources:
  - title: Electromagnetic metasurface (Wikipedia)
    url: https://en.wikipedia.org/wiki/Electromagnetic_metasurface
  - title: Geometric phase (Wikipedia)
    url: https://en.wikipedia.org/wiki/Geometric_phase
  - title: Nonlocal Flat Optics (arXiv 2209.02120)
    url: https://arxiv.org/abs/2209.02120
---

## 原理

超表面是**亚波长单元（meta-atom）的二维阵列**，通过在界面处引入空间变化的相位突变
$\varphi(x,y)$，重构透射/反射波前。设界面两侧相位梯度为 $\nabla_\parallel\varphi$，
对每个局部位置应用广义 Snell 定律：

$$
n_t\sin\theta_t-n_i\sin\theta_i=\frac{\lambda}{2\pi}\frac{\mathrm{d}\varphi}{\mathrm{d}x}
$$

$$
\sin\theta_r-\sin\theta_i=\frac{\lambda}{2\pi n_i}\frac{\mathrm{d}\varphi}{\mathrm{d}x}
\quad(\text{反射})
$$

相位梯度就是"局部的横向波矢增量"，因此常数梯度给出偏折、二次相位 $\varphi\propto-r^2$
给出聚焦（超透镜）、螺旋相位 $\varphi=l\phi$ 给出涡旋、任意全息相位给出全息图。

**三种相位机制**：

1. **传播相位**：改变单元横向尺寸以改变等效折射率 $n_{eff}$，配合固定高度 $H$ 累积
   $$
   \varphi=-\frac{2\pi}{\lambda}\,(n_{eff}-1)H
   $$
   需要 $H\ge\lambda/(n_p-1)$ 才能覆盖 $2\pi$；对 TiO₂（$n\approx2.4$）@532 nm 约 380 nm。
   有色散（$\varphi\propto1/\lambda$），对偏振不敏感。
2. **几何相位（Pancharatnam–Berry, PB）**：各向异性单元旋转角度 $\theta$，圆偏振入射时
   $$
   \varphi_{PB}=\pm2\theta
   $$
   符号由入射手性决定。无色散（相位只由转角决定），但只能作用于圆偏振，且共轭手性
   分量携带相反相位（形成"孪生像"）。
3. **共振相位（Mie/等离激元）**：单元处于共振时相位随尺寸剧烈变化，可薄型化，
   但窄带、损耗大。

![介质超表面单元：柱宽 → 等效折射率 → 相位](../_assets/fig_metasurface_unitcell.png)

## 设计方法/流程

1. **确定相位分布**：由目标功能解析给出（透镜/偏折/涡旋/全息），或由 GS 迭代给出。
2. **选机制**：宽带、线偏振 → 传播相位；单波长、圆偏振 → 几何相位；超薄 → 共振相位。
3. **建单元库**：用 RCWA/FDTD 扫单元几何参数（宽度/长度/转角），得到
   $(\varphi, T)$ 查找表，挑选相位覆盖 $2\pi$ 且透射率高的单元。
4. **排布并评估**：把目标相位映射到单元；用严格方法或局部周期近似（LPA）验证效率、
   串扰、偏振转换。
5. **加工**：EBL/DUV/纳米压印 + ALD（TiO₂）/PECVD（Si₃N₄）；深宽比、侧壁角决定效率。

## 关键参数与量级

| 参数 | 典型值 | 说明 |
|---|---|---|
| 单元周期 | 300–500 nm（可见） | 常取 $\lambda/2$ 附近，需 $\Lambda<\lambda/n$ 抑制高阶衍射 |
| 柱高 | 400–700 nm | 满足 $2\pi$ 相位 |
| 材料折射率 | TiO₂ 2.4；Si₃N₄ 2.0；a-Si 3.5 | 越高越易实现 $2\pi$，损耗也越大 |
| 效率（可见超透镜） | 60%–92% | 与 NA、波长、加工有关 |
| 数值孔径 | 0.1–0.9（可见） | 高 NA 需更小周期并考虑矢量效应 |
| 带宽 | 窄带（<5%）为常态 | 色散是超透镜的核心短板 |
| 单层厚度 | 0.5–2 µm | 远薄于传统物镜 |

**工程算例**：设计一个 532 nm 偏折 30° 的超表面：需要的相位梯度
$\mathrm{d}\varphi/\mathrm{d}x=2\pi\sin30°/\lambda=5.9$ rad/µm。单元周期
400 nm 时每格相位差 2.36 rad，小于 $\pi$，不产生高阶衍射（$\Lambda<\lambda$ 时
更是如此）。若周期取 800 nm（$>\lambda$），同样的梯度会让相邻单元相位差 4.7 rad，
出现 $-1$ 级泄漏，实测效率立刻掉一半 —— 这就是"周期必须小于波长"的定量理由。

## 常见问题

* **超透镜有明显色差**：传播相位 $\varphi\propto1/\lambda$，焦距随波长漂移；解法是
  色散工程（多单元组合）、多层设计或计算成像后处理。
* **效率低于仿真**：侧壁角、材料吸收（a-Si 在可见光损耗大）、周期过大导致高阶衍射。
* **几何相位的孪生像**：需要额外偏振滤波或使用"PB + 传播相位"复合单元消除。
* **大角度偏折效率骤降**：局部周期近似失效，需用严格方法 + 优化（拓扑优化）。
* **加工宽高比限制**：可见光 TiO₂ 柱常需 >8:1 深宽比，侧壁倾斜直接降低相位行程。

## 参考来源

1. Wikipedia, *Electromagnetic metasurface* — https://en.wikipedia.org/wiki/Electromagnetic_metasurface
2. Wikipedia, *Geometric phase* — https://en.wikipedia.org/wiki/Geometric_phase
3. *Nonlocal Flat Optics*, arXiv:2209.02120 — https://arxiv.org/abs/2209.02120
4. Wikipedia, *Transformation optics* — https://en.wikipedia.org/wiki/Transformation_optics
