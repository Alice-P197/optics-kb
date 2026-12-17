---
title: 薄透镜与厚透镜公式：焦距、主平面与光焦度
category: lens_design
tags: [薄透镜, 厚透镜, 镜头公式, 主平面, 光焦度, 焦距, 后焦距, 数值孔径]
summary: 从 lensmaker 公式出发给出薄/厚透镜的焦距、主平面与后焦距计算，配套 NA/F#/景深公式与数值自检，是镜头设计的"一阶工具箱"。
credibility: high
sources:
  - title: Focal length (Wikipedia)
    url: https://en.wikipedia.org/wiki/Focal_length
  - title: Lens (Wikipedia)
    url: https://en.wikipedia.org/wiki/Lens
  - title: Numerical aperture (Wikipedia)
    url: https://en.wikipedia.org/wiki/Numerical_aperture
  - title: F-number (Wikipedia)
    url: https://en.wikipedia.org/wiki/F-number
---

## 原理

**厚透镜（lensmaker）公式**（两侧空气）：

$$
\frac{1}{f}=(n-1)\left[\frac{1}{R_1}-\frac{1}{R_2}+\frac{(n-1)d}{nR_1R_2}\right]
$$

$d=0$ 时退化为薄透镜公式。符号约定：光沿 $+z$，$R>0$ 表示曲率中心在透镜右侧。

**主平面位置**（相对两顶点）：

$$
h_1=-\frac{f(n-1)d}{nR_2},\qquad h_2=-\frac{f(n-1)d}{nR_1}
$$

**后焦距（BFL）**：从后顶点到后焦点的距离

$$
\mathrm{BFL}=f\left(1-\frac{(n-1)d}{nR_1}\right)
$$

**光焦度** $\phi=1/f$，两片组合：

$$
\phi=\phi_1+\phi_2-d\phi_1\phi_2
$$

**NA 与 F/#**：

$$
\mathrm{NA}\approx\frac{D}{2f}=\frac{1}{2F_\#},\qquad
F_\#=\frac{f}{D},\quad\text{工作 }F_\#=(1+m)F_\#
$$

**Airy 半径与焦深**：

$$
r_{Airy}=1.22\lambda F_\#,\qquad \mathrm{DOF}=\pm\frac{\lambda}{2\mathrm{NA}^2}
$$

**摄影景深**（弥散圆 $c$）：

$$
\mathrm{DOF}\approx\frac{2Nc(1+m)}{m^2},\qquad H=\frac{f^2}{Nc}+f
$$

![薄透镜与双胶合光路示意](../_assets/fig_lens_layout.png)

## 设计方法/流程

1. **由指标反推**：给定 $f$ 与 $D$（或 F/#），算光焦度与曲率半径组合。
2. **选形状（bending）**：同样光焦度下不同 $R_1/R_2$ 组合的球差不同；弯月/等凸各有适用。
3. **算主平面与 BFL**：厚透镜的主平面可能落在透镜外，装配时必须用 BFL 而非 $f$。
4. **算衍射极限**：Airy 半径、焦深，判断像差容限（像差 < 焦深量级才有意义）。
5. **验证**：用光线追迹核对 $f$、BFL 与公式（差 <2% 说明近轴近似可接受）。

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| 对称双凸 $R$=±100 mm, $n$=1.5168 | $f$=96.75 mm | 公式直算 |
| 平凸 $R_1$=100 mm | $f$=193.8 mm | $f=R/(n-1)$ |
| F/2 | NA=0.25 | 小角度近似 |
| Airy 半径（550 nm, F/2） | 1.34 µm | $1.22\lambda F_\#$ |
| 焦深（NA 0.25） | 8.8 µm | $\lambda/\mathrm{NA}^2$ |
| 超焦距（50 mm, F/8, c=30 µm） | 10.5 m | $f^2/(Nc)+f$ |

代码参考：`code/lens_design_formulas.py`（lensmaker、两片组合、NA↔F#、Airy、DOF、
超焦距、Sellmeier、消色差分配，自检：双凸 96.75 mm、F/2↔NA 0.250、DOF 8.80 µm、
超焦距 10.47 m）。

**工程算例**：$R_1$=+51.68 mm、$R_2$=-51.68 mm、$d$=6 mm、$n$=1.5168 的厚透镜，
厚透镜公式给 $f$=51.0 mm、BFL=48.0 mm、主面在透镜内约 3 mm 处；若按薄透镜公式
（$f$=50 mm）直接量 50 mm 装焦面，会有 2 mm 离焦 —— 对 $F$/2 系统相当于 20 个焦深，
必须用实测 BFL 或软件给出的后焦距装配。

## 常见问题

* **用 $f$ 当装配距离**：厚透镜要用 BFL，尤其大曲率/厚透镜。
* **NA 与 F/# 换算在高速镜头失效**：$NA=1/(2F_\#)$ 只在傍轴成立，F/1 时误差很大。
* **对称双凸就是"最好"**：球差最小时通常不是等凸，而是接近"最佳弯曲"形状。
* **忽略工作 F/#**：微距/有限共轭下 $F_\#(1+m)$ 变大，衍射极限变差。
* **DOF 公式混用**：Rayleigh 焦深（波动光学）与摄影景深（几何弥散圆）是两套判据。

再补充一个实用换算：如果只知道薄透镜焦距而需要装配距离，可以用主面位置公式先算出
主面相对顶点的偏移，再用后焦距定位焦面。对于正弯月厚透镜，后主面常常落在透镜之外，
这时"焦距"这个数在机械设计里几乎不能直接用。养成"先算主面再谈距离"的习惯，可以
避免大量返工。

再补充一个数值经验：当透镜中心厚度小于口径的十分之一时，薄透镜公式的焦距误差通常
在百分之一以内，可以放心使用；当厚度接近口径的五分之一时，误差可达百分之五以上，
必须用厚透镜公式并核对主面位置。这个判据能帮助快速判断是否需要展开完整计算。

最后提醒：所有公式都在空气中成立，若透镜浸在液体中或胶合在棱镜上，必须把两侧折射率代入一般形式，否则焦距会算错一大截。

这套公式的适用范围是球面、均匀介质与近轴条件；遇到非球面或梯度折射率材料，必须直接做光线追迹，公式只能作为初值参考。

最后，把常用数值记成一个手感：口径五十毫米、焦距一百毫米的球面单透镜约等于两倍焦比，此时衍射焦深约十几微米，而球差往往是它的数倍，所以单透镜几乎总是像差受限而非衍射受限。

## 参考来源

1. Wikipedia, *Focal length* — https://en.wikipedia.org/wiki/Focal_length
2. Wikipedia, *Lens* — https://en.wikipedia.org/wiki/Lens
3. Wikipedia, *Numerical aperture* — https://en.wikipedia.org/wiki/Numerical_aperture
4. Wikipedia, *F-number* — https://en.wikipedia.org/wiki/F-number
5. Wikipedia, *Depth of field* — https://en.wikipedia.org/wiki/Depth_of_field
