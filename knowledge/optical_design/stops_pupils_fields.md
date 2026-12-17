---
title: 光阑、光瞳与视场：相对照度与渐晕的定量分析
category: optical_design
tags: [光阑, 孔径光阑, 视场光阑, 入瞳, 出瞳, 渐晕, 相对照度, 数值孔径]
summary: 厘清孔径光阑/视场光阑/入瞳/出瞳的定义与相互关系，给出 F/#、NA、渐晕与相对照度（cos⁴ 律）的定量表达。
credibility: high
sources:
  - title: Aperture (Wikipedia)
    url: https://en.wikipedia.org/wiki/Aperture
  - title: Entrance pupil (Wikipedia)
    url: https://en.wikipedia.org/wiki/Entrance_pupil
  - title: Exit pupil (Wikipedia)
    url: https://en.wikipedia.org/wiki/Exit_pupil
  - title: Vignetting (Wikipedia)
    url: https://en.wikipedia.org/wiki/Vignetting
  - title: Numerical aperture (Wikipedia)
    url: https://en.wikipedia.org/wiki/Numerical_aperture
---

## 原理

**孔径光阑（aperture stop）**：限制轴上物点光束的元件（决定 F/# 与 NA）。
**入瞳**：孔径光阑经其前方系统所成的像（从物空间看的"窗口"）。
**出瞳**：孔径光阑经其后方系统所成的像（从像空间看），也是像方 F/# 的定义位置。
**视场光阑**：限制成像范围的元件（决定视场），其像为入窗/出窗。

**F/# 与 NA**：

$$
F_\#=\frac{f}{D_{EP}},\qquad \mathrm{NA}\approx\frac{1}{2F_\#}\ (\text{物在无穷远，空气})
$$

**渐晕（vignetting）**：轴外光束被孔径以外的元件（镜筒、透镜边缘）部分遮挡。设
轴外点看到的有效孔径面积为 $A(H)$，则相对照度

$$
\frac{E(H)}{E(0)}\approx\frac{A(H)}{A(0)}\cos^4\theta
$$

其中 $\cos^4\theta$ 来自**余弦四次方律**（投影面积、距离平方、入射角余弦各贡献）。

**视场定义**：半视场角 $\theta$，像高 $y'=f\tan\theta$（无穷远物）。

**冷光阑/光瞳匹配**：红外系统中出瞳必须与冷光阑匹配，否则背景辐射进入探测器。

## 设计方法/流程

1. **确定孔径光阑**：用近轴追迹找限制轴上光束的元件；必要时人为设置光阑。
2. **算入瞳/出瞳**：把光阑分别成像到物/像空间；入瞳位置决定 NA 与瞳距。
3. **定视场**：按探测器尺寸与焦距算半视场角 $\theta=\arctan(y'/f)$。
4. **算渐晕**：追迹轴外视场的上下边缘光线，得到有效孔径比；若渐晕 >30% 需增大镜片
   口径或移动光阑。
5. **相对照度预算**：$A(H)/A(0)\cdot\cos^4\theta$，与传感器/人眼要求对比（相机常要求
   边缘 >40%）。
6. **光瞳匹配**：目视系统（望远/显微）要求出瞳与眼瞳匹配；红外系统匹配冷光阑。

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| F/#（摄影） | 1.2–22 | 决定照度与景深 |
| NA（显微） | 0.1–1.4（油浸） | 决定分辨率 |
| 出瞳距离（目镜） | 15–20 mm | 与眼瞳舒适度相关 |
| 入瞳直径 | $f/F_\#$ | 例如 50 mm f/2 → 25 mm |
| 渐晕（边缘） | 10%–50% | 广角镜头更明显 |
| 相对照度（边缘） | 30%–70% | $\cos^4$ 律限制 |
| 冷光阑效率 | >90% | 红外系统 |

**工程算例**：$f$=35 mm、$F$/2.8 的镜头，入瞳直径 $D=12.5$ mm；传感器 36×24 mm，
半像高 21.6 mm 对应半视场角 $\arctan(21.6/35)=31.7°$。按 $\cos^4$ 律，边缘相对照度
只有 $\cos^4(31.7°)=0.52$；若加上 20% 渐晕，实际约 0.42 —— 这正是广角镜头边缘偏暗的
定量原因，也是"为什么广角要做反远距 + 大前组"的原因。

## 常见问题

* **把光阑当光瞳**：入瞳/出瞳是光阑的像，位置与大小都可能不同。
* **F/# 用错位置**：像方 F/# 应基于出瞳，物方基于入瞳；有限共轭时用工作 F/#。
* **忽略渐晕导致边缘变暗**：广角系统必须做相对照度预算。
* **光瞳像差**：光阑前的透镜像差会使"入瞳"不是理想平面。
* **热辐射串入**：红外系统未做冷光阑匹配，背景噪声大。

最后补充一个装调上的经验：入瞳位置决定了人眼或探测器应该放在哪里。目视系统里如果
出瞳距离太短，观测者睫毛会碰镜片，体验很差；如果出瞳位置与眼瞳不重合，视场边缘
会出现暗角甚至看不到。这些"非成像"因素在规格书里同样要写清楚，否则光学指标再好
也可能被判为不可用。

再补充一句关于光瞳像差的提醒：理想情况下入瞳是光阑的像，应当是平面且无像差的；但
当光阑前存在强光焦度透镜时，入瞳会带有像差，表现为不同视场的有效孔径形状与位置
不同。此时用近轴光瞳算出的数值孔径会有偏差，高精度系统需要用真实光线追迹重新求
有效孔径与光瞳位置。

## 参考来源

1. Wikipedia, *Aperture* — https://en.wikipedia.org/wiki/Aperture
2. Wikipedia, *Entrance pupil* — https://en.wikipedia.org/wiki/Entrance_pupil
3. Wikipedia, *Exit pupil* — https://en.wikipedia.org/wiki/Exit_pupil
4. Wikipedia, *Vignetting* — https://en.wikipedia.org/wiki/Vignetting
5. Wikipedia, *Numerical aperture* — https://en.wikipedia.org/wiki/Numerical_aperture
