---
title: 几何相位（Pancharatnam–Berry 相位）：自旋-轨道相互作用与偏振器件
category: metasurface
tags: [几何相位, PB相位, 自旋轨道相互作用, 圆偏振, 各向异性单元, 偏振转换, 无色散]
summary: 用琼斯矩阵推导各向异性单元旋转产生的 ±2θ 几何相位，说明自旋-轨道耦合、手性选择规则与宽带的来源，并给出设计约束。
credibility: high
sources:
  - title: Geometric phase (Wikipedia)
    url: https://en.wikipedia.org/wiki/Geometric_phase
  - title: Jones calculus (Wikipedia)
    url: https://en.wikipedia.org/wiki/Jones_calculus
  - title: Completely Spin-Decoupled Geometric Phase of Metasurface (arXiv 2208.04143)
    url: https://arxiv.org/abs/2208.04143
  - title: Demonstration of a Polarization-Agnostic Geometric Phase in Nonlocal Metasurfaces (arXiv 2302.13215)
    url: https://arxiv.org/abs/2302.13215
---

## 原理

一个各向异性单元（快轴与 $x$ 轴夹角 $\theta$）的琼斯矩阵可写成本征偏振基下的对角矩阵再旋转：

$$
J(\theta)=R(\theta)\begin{pmatrix}e^{i\varphi_u}&0\\0&e^{i\varphi_v}\end{pmatrix}R(-\theta),
\qquad R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}
$$

用圆偏振基 $\hat e_\pm=(\hat x\pm i\hat y)/\sqrt2$ 展开，入射左旋圆偏振 $|L\rangle$ 经
$J(\theta)$ 后：

$$
J(\theta)|L\rangle=\underbrace{\frac{e^{i\varphi_u}+e^{i\varphi_v}}{2}|L\rangle}_{\text{同手性（不偏转）}}
+\underbrace{\frac{e^{i\varphi_u}-e^{i\varphi_v}}{2}\,e^{\pm i2\theta}|R\rangle}_{\text{反手性，带几何相位}}
$$

即**反转手性的分量**额外获得

$$
\varphi_{PB}=\pm2\theta
$$

的相位，符号由入射手性（$\pm$）决定。这就是几何相位/自旋-轨道相互作用：自旋（偏振手性）
翻转时轨道（相位/波前）获得与转角成正比的相位。

**关键性质**：

* **无色散**：$\varphi$ 只由几何转角决定，与 $\lambda$ 无关 —— 这是几何相位超透镜能
  做到宽带（甚至白光）的根本原因；
* **只作用于圆偏振**，且两种手性得到相反相位（共轭波前）—— 若不滤掉同手性分量，
  会看到"孪生像"；
* 单元只需旋转，加工宽容度高于尺寸扫描（只对转角精度敏感）。

**自旋-轨道耦合**：$\varphi_{PB}=\sigma 2\theta$（$\sigma=\pm1$ 为入射螺旋度）。若让转角
随位置线性变化（$\theta=\alpha x$），则获得额外波矢 $\Delta k_\perp=2\sigma\alpha$，实现
偏振相关的分束（spin-Hall 效应）。

## 设计方法/流程

1. **选定工作偏振**：左旋/右旋入射；用四分之一波片 + 偏振片分离出目标手性。
2. **由目标相位反解转角**：$\theta=\varphi_{target}/2$（对单一手性），转角范围
   $0$–$\pi$ 即可覆盖 $2\pi$ 相位。
3. **单元设计**：需要 $\varphi_u-\varphi_v=\pi$（半波片条件）才能让偏振转换效率最大；
   介质柱用矩形截面（长短轴不等）实现，扫描长宽得到目标相位延迟。
4. **消除同手性泄漏**：同手性分量不带相位（相当于零级），可用偏振滤波或双层/复合
   单元（"spin-decoupled"设计）让两个手性各自独立编码。
5. **验证**：测圆偏振消光比、聚焦效率、焦距随波长的漂移（几何相位应几乎无色散）。

## 关键参数与量级

| 参数 | 典型值 | 说明 |
|---|---|---|
| 相位范围 | $2\theta$，$\theta\in[0,\pi]$ | 完整 $2\pi$ |
| 偏振转换效率 | 70%–95% | 依赖半波片条件 |
| 同手性泄漏 | 5%–20% | 未优化时的主要损耗 |
| 宽带能力 | 数十至数百 nm | 相位与波长无关 |
| 转角加工误差 | <2° | 对应相位误差 <4° |
| 单元周期 | 300–500 nm | 与传播相位超表面相同 |

**工程算例**：λ=633 nm、单元周期 400 nm、矩形柱长短轴相位延迟 $\delta=175°$
（不是理想 180°），偏振转换效率 $\sin^2(\delta/2)=99.5\%$，但同手性泄漏
$\cos^2(\delta/2)\approx0.5\%$；若相位延迟只有 150°，泄漏升到 6.7% —— 这是
"零级/孪生像"的来源。转角误差 1° 带来 $2°$ 相位误差，$l$=10 的涡旋相位误差会被放大
到 $20°$，所以 PB 器件对**转角**而不是对尺寸最敏感。

## 常见问题

* **聚焦出现两个对称像**：同手性分量未滤除，两分量各自成像（一个带相位一个不带）。
* **效率随波长变化**：虽然相位无色散，但单元的偏振转换效率 $\sin^2(\delta/2)$ 有波长
  依赖（$\delta$ 随 $\lambda$ 变），因此效率仍有色散。
* **线偏振入射效果差**：线偏振是两手性的叠加，得到两个共轭波前（对称分束）。
* **转角的量化误差**：加工转角误差直接变成相位误差（$2\times$ 放大），需高精度对准。
* **手性判读错误**：入射手性定义（左/右旋）在不同文献约定不同，务必与器件测试一致。

## 参考来源

1. Wikipedia, *Geometric phase* — https://en.wikipedia.org/wiki/Geometric_phase
2. Wikipedia, *Jones calculus* — https://en.wikipedia.org/wiki/Jones_calculus
3. *Completely Spin-Decoupled Geometric Phase of Metasurface*, arXiv:2208.04143 — https://arxiv.org/abs/2208.04143
4. *Demonstration of a Polarization-Agnostic Geometric Phase in Nonlocal Metasurfaces*, arXiv:2302.13215 — https://arxiv.org/abs/2302.13215
5. Wikipedia, *Spin angular momentum of light* — https://en.wikipedia.org/wiki/Spin_angular_momentum_of_light
