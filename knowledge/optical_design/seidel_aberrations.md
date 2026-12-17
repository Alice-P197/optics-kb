---
title: Seidel 像差：五类主阶像差的来源、定标律与校正顺序
category: optical_design
tags: [Seidel像差, 球差, 彗差, 像散, 场曲, 畸变, 像差校正, 光线追迹]
summary: 用波前展开建立五类 Seidel 像差的表达式与孔径/视场定标律，给出实际光路中的校正顺序与"像差平衡"思想。
credibility: high
sources:
  - title: Optical aberration (Wikipedia)
    url: https://en.wikipedia.org/wiki/Optical_aberration
  - title: Spherical aberration (Wikipedia)
    url: https://en.wikipedia.org/wiki/Spherical_aberration
  - title: Coma (optics) (Wikipedia)
    url: https://en.wikipedia.org/wiki/Coma_%28optics%29
  - title: Petzval field curvature (Wikipedia)
    url: https://en.wikipedia.org/wiki/Petzval_field_curvature
---

## 原理

三阶（Seidel）像差的波前可写成孔径坐标 $(\rho,\theta)$ 与视场 $H$ 的多项式：

$$
W(\rho,\theta;H)=\underbrace{W_{040}\rho^4}_{\text{球差}}
+\underbrace{W_{131}H\rho^3\cos\theta}_{\text{彗差}}
+\underbrace{W_{222}H^2\rho^2\cos^2\theta}_{\text{像散}}
+\underbrace{W_{220}H^2\rho^2}_{\text{场曲}}
+\underbrace{W_{311}H^3\rho\cos\theta}_{\text{畸变}}
$$

**定标律**（设计时最重要的直觉）：

| 像差 | 波前依赖 | 横向像差依赖 | 说明 |
|---|---|---|---|
| 球差 | $\rho^4$、与视场无关 | $\propto h^3$ | 轴上唯一主阶像差 |
| 彗差 | $H\rho^3$ | $\propto Hh^2$ | 轴上为 0，随视场线性 |
| 像散 | $H^2\rho^2$ | $\propto H^2h$ | 子午/弧矢焦点分离 |
| 场曲 | $H^2\rho^2$ | 焦面弯曲 | Petzval 和 $\sum\phi/n$ |
| 畸变 | $H^3\rho$ | 像位置偏移 | 不影响清晰度，只改位置 |

**Petzval 和**：

$$
\frac{1}{R_p}=\sum_i\frac{\phi_i}{n_i}
$$

场曲由 Petzval 和决定，**无法**仅靠正透镜消除（需要负光焦度分离，即"正负正"结构）。

**像差平衡**：单透镜球差可通过"弯曲（bending）"最小化；实际系统常让各类像差在视场内
互相抵消（如用负球差补偿正球差），这叫像差平衡，是镜头设计的核心技巧。

![单透镜的 Seidel 像差：孔径定标与弯曲扫描（由 code/seidel_aberrations.py 生成）](../_assets/code_seidel.png)

## 设计方法/流程

1. **算一阶量**：焦距、F/#、视场、光阑位置（决定彗差/像散的分配）。
2. **校轴上像差**：先消球差（弯曲、分裂透镜、非球面）。
3. **校轴外像差**：加视场，压彗差（光阑位置、对称结构），再压像散/场曲（正负分离、
   弯月厚透镜、场平镜）。
4. **看畸变**：最后处理（光阑对称结构天然消畸变）。
5. **像差平衡**：把残余像差在视场内分配（如允许边缘视场略差以换取中心极好）。
6. **验证**：用光线追迹算波前/点列图/MTF，与 Seidel 分析对照。

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| 单透镜球差（f/2, f=50 mm） | 数波长 | 弯曲可降低 ~3–5 倍 |
| 彗差（1° 视场，f/2） | 0.5–2 波长 | 与光阑位置强相关 |
| 像散（5° 视场） | 1–5 波长 | 广角系统主要难点 |
| Petzval 和 | $\sum\phi/n$ | 决定场曲 |
| 衍射焦深 | $\pm\lambda/(2\mathrm{NA}^2)$ | 像差应小于此量级 |
| 非球面项 | $\propto r^4$ 及以上 | 直接抵消球差 |

代码参考：`code/seidel_aberrations.py`（真实光线追迹 + 径向 Zernike 拟合，自检：球差
孔径定标 ×16.9（理论 16）、彗差视场定标 ×2.00（理论 2））。

**工程算例**：$f$=50 mm、$F$/2 的单片冕牌透镜（$n$=1.5168），孔径 25 mm。本仓库代码
追迹得球差随孔径四次方增长：孔径 6 mm→12 mm 时波前球差增大 16.9 倍；视场从 0.5°到
1.0°，彗差正好翻倍。若要把轴上球差压到 0.1λ 以内，可把孔径缩到约 $F$/8，或改用
"弯月 + 非球面"把 $W_{040}$ 抵消。

## 常见问题

* **只优化球差忽略场曲**：轴上很好像面是弯的，边缘视场离焦。
* **用正透镜压场曲**：场曲需要负光焦度分离，正透镜只会加剧。
* **光阑位置不当**：光阑远离透镜会引入彗差，对称结构可自动抵消。
* **混淆"像差小"与"MTF 好"**：MTF 是对比度传递，与像差分布（尤其相位）相关。
* **忽略色差与单色像差的耦合**：不同波长的球差不同（球色差）。

实际设计里还要理解"像差平衡"的操作含义：把一个正的球差与一个负的球差按比例叠加，
可以让剩余波前在某一段孔径内更平，代价是边缘更陡。这种做法的收益取决于使用孔径，
并不存在绝对最优。所以评价像差时一定要说明"在什么孔径、什么视场、什么波长下"，
脱离条件的像差值没有可比性。

## 参考来源

1. Wikipedia, *Optical aberration* — https://en.wikipedia.org/wiki/Optical_aberration
2. Wikipedia, *Spherical aberration* — https://en.wikipedia.org/wiki/Spherical_aberration
3. Wikipedia, *Coma (optics)* — https://en.wikipedia.org/wiki/Coma_%28optics%29
4. Wikipedia, *Petzval field curvature* — https://en.wikipedia.org/wiki/Petzval_field_curvature
5. Wikipedia, *Astigmatism* — https://en.wikipedia.org/wiki/Astigmatism
