---
title: 超透镜（metalens）设计：聚焦相位、NA 极限与色差校正
category: metasurface
tags: [超透镜, metalens, 聚焦相位, 数值孔径, 色差, 消色差, 宽带, 平面光学]
summary: 从聚焦相位分布出发推导超透镜的 NA、效率与色差关系，给出单波长、消色差与多波长设计的三种路线及各自的物理限制。
credibility: high
sources:
  - title: Electromagnetic metasurface (Wikipedia)
    url: https://en.wikipedia.org/wiki/Electromagnetic_metasurface
  - title: Numerical aperture (Wikipedia)
    url: https://en.wikipedia.org/wiki/Numerical_aperture
  - title: Achromatic lens (Wikipedia)
    url: https://en.wikipedia.org/wiki/Achromatic_lens
---

## 原理

超透镜的相位分布由"把平面波变成球面波"决定：

$$
\varphi(r)=-\frac{2\pi}{\lambda}\left(\sqrt{r^2+f^2}-f\right)
\approx-\frac{\pi r^2}{\lambda f}\quad(r\ll f)
$$

由相位梯度得偏折角 $\sin\theta=(1/k_0)\,\mathrm{d}\varphi/\mathrm{d}r$，在边缘处

$$
\mathrm{NA}=\sin\theta_{max}=\frac{D/2}{\sqrt{(D/2)^2+f^2}}
$$

即与传统透镜相同的几何 NA。**衍射极限焦斑**（Airy 半径）

$$
r_{Airy}=0.61\,\frac{\lambda}{\mathrm{NA}}
$$

**效率**受三方面限制：(1) 单元透射率 $T$；(2) 偏振转换（几何相位时）；
(3) 大偏折角下局部周期近似失效。经验上 NA<0.3 可达 85%+，NA>0.7 常降至 40%–60%。

**色差**：传播相位 $\varphi\propto1/\lambda$，焦距随波长漂移。由相位对 $\lambda$ 的导数
可估焦距色散：

$$
\frac{1}{f(\lambda)}=\frac{1}{f_0}\frac{\lambda_0}{\lambda}
\quad\Rightarrow\quad
f(\lambda)\approx f_0\frac{\lambda}{\lambda_0}
$$

（弱色散区近似）。因此单层传播相位超透镜在 400–700 nm 内焦距可漂移 50% 以上，必须
做色散工程：

* **多波长优化**：在多个波长上同时优化单元库，让相位剖面在带宽内近似"消色差"；
* **多层/级联**：用 2–3 层不同色散单元补偿；
* **计算成像**：接受色差，用 PSF 反卷积恢复（后处理）；
* **混合折射-衍射**：超表面 + 传统透镜组合校正。

## 设计方法/流程

1. **定指标**：$f$、$D$、NA、波长/带宽、效率、偏振。
2. **算相位剖面**：$\varphi(r)$，并注意 $r>D/2$ 截断；高 NA 时保留精确球面相位而非
   抛物近似。
3. **单元库**：需要覆盖 $2\pi$ 且相位-尺寸单调；几何相位方案要检查偏振转换效率的
   波长依赖。
4. **评估效率与焦斑**：用 LPA+RCWA 算效率，用矢量衍射（Richards–Wolf）算焦斑，
   高 NA 时特别注意矢量效应导致焦斑展宽与偏振依赖。
5. **色差处理**：按带宽选择路线；记录焦距-波长曲线作为验收指标。
6. **加工与测试**：EBL/DUV + ALD；测焦斑（扫描狭缝/相机）、效率（积分球）、焦距色散。

## 关键参数与量级

| 参数 | 典型值 | 说明 |
|---|---|---|
| 直径 | 50 µm–5 mm（科研） | 大孔径受加工与像差限制 |
| NA | 0.1–0.9 | 可见光高 NA 需 $\Lambda<350$ nm |
| 效率 | 40%–92% | NA 越大越低 |
| 厚度 | 0.5–2 µm | 远薄于物镜（mm 级） |
| 焦距色散 | 单层传播相位 $\Delta f/f\sim10\%$/100 nm | 未消色差时 |
| 焦斑 | $0.61\lambda/$NA | 例如 NA 0.5、550 nm → 0.67 µm |
| 消色差带宽 | 100–300 nm（优化后） | 效率与带宽需折衷 |

**工程算例**：$f$=1 mm、$D$=400 µm 的可见光超透镜，NA=0.196，焦斑 Airy 半径
$0.61\lambda/\mathrm{NA}=1.71$ µm（λ=550 nm）。相位剖面在边缘的斜率
$\mathrm{d}\varphi/\mathrm{d}r=2\pi r/(\lambda f)$ 在 $r$=200 µm 处为
2.28 rad/µm，即每个 400 nm 单元承担 0.91 rad 相位差 —— 局部周期近似仍勉强成立；
若 NA 提到 0.8（$f$=0.25 mm、$D$=400 µm），边缘每单元要承担 3.7 rad，
必须换更小周期并做严格优化，效率会从约 80% 掉到 50% 附近。

## 常见问题

* **实测焦距与设计不符**：相位剖面用了抛物近似但 NA 高，必须用精确球面相位。
* **高 NA 效率低**：大偏折角单元偏离 LPA，需要优化单元或加入拓扑优化。
* **彩色成像发紫/发绿**：色差未校正，焦距随波长漂移导致不同颜色离焦。
* **焦斑比衍射极限大**：加工侧壁、单元串扰、测量 NA 不足。
* **偏振敏感**：几何相位设计对圆偏振敏感，线偏振入射会出现双焦点。

**适用边界**：单层传播相位超透镜适合"窄带 + 中等 NA + 小口径"。三类超出边界的情形：
宽带成像（色差导致不同波长焦距漂移，需消色差设计或多层）；超大孔径（>5 mm 时加工
均匀性与像差累积成为瓶颈，且相位剖面边缘斜率过大）；高 NA（>0.7 时局部周期近似
失效、矢量效应显著，效率与焦斑都需严格方法评估）。工程上常把超透镜当作"轻量化/
集成化的补充"，而不是全盘替代传统物镜。

## 参考来源

1. Wikipedia, *Electromagnetic metasurface* — https://en.wikipedia.org/wiki/Electromagnetic_metasurface
2. Wikipedia, *Numerical aperture* — https://en.wikipedia.org/wiki/Numerical_aperture
3. Wikipedia, *Achromatic lens*（消色差原理对照） — https://en.wikipedia.org/wiki/Achromatic_lens
4. Wikipedia, *Diffraction-limited system* — https://en.wikipedia.org/wiki/Diffraction-limited_system
