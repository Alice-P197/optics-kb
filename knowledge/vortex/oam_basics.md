---
title: 轨道角动量（OAM）与光学涡旋基础
category: vortex
tags: [轨道角动量, OAM, 光学涡旋, 相位奇点, 拓扑荷, 螺旋相位, 自旋角动量]
summary: 从螺旋相位与相位奇点出发建立 OAM 的物理图像，给出 lℏ 每光子的定量关系、拓扑荷的测量方式与 OAM 的量子化/正交性。
credibility: high
sources:
  - title: Orbital angular momentum of light (Wikipedia)
    url: https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
  - title: Optical vortex (Wikipedia)
    url: https://en.wikipedia.org/wiki/Optical_vortex
  - title: Spin angular momentum of light (Wikipedia)
    url: https://en.wikipedia.org/wiki/Spin_angular_momentum_of_light
---

## 原理

光学涡旋是带有螺旋相位波前的光场，其复振幅含因子

$$
U(r,\phi,z)\propto u(r,z)\,e^{il\phi}
$$

绕光轴一周相位变化 $2\pi l$，$l$ 为**拓扑荷**（整数）。在轴上 $r=0$ 处相位无定义，
必须为零点 —— 这形成**相位奇点**，因此涡旋光强分布是空心的（甜甜圈）。

角动量分解：光的总角动量由自旋（SAM，圆偏振，$\pm\hbar$ 每光子）与轨道（OAM）两部分组成。
对傍轴涡旋场，每光子携带

$$
\langle L_z\rangle = l\hbar
$$

的总角动量（Allen 等 1992 的经典结论）。严格表达式为

$$
J_z=\varepsilon_0\int \mathbf{r}\times(\mathbf{E}\times\mathbf{B})\,\mathrm{d}V
=\underbrace{\varepsilon_0\int \mathbf{E}\times\mathbf{A}\,\mathrm{d}V}_{\text{含自旋与轨道}}
$$

**拓扑保护**：$l$ 是整数，不能在连续变形下改变；只能通过相位奇点的产生/湮灭改变。
因此 OAM 态在扰动下（如大气湍流的部分扰动）仍部分保持可分辨性。

**正交性**是 OAM 复用的基础：

$$
\langle l| l'\rangle=\frac{1}{2\pi}\int_0^{2\pi}e^{i(l-l')\phi}\,\mathrm{d}\phi=\delta_{ll'}
$$

同一波长、同一偏振下，不同 $l$ 的模式是正交信道。

**拓扑荷测量**常用方法：
* 干涉：与平面波（或球面波）干涉，得到 $l$ 条叉形条纹；
* 衍射：经三角/六边形孔径衍射，条纹数目与 $l$ 相关；
* 模式变换：用另一 SLM 加载 $e^{-il\phi}$ 后单模光纤耦合，耦合效率给出模式权重。

![涡旋光强与相位：拓扑荷 1 与 3](../_assets/fig_vortex_intensity_phase.png)

![涡旋光传播动图（z 从 0 到 6λ，光强环形结构保持）](../_assets/gif_vortex_propagation.gif)

## 设计方法/流程

1. **确定 $l$ 与光束尺寸**：环半径近似 $r_{max}\approx w_0\sqrt{|l|/2}$，$w_0$ 为 LG 束腰。
2. **产生**：SLM/DOE 加载螺旋相位、Q-plate、螺旋相位板（SPP）、超表面或模式转换器。
3. **传播计算**：用角谱法（`code/angular_spectrum.py`）或 LG 解析式；注意奇点处相位
   不连续，数值上需要足够采样。
4. **测量**：叉形干涉或模式投影；注意 $l$ 与 $-l$ 的区分（相位旋转方向）。
5. **应用适配**：光镊（环形光强适合捕获低折射率粒子）、通信（正交信道）、量子（高维
   编码空间）。

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| 拓扑荷 $l$ | ±1 到 ±10（常用）；实验最高 >10000 | 受采样与器件分辨率限制 |
| 每光子 OAM | $l\hbar$ | $l$=100 时约 $1.05\times10^{-32}$ J·s |
| 环半径 | $w_0\sqrt{|l|/2}$ | $w_0$=1 mm、$l$=10 → 2.2 mm |
| 相位奇点尺寸 | $\sim\lambda$ | 光强零点直径约 $\lambda/2$ |
| OAM 模式数（同一孔径） | $\sim$ 数十到数百 | 与 NA、$l$ 相关 |
| 叉形条纹数 | $|l|$ 条 | 干涉测量 |

**工程算例**：$w_0$=1 mm、λ=532 nm，$l$=1 的 LG 模环半径约 0.71 mm，$l$=10 时约
2.24 mm，$l$=100 时 7.1 mm —— 高阶涡旋的"甜甜圈"会顶到孔径边缘，10 mm 孔径大概只能
支持 $l$ 到 100 量级。用 SLM 产生 $l$=20 时，像素 8 µm 的器件在相位 0→$2\pi$ 的一圈里
只有约 5 个相位台阶，量化误差开始明显；要产生高质量高阶涡旋，需更高分辨率器件或
几何相位超表面。

## 常见问题

* **中心零点不黑**：光源不纯（多模）、相位不连续处采样不足、或器件填充造成零级漏光。
* **$l$ 符号判断错误**：不同文献对 $e^{+il\phi}$ / $e^{-il\phi}$ 约定不同，务必以
  "绕轴旋转方向"统一。
* **传播后环形结构变差**：高阶 $l$ 的环更接近孔径边缘，衍射导致模式退化。
* **与 SAM 混淆**：圆偏振（SAM）与螺旋相位（OAM）是独立自由度，可组合成
  "矢量涡旋"（总角动量 $=\sigma+l$）。
* **测量条纹不清**：参考光与涡旋光强比不合适（建议 1:1）或未对准。

**适用边界**：$l\hbar$ 每光子的结论建立在傍轴近似与"光轴通过奇点"的前提上。强聚焦
时纵向分量不可忽略，OAM 与自旋混合，需用 $
\mathbf{J}=\mathbf{L}+\mathbf{S}$ 的总角动量
严格计算；离轴传播时 OAM 轴与光束轴分离，会出现"横向 OAM"（STOV 即此类）；在散射
介质中 OAM 模式迅速退相干，"正交信道"假设失效。因此 OAM 的实际容量取决于**介质**
而不只是器件。

## 参考来源

1. Wikipedia, *Orbital angular momentum of light* — https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
2. Wikipedia, *Optical vortex* — https://en.wikipedia.org/wiki/Optical_vortex
3. Wikipedia, *Spin angular momentum of light* — https://en.wikipedia.org/wiki/Spin_angular_momentum_of_light
4. Wikipedia, *Gaussian beam* — https://en.wikipedia.org/wiki/Gaussian_beam
