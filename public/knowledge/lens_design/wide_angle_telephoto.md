---
title: 广角、远摄与非球面：大视场/长焦的工程折衷
category: lens_design
tags: [广角镜头, 远摄, 反远距, 非球面, 畸变, 场曲, 后焦距, 手机镜头]
summary: 说明反远距（广角）、远摄与折反结构的成像逻辑，非球面如何压缩片数与体积，以及各类结构的主要像差与折衷。
credibility: high
sources:
  - title: Telephoto lens (Wikipedia)
    url: https://en.wikipedia.org/wiki/Telephoto_lens
  - title: Aspheric lens (Wikipedia)
    url: https://en.wikipedia.org/wiki/Aspheric_lens
  - title: Distortion (optics) (Wikipedia)
    url: https://en.wikipedia.org/wiki/Distortion_%28optics%29
  - title: Angle of view (photography) (Wikipedia)
    url: https://en.wikipedia.org/wiki/Angle_of_view_%28photography%29
---

## 原理

**广角 = 反远距（retrofocus）**：为了让后焦距（BFL）大于焦距（单反需要让出反光镜空间），
采用"负-正"结构：前组负透镜发散、后组正透镜会聚。等效焦距短于机械总长。

* 像高 $y'=f\tan\theta$；广角需要大 $\theta$，因此 $f$ 短而 BFL 要求长 → 强反远距。
* 主要像差：**畸变（桶形）**、场曲、倍率色差、相对照度下降（$\cos^4$）。

**远摄（telephoto）**：前组正、后组负，使**总长 < 焦距**（长焦镜头缩短镜筒）。

* 结构：正-负（Telephoto）或正-负-正（反远距式远摄）。
* 主要像差：轴上球差/色差（大孔径长焦更难）、二级光谱。

**折反（catadioptric）**：反射+折射混合，用于超长焦（天文/望远镜），无色差但中心遮挡。

**非球面**：面形

$$
z(r)=\frac{r^2/R}{1+\sqrt{1-(1+\kappa)r^2/R^2}}+\sum_{i=2}^{N}A_{2i}r^{2i}
$$

偶次非球面项 $A_4r^4$ 可直接抵消球差（球差的波前正是 $\propto r^4$），$A_6$ 校正高级球差。
一个非球面常可替代 1–2 片球面透镜，是手机镜头（5P/6P/7P → 加非球面）小型化的关键。

**非球面的代价**：加工/检测难（尤其大口径）、公差敏感（面形误差直接进波前）、成本高。

## 设计方法/流程

1. **先定结构类型**：BFL 要求 → 反远距；总长限制 → 远摄。
2. **分配光焦度**：反远距的负前组承担大角度入射，正后组负责会聚；用近轴矩阵分配。
3. **压畸变**：光阑位置 + 对称性；广角桶形畸变可用"畸变校正组"或后期数字校正。
4. **加非球面**：优先放在大口径/强折射面（对球差贡献最大的面）。
5. **优化约束**：总长、BFL、边缘照度、畸变、CRA（主光线角，与传感器匹配）。
6. **公差**：非球面面形与偏心是主要敏感项。

## 关键参数与量级

| 类型 | 视场 | F/# | 总长/焦距 | 主要像差 |
|---|---|---|---|---|
| 广角（反远距） | ±40°–60° | F/2.8–4 | 1.5–2.5 | 畸变、场曲、倍率色差 |
| 标准 | ±25°–30° | F/1.4–2.8 | ~1 | 球差、彗差 |
| 远摄 | ±8°–15° | F/2.8–5.6 | 0.6–0.8 | 球差、二级光谱 |
| 手机主摄 | ±35° | F/1.6–2.2 | — | 畸变、CRA、杂光 |

| 非球面量 | 典型值 |
|---|---|
| 面形精度 | λ/4–λ/10（可见） |
| 项数 | 4–16（偶次） |
| 单片替代 | 1–2 片球面 |
| 成本 | 球面的 3–10 倍（小口径） |

**工程算例**：全画幅 14 mm 超广角，半视场角 57°；为容纳反光镜需 BFL≥38 mm，
即 BFL/$f$≈2.7，属强反远距。前组负透镜口径需约 $2f\tan57°+$余量，实际前口径常
>60 mm；桶形畸变若无特殊校正可达 −10% 以上，通常靠"数字畸变校正 + 预留像素"处理，
这也是现代广角镜头普遍依赖机内校正的原因。

## 常见问题

* **广角边缘严重变暗**：$\cos^4$ 律 + 渐晕，需增大前组口径或接受暗角。
* **非球面加工不出来**：面形斜率过大/中频误差；与加工方确认可制造性。
* **CRA 与传感器不匹配**：主光线角过大导致边缘像素暗/色彩串扰。
* **远摄镜头太长**：改用折反或衍射元件（但会有中心遮挡/色散）。
* **数字畸变校正后分辨率下降**：校正会重采样，需预留像素余量。

最后一个经验：广角系统的性能往往不是被设计限制，而是被**装配偏心**限制。前组大口径
负透镜对偏心极其敏感，几微米的偏心就会让边缘视场的像散明显恶化。因此广角镜头的
机械结构通常要做定心装配，并在设计阶段就把偏心灵敏度作为约束。远摄系统则相反，
敏感项往往是大口径正透镜的面形与材料的色散一致性。

## 参考来源

1. Wikipedia, *Telephoto lens* — https://en.wikipedia.org/wiki/Telephoto_lens
2. Wikipedia, *Aspheric lens* — https://en.wikipedia.org/wiki/Aspheric_lens
3. Wikipedia, *Distortion (optics)* — https://en.wikipedia.org/wiki/Distortion_%28optics%29
4. Wikipedia, *Angle of view (photography)* — https://en.wikipedia.org/wiki/Angle_of_view_%28photography%29
5. Wikipedia, *Vignetting* — https://en.wikipedia.org/wiki/Vignetting
