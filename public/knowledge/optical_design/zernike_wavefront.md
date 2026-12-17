---
title: Zernike 多项式与波前拟合：从干涉图到像差系数
category: optical_design
tags: [Zernike多项式, 波前拟合, 正交多项式, RMS, Strehl比, 干涉检测, 自适应光学]
summary: 给出 Zernike 多项式的定义、正交性与经典像差的对应关系，说明最小二乘拟合、RMS/Strehl 换算与拟合中的常见陷阱。
credibility: high
sources:
  - title: Zernike polynomials (Wikipedia)
    url: https://en.wikipedia.org/wiki/Zernike_polynomials
  - title: Wavefront (Wikipedia)
    url: https://en.wikipedia.org/wiki/Wavefront
  - title: Strehl ratio (Wikipedia)
    url: https://en.wikipedia.org/wiki/Strehl_ratio
  - title: Optical aberration (Wikipedia)
    url: https://en.wikipedia.org/wiki/Optical_aberration
---

## 原理

Zernike 多项式在单位圆内正交，用极坐标 $(\rho,\theta)$ 定义：

$$
Z_n^m(\rho,\theta)=R_n^{|m|}(\rho)
\begin{cases}\cos(m\theta),&m\ge0\\ \sin(|m|\theta),&m<0\end{cases}
$$

$$
R_n^{|m|}(\rho)=\sum_{k=0}^{(n-|m|)/2}\frac{(-1)^k(n-k)!}{k!\left(\frac{n+|m|}{2}-k\right)!\left(\frac{n-|m|}{2}-k\right)!}\rho^{n-2k}
$$

**正交性**：

$$
\frac{1}{\pi}\iint_{D}Z_n^m Z_{n'}^{m'}\,\rho\,\mathrm{d}\rho\,\mathrm{d}\theta
=\frac{1}{n+1}\delta_{nn'}\delta_{mm'}
$$

前几项与经典像差：

| 项 | 名称 | 对应 |
|---|---|---|
| $Z_0^0$ | piston | 常数相位 |
| $Z_1^{\pm1}$ | tilt | 倾斜（像移） |
| $Z_2^0$ | defocus | 离焦（与 $W_{020}$ 差 piston/defocus 混合） |
| $Z_2^{\pm2}$ | astigmatism | 像散 |
| $Z_3^{\pm1}$ | coma | 彗差 |
| $Z_3^{\pm3}$ | trefoil | 三叶草 |
| $Z_4^0$ | spherical | 球差（$\approx W_{040}$） |

**拟合**：给定波前采样 $W$，最小二乘

$$
\mathbf a=(\mathbf Z^{\mathsf T}\mathbf Z)^{-1}\mathbf Z^{\mathsf T}\mathbf W
$$

因为正交，$\mathbf Z^{\mathsf T}\mathbf Z$ 近似对角，直接 `pinv` 即可。

**RMS 与 Strehl**：

$$
\mathrm{RMS}^2=\sum_{j\ge2}\frac{a_j^2}{n_j+1},\qquad
\mathrm{Strehl}\approx e^{-(2\pi\,\mathrm{RMS})^2}
$$

![Zernike 前 9 项像差波前](../_assets/fig_zernike_wavefront.png)

## 设计方法/流程

1. **采集波前**：干涉仪（相移/载频）、Shack–Hartmann 传感器、或相位恢复。
2. **解包裹**：把 $2\pi$ 包裹相位展开（质量引导/最小二乘）。
3. **去 tilt/piston**：tilt 是测量对准误差，通常先扣除；piston 无意义。
4. **拟合**：在单位圆掩模内拟合到 Noll 序号的基；项数按需（低阶系统 15 项够，
   自由曲面可用 37/64 项）。
5. **换算**：算 RMS（waves）→ Strehl；与规格对比（如 RMS<0.07λ 对应 Strehl>0.8）。
6. **回代**：把系数转成面形误差（$\times\lambda/2$ 反射式）或镜面补偿量。

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| 项数 | 15（低阶）/ 37 / 64 | 与波前复杂度匹配 |
| RMS→Strehl | $e^{-(2\pi RMS)^2}$ | RMS=0.05λ → Strehl 0.91 |
| 衍射极限判据 | RMS < λ/14 (0.071λ) | Strehl > 0.8（Maréchal） |
| 面形误差→波前 | ×2（反射） | 反射镜面形误差加倍 |
| 测量重复性 | λ/100–λ/1000 | 取决于干涉仪 |

代码参考：`code/zernike_wavefront.py`（径向多项式、Noll 索引、最小二乘拟合、
RMS/Strehl，自检：拟合残差 2e-16、系数恢复 0.3000、正交性相关系数 <0.03）。

**工程算例**：一块 50 mm 口径的反射镜，面形误差 RMS=λ/20（632.8 nm 下 31.6 nm），
反射波前误差加倍为 λ/10；按 Maréchal 近似 Strehl
$=e^{-(2\pi\times0.1)^2}=0.67$，已低于 0.8 的"衍射极限"判据 —— 所以反射镜的面形
通常要求 RMS<λ/40（波前 λ/20）才能接近衍射极限。这个换算在望远镜/激光系统中每天都要用。

## 常见问题

* **拟合残差大且项数加了也没用**：未解包裹、掩模外数据参与拟合、或存在非圆孔径。
* **tilt 混进像差**：测量对准误差，应先扣除 tilt 再评估。
* **把 Zernike 系数当 Seidel 系数**：两者差常数因子与低阶混合，不能直接互换
  （尤其 defocus 与球差）。
* **非圆孔径用圆形 Zernike**：矩形/离轴孔径需用对应的正交多项式（如 Forbes Q）。
* **Strehl 在像差大时失效**：Maréchal 近似只在 RMS<0.1λ 时可靠。

最后说明拟合项数该怎么选。项数太少，残差里会混入未建模成分；项数太多，会把噪声
也拟合成系数，尤其在边缘采样稀疏处产生虚假的高阶项。实用判据是：增加到某一项数后
残差不再明显下降，且新增系数小于测量重复性，就可以停止。一般成像系统用十五项、
自由曲面用三十七项已经足够。

最后补充一个易错点：用干涉仪测反射镜时，测得的相位是双程光程差，换算波前需要除以
二；换算面形误差时还要再除以二。三层换算中任何一步漏掉，都会把误差高估或低估四倍。
规范做法是在报告里明确写出"这是波前误差还是面形误差"，并把换算系数标注在图表上。

实践中最稳妥的验证方法是：把拟合出的系数代回原波前，检查残差是否已接近测量噪声水平，残差图里若还有明显结构，说明项数不足。

总结一句：拟合的价值在于把复杂波前压缩成少量可解释的数字，便于与规格、与其他系统对比，而不是替代对波前本身的观察。

## 参考来源

1. Wikipedia, *Zernike polynomials* — https://en.wikipedia.org/wiki/Zernike_polynomials
2. Wikipedia, *Wavefront* — https://en.wikipedia.org/wiki/Wavefront
3. Wikipedia, *Strehl ratio* — https://en.wikipedia.org/wiki/Strehl_ratio
4. Wikipedia, *Optical aberration* — https://en.wikipedia.org/wiki/Optical_aberration
