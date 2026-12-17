---
title: 镜头规格书与 MTF 判据：如何给一支镜头写验收标准
category: lens_design
tags: [镜头规格, MTF判据, 验收标准, 畸变, 相对照度, 色差, 公差, 检测]
summary: 把镜头需求写成可验收的规格表：一阶量、MTF（多视场/多频率）、畸变、相对照度、色差、环境与公差，并给出各项的典型阈值与检测方法。
credibility: high
sources:
  - title: Optical transfer function (Wikipedia)
    url: https://en.wikipedia.org/wiki/Optical_transfer_function
  - title: Distortion (optics) (Wikipedia)
    url: https://en.wikipedia.org/wiki/Distortion_%28optics%29
  - title: Vignetting (Wikipedia)
    url: https://en.wikipedia.org/wiki/Vignetting
  - title: Chromatic aberration (Wikipedia)
    url: https://en.wikipedia.org/wiki/Chromatic_aberration
---

## 原理

镜头规格书必须把"成像好不好"翻译成**可测量**的量。核心指标分四层：

**(1) 一阶量**：焦距（±1%）、F/#（±3%）、视场/像高、后焦距、总长、法兰距、主光线角
（CRA）、入瞳位置。

**(2) 像质（频域）**：MTF 是最通用的判据，规格写成"在频率 $f$、视场 $H$、子午/弧矢
方向的 MTF ≥ 阈值"：

$$
\mathrm{MTF}(f;H,\text{mer/sag})\ge \text{threshold}
$$

常用组合：轴上 0.7 视场/边缘视场 × 低频（1/4 Nyquist）/中频（1/2）/高频（Nyquist）。

**(3) 几何像差**：畸变 $\mathrm{Dist}=\dfrac{y'_{real}-y'_{ideal}}{y'_{ideal}}$（%）、
倍率色差（µm）、场曲（µm）、相对照度（%）。

**(4) 环境与可靠性**：工作温度范围（−40~+85 °C）、无热化（MTF 漂移 <10%）、
抗震/抗湿、镀膜耐久。

**为什么用 MTF 而不用"像差 RMS"**：MTF 直接对应图像对比度，且能同时反映衍射、像差、
公差的影响；而 RMS 波前只在近衍射极限时有明确含义。

## 设计方法/流程

1. **从应用反推**：传感器像素 $p$ → Nyquist $f_N=1/(2p)$；镜头截止频率 $f_c=1/(\lambda F_\#)$
   应大于 $f_N$（否则像素浪费）。
2. **定 MTF 阈值**：按"在人眼/算法可分辨"的经验（如中频 MTF>0.3，边缘>0.15）。
3. **定畸变/照度**：消费级畸变 <2%（可数字校正），相对照度边缘 >40%。
4. **定色差**：倍率色差 <1–2 µm（≈1 pixel）。
5. **定公差与良率**：与公差分析联动（90% 良率）。
6. **定检测方法**：MTF 测试仪（逆投影/倾斜边缘）、畸变靶标、积分球测相对照度。
7. **写验收表**：每条给"标称值 + 公差 + 测量条件"。

## 关键参数与量级

| 指标 | 消费级 | 工业/机器视觉 | 说明 |
|---|---|---|---|
| MTF@1/2 Nyquist（轴上） | >0.4 | >0.5 | 对比度 |
| MTF@Nyquist（轴上） | >0.15 | >0.25 | 高频细节 |
| MTF（0.7 视场） | >0.3 | >0.4 | 边缘稍差 |
| 畸变 | <2%（可校正） | <0.5%（测量用） | 桶形/枕形 |
| 相对照度（边缘） | >40% | >60% | $\cos^4$+渐晕 |
| 倍率色差 | <2 µm | <1 µm | 边缘彩色边 |
| 焦距公差 | ±1% | ±0.5% | 装配敏感 |
| 工作温度 | −20~+60 °C | −40~+85 °C | 无热化 |

**工程算例**：1/1.8" 传感器、像元 2.4 µm，Nyquist 频率 $1/(2\times2.4\ \mu m)=208$
lp/mm；$F$/2.0 的镜头截止频率 909 lp/mm，远高于 Nyquist，说明镜头不是瓶颈（这也是
"手机镜头 F/1.8 够用"的原因）。若把规格写成"100 lp/mm 处轴上 MTF≥0.5、0.7 视场
≥0.35"，验收就有明确可测的判据。

## 常见问题

* **只写"高分辨率"**：无法验收；必须写频率 + 视场 + 阈值。
* **MTF 测试条件不明确**：不同测试仪（逆投影 vs 边缘法）结果差 10%–20%。
* **忽略 CRA**：与传感器微透镜不匹配导致边缘暗/串色。
* **畸变用"看起来直"判断**：需按像高定量测。
* **规格与公差脱节**：规格达标但良率 50%，成本失控。
* **忽略杂光/鬼像**：强光下对比度崩塌，规格里应加"杂光系数"。

还有一个容易被忽略的规格项：**光谱与镀膜要求**。同一支镜头在可见光下传递函数很好，
换到近红外可能因镀膜与玻璃吸收而明显下降。规格书应写明工作波段与镀膜反射率上限，
否则验收时双方对"合格"的理解会不一致。同理，工作温度与湿度也应写入规格，因为它们
会通过镜筒材料与胶层影响最终性能。

还有一点关于规格写法：指标应当写成"条件加阈值"，而不是单一数字。例如"轴上、波长
五百五十纳米、空间频率一百线对每毫米、传递函数不低于零点五"才是可验收的表述；
只写"高分辨率"或"传递函数良好"在验收时必然产生分歧。把条件写清楚，也方便后续做
公差分析时直接把指标当作评价目标。

## 参考来源

1. Wikipedia, *Optical transfer function* — https://en.wikipedia.org/wiki/Optical_transfer_function
2. Wikipedia, *Distortion (optics)* — https://en.wikipedia.org/wiki/Distortion_%28optics%29
3. Wikipedia, *Vignetting* — https://en.wikipedia.org/wiki/Vignetting
4. Wikipedia, *Chromatic aberration* — https://en.wikipedia.org/wiki/Chromatic_aberration
5. Wikipedia, *Circle of confusion*（景深/弥散圆判据） — https://en.wikipedia.org/wiki/Circle_of_confusion
