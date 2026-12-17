---
title: 拉盖尔-高斯涡旋光束的传输：光斑尺寸与相位演化
category: vortex
tags: [LG光束, 涡旋传输, 光斑尺寸, 相位分布, Gouy相位, 衍射, 本机PDF]
summary: 基于本机 PDF《拉盖尔高斯涡旋光束的传输》（物理学报 2011）整理：LG 涡旋传播后光斑尺寸不能用高斯公式描述、等相位线由射线变为弧线，并给出定量判据与工程含义。
credibility: high
source_type: local

sources:
  - title: Laguerre polynomials (Wikipedia)
    url: https://en.wikipedia.org/wiki/Laguerre_polynomials
  - title: Gaussian beam (Wikipedia)
    url: https://en.wikipedia.org/wiki/Gaussian_beam
  - title: Optical vortex (Wikipedia)
    url: https://en.wikipedia.org/wiki/Optical_vortex
---

## 原理

本机 PDF《拉盖尔高斯涡旋光束的传输》（丁攀峰、蒲继雄，物理学报 2011, 60(9): 094204）
给出两个直接可用的工程结论：

1. **光斑尺寸**：LG 涡旋传输一段距离后，**高斯光斑尺寸公式不再适用**；用"光强最亮处
   的半径"（环半径）来描述光斑大小更合适。
2. **相位分布**：除衍射展宽外，横截面相位分布发生独特变化 —— **等相位线由原来的射线
   转化为弧线**；拓扑荷为正时弧线顺时针弯曲，为负时逆时针弯曲。

LG 模的标准表达式（柱坐标，传播 $z$）：

$$
\begin{aligned}
u_p^l(r,\phi,z)={}&\frac{C_{pl}}{w(z)}\left(\frac{\sqrt2 r}{w(z)}\right)^{|l|}
L_p^{|l|}\!\left(\frac{2r^2}{w^2}\right)e^{-\frac{r^2}{w^2}}\\
&\times e^{-i|l|\zeta(z)}\,e^{il\phi}\,e^{i\frac{kr^2}{2R(z)}}\,e^{i(2p+|l|+1)\zeta(z)}
\end{aligned}
$$

其中 $w(z)=w_0\sqrt{1+(z/z_R)^2}$，$z_R=\pi w_0^2/\lambda$，$R(z)=z(1+(z_R/z)^2)$，
$\zeta(z)=\arctan(z/z_R)$（Gouy 相位）。

**为什么高斯尺寸失效**：LG 模的径向分布是 $r^{|l|}e^{-r^2/w^2}L_p^{|l|}$，峰值半径

$$
r_{max}(z)\approx w(z)\sqrt{\frac{|l|}{2}}\quad(p=0)
$$

即环半径随 $w(z)$ 一起展宽，但"光斑尺寸"（环的宽度）与环半径是两个量；用二阶矩定义
的 $w$ 与用峰值半径定义会得到不同的传播规律。

**等相位线弯曲**：传播后相位为

$$
\Phi=kz-\omega t+\frac{kr^2}{2R(z)}+l\phi-(2p+|l|+1)\zeta(z)
$$

等相位线满足 $kr^2/(2R)+l\phi=\text{const}$，即 $\phi\propto -r^2$ 的**抛物线/弧线**，
其弯曲方向由 $l$ 的符号决定 —— 这就是 PDF 中"射线变弧线"的解析来源。

## 设计方法/流程

1. **明确用哪个"光斑尺寸"**：做光纤耦合用模式重叠积分；做光镊/加工用**峰值环半径**；
   做光束质量 $M^2$ 用二阶矩。
2. **传播计算**：角谱法（`code/angular_spectrum.py`）或 LG 解析式（`code/vortex_beam.py`）；
   $z_R$ 决定多远开始明显展宽。
3. **相位演化检查**：在几个 $z$ 位置画相位图，观察等相位线由射线变弧线；拓扑荷符号
   可用相位旋转方向验证。
4. **模式保持评估**：传播后用 OAM 谱（`code/vortex_beam.py` 的 `oam_spectrum`）检查
   纯度下降，判断是否需要成像系统补偿。
5. **系统设计**：若要在靶面保持涡旋，用 4f 成像（而非自由传播）把 SLM 面成像到靶面。

## 关键参数与量级

| 量 | 表达式/典型值 | 说明 |
|---|---|---|
| 瑞利距离 | $z_R=\pi w_0^2/\lambda$ | $w_0$=1 mm、532 nm → 5.9 m |
| 环半径 | $w(z)\sqrt{|l|/2}$ | $l$=3、$w$=1 mm → 1.22 mm |
| Gouy 相位 | $\zeta=\arctan(z/z_R)$ | 每过 $z_R$ 转 45° |
| 相位弯曲 | 等相位线 $\phi\propto-r^2$ | 拓扑荷符号决定弯曲方向 |
| 模式纯度（传播 1 $z_R$） | 通常 >95% | 高 $l$ 与近场更易退化 |

**工程算例**：$w_0$=1 mm、λ=532 nm、$l$=3 的 LG 光束，$z_R=\pi w_0^2/\lambda=5.9$ m。
传播 20 m（约 3.4 $z_R$）后 $w=w_0\sqrt{1+(3.4)^2}=3.6$ mm，环半径从
$w_0\sqrt{3/2}=1.22$ mm 涨到 4.4 mm；Gouy 相位 $\zeta=\arctan(3.4)=1.28$ rad，
相当于模式"转"了 73°。若靶面在 20 m 处而系统按 $l$=3 设计空间滤波器，孔径必须
≥10 mm 才能不截断外环 —— 这就是自由空间 OAM 链路要算的第一件事。

## 常见问题

* **按高斯公式算靶面光斑，结果偏小**：LG 环形光强的峰值半径比同 $w$ 的高斯光束大
  $\sqrt{|l|/2}$ 倍。
* **拓扑荷符号判反**：以等相位线弯曲方向或干涉条纹旋转方向为准。
* **传播后环变模糊**：高阶 $l$ 的外环靠近孔径边缘被截断，或 $z\gg z_R$ 后环展宽。
* **实验测得的"光斑"与理论不符**：相机动态范围/饱和导致环形中心被"填亮"。
* **相位图出现锯齿**：采样不足（奇点附近相位梯度大），需加密网格。

**适用边界**：LG 模是自由空间（或均匀介质）傍轴条件下的本征解，以下情形不再适用：
强聚焦（NA>0.5）需用非傍轴/矢量解，环结构会畸变；经过有限孔径时模式被截断，OAM 谱
展宽（可用模式重叠积分定量）；在湍流/多模光纤中传输时模式耦合严重，需用耦合矩阵
描述。设计 OAM 链路时，先用 LG 解析式估环半径与 $z_R$，再用角谱仿真验证孔径截断，
最后才谈探测与解调。

## 参考来源

1. 本机 PDF《拉盖尔高斯涡旋光束的传输》，丁攀峰、蒲继雄，物理学报 2011, 60(9): 094204 —
   `Ding_2011_LG_vortex_beam_propagation.pdf`
   （本条目据其摘要与引言整理，未复制原文段落）
2. Wikipedia, *Laguerre polynomials* — https://en.wikipedia.org/wiki/Laguerre_polynomials
3. Wikipedia, *Gaussian beam* — https://en.wikipedia.org/wiki/Gaussian_beam
4. Wikipedia, *Optical vortex* — https://en.wikipedia.org/wiki/Optical_vortex
