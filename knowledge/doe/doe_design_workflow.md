---
title: DOE 设计全流程：从指标到可加工面形（含约束与误差预算）
category: doe
tags: [DOE设计流程, 面形, 加工约束, 误差预算, 衍射效率, 相位量化, 工程实践]
summary: 把"需求→相位设计→量化→面形→加工→测试"的 DOE 工程链路拆成可执行步骤，给出各环节的量化约束与误差预算分配方法。
credibility: high
source_type: local

sources:
  - title: Diffraction (Wikipedia)
    url: https://en.wikipedia.org/wiki/Diffraction
  - title: Computer-generated holography (Wikipedia)
    url: https://en.wikipedia.org/wiki/Computer-generated_holography
  - title: Spatial light modulator (Wikipedia)
    url: https://en.wikipedia.org/wiki/Spatial_light_modulator
---

## 原理

DOE 的本质是"用一段相位分布 $\varphi(x,y)$ 把入射光重排成目标光场"。设计自由度只有相位，
因此必须把**光学指标**翻译成**可制造的面形**：

$$
h(x,y)=\frac{\lambda}{2\pi\,(n(\lambda)-1)}\,\varphi(x,y)\quad\text{（透射式浮雕）}
$$

设计链条上的每一步都会引入误差，最终效率 $\eta_{total}$ 近似为各因子乘积：

$$
\eta_{total}\approx\eta_{design}\cdot\eta_{quant}\cdot\eta_{depth}\cdot\eta_{sidewall}\cdot\eta_{AR}
$$

其中设计效率由算法（GS/优化）决定，量化效率 $\mathrm{sinc}^2(1/N)$，深度/侧壁/镀膜效率
由加工与工艺决定。**误差预算的意义**：若目标是总效率 80%，而量化（8 台阶）已占 95%、
镀膜 98%，则设计+加工必须做到 $0.80/(0.95\times0.98)\approx86\%$。

参考本机学习清单的算法清单，DOE/SLM 方向的算法能力可分为五层：迭代相位恢复（GS 及其
加权/双振幅/带宽约束变体）、深度学习调控、波前传感、衍射计算与编码复用。工程上最容易被
低估的是"编码"环节：把连续相位编码到器件（SLM 的 8 bit 相位、DMD 的二值/脉冲宽度调制）
往往比设计本身更影响最终效果。

## 设计方法/流程

1. **指标定义**：波长与带宽、输入光斑（高斯/平顶，$1/e^2$ 直径）、靶面尺寸与像素数、
   目标图样（均匀性/边缘锐度）、总效率目标、零级抑制要求、偏振要求。
2. **拓扑与材料**：熔石英（532 nm、宽谱）、ZnSe（CO₂ 激光）、硅（红外）；决定
   $n(\lambda)$ 与深度。
3. **算法选型**：简单图样用 GS（20–60 轮）；高均匀性用加权 GS；复杂图样用
   irls/模拟退火/深度学习；需要同时抑制零级时用载频或双相位编码。
4. **量化与面形**：台阶数 $N=2^q$（8 或 16 常用）；输出 GDS/DXF 面形；最小特征尺寸需
   $\ge 2\lambda$（否则严格效应显著）。
5. **误差预算**：给量化、刻蚀深度、侧壁角、套刻、镀膜各分配效率损失（常见：量化 5%、
   深度 2%、侧壁 3%、镀膜 2%）。
6. **仿真复核**：标量算完后，对最小特征尺寸处跑 RCWA；对整片用严格方法抽样验证。
7. **测试**：测零级/一级能量、靶面均匀性、效率、偏振依赖；与设计对比定位误差来源。

## 关键参数与量级

| 环节 | 典型指标 | 说明 |
|---|---|---|
| 设计效率 | 70%–92% | 取决于靶面复杂度 |
| 相位台阶 | 8 / 16 | 95% / 98.7% 量化效率 |
| 刻蚀深度误差 | ±3%–5% | 熔石英 1.16 µm 全程 → ±35–60 nm |
| 侧壁角 | 85°–90° | 每偏 5° 效率下降约 2%–4% |
| 最小特征 | ≥2λ | 532 nm → ≥1 µm |
| 镀膜反射 | <0.5%/面 | 否则形成寄生干涉条纹 |
| 靶面均匀性 $U$ | 0.05–0.15 | 多模整形要求 |

代码参考：`code/doe_grating.py`（量化效率与深度）、`code/gs_phase_retrieval.py`
（相位设计与量化）。

## 常见问题

* **靶面出现周期条纹**：设计时未加随机化/超像素扩散，导致周期性相位结构自成像。
* **零级太亮**：相位分布没有破坏 $c_0$，需加载频把能量搬到一级，或做零级抑制编码。
* **效率与仿真差 20% 以上**：先查深度与侧壁（用白光干涉/台阶仪测），再查镀膜。
* **均匀性不达标**：GS 收敛到局部极小，换加权 GS 或增加靶面自由度（尺寸/位置微调）。
* **宽谱使用时边缘发虚**：DOE 强色散，带宽 >5% 时需要在设计阶段做多波长优化。
* **偏振相关**：高深宽比结构对 TE/TM 相位不同，需在设计时固定偏振或做偏振无关结构。

## 参考来源

1. 本机 PDF《光学算法工程师SLM-DMD学习清单》— `光学算法工程师SLM-DMD学习清单.pdf`
   （"迭代相位恢复与全息图计算算法"章节，本条目据其算法分类与工程要点整理，未整段引用）
2. Wikipedia, *Diffraction*（含 DOE 条目跳转）— https://en.wikipedia.org/wiki/Diffraction
3. Wikipedia, *Computer-generated holography* — https://en.wikipedia.org/wiki/Computer-generated_holography
4. Wikipedia, *Spatial light modulator* — https://en.wikipedia.org/wiki/Spatial_light_modulator
