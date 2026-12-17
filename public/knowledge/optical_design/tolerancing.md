---
title: 光学公差分析：灵敏度、蒙特卡洛与补偿器
category: optical_design
tags: [公差分析, 灵敏度, 蒙特卡洛, 补偿器, 装配误差, 良率, 可制造性]
summary: 给出公差分析的完整流程（灵敏度→预算分配→蒙特卡洛→良率），说明补偿器选择、公差项分类与常见良率提升手段。
credibility: high
sources:
  - title: Optical lens design (Wikipedia)
    url: https://en.wikipedia.org/wiki/Optical_lens_design
  - title: Optical aberration (Wikipedia)
    url: https://en.wikipedia.org/wiki/Optical_aberration
  - title: Ray transfer matrix analysis (Wikipedia)
    url: https://en.wikipedia.org/wiki/Ray_transfer_matrix_analysis
---

## 原理

设计完成后的系统必须能在**制造与装配误差**下仍满足性能。公差分析回答两个问题：
(1) 每个误差项对性能（MTF/波前/畸变）的**灵敏度**；(2) 全部误差叠加后的**良率**。

**灵敏度**：对每个公差项 $\delta_i$（如曲率半径、厚度、偏心、倾斜、折射率），计算

$$
S_i=\frac{\partial\,\text{Merit}}{\partial\delta_i}\approx
\frac{\text{Merit}(\delta_i)-\text{Merit}(0)}{\delta_i}
$$

**误差合成**（线性近似，独立随机误差）：

$$
\sigma_{total}=\sqrt{\sum_i S_i^2\sigma_i^2}
$$

**蒙特卡洛**：按公差分布（通常正态，截断 ±3σ）随机抽样 N 次，统计性能分布，
得到良率（如"90% 样本 MTF@50 lp/mm > 0.3"）。

**补偿器（compensator）**：装配时可调的参数（如最后一片的轴向位置、焦面位置），
用来吸收累积误差。补偿器能显著提升良率，但增加装配工序。

**公差项分类**：
* 元件级：曲率半径、中心厚度、面形（不规则度）、材料折射率/阿贝数、镀膜；
* 装配级：元件偏心（decenter）、倾斜（tilt）、气隙（air gap）、组间对准；
* 环境级：温度（$dn/dT$、热膨胀）、湿度、压力。

## 设计方法/流程

1. **设定性能指标**：以 MTF（多视场/多频率）或 RMS 波前为评价函数，明确合格阈值。
2. **灵敏度分析**：逐项扰动，得到 $S_i$；识别"敏感项"（通常是非球面/大曲率/薄透镜）。
3. **分配公差**：按加工能力（曲率半径 ±0.1%、厚度 ±0.05 mm、偏心 ±0.02 mm 等）
   设定初始公差，反推预算。
4. **蒙特卡洛**：N=200–1000 次，统计良率；不够则收紧敏感项或增加补偿器。
5. **补偿器优化**：选 1–2 个补偿器（焦面 + 一片轴向），重跑蒙特卡洛。
6. **可制造性复核**：与加工方确认公差可实现（尤其面形与偏心）。
7. **输出公差表**：给装配与检测的验收标准。

## 关键参数与量级

| 公差项 | 典型能力 | 说明 |
|---|---|---|
| 曲率半径 | ±0.1%–0.5% | 研磨/抛光 |
| 中心厚度 | ±0.02–0.05 mm | 影响焦距 |
| 面形不规则度 | λ/4–λ/10（@633 nm） | 影响波前 |
| 元件偏心 | ±0.01–0.05 mm | 彗差/像散 |
| 元件倾斜 | ±1–5 arcmin | 像散/彗差 |
| 折射率 | ±0.0005 | 材料批次 |
| 阿贝数 | ±0.5% | 色差 |
| 温度范围 | −20~+60 °C | 无热化设计 |
| 良率目标 | 90%–99% | 与成本相关 |

**工程算例**：某 4 片镜头，灵敏度分析显示最敏感的是第 2 片偏心（$0.01$ mm 偏心使
MTF@50 lp/mm 降 8%）与第 3 片倾斜（2 arcmin 降 7%）。蒙特卡洛 500 次，初始良率 62%；
加入"焦面轴向补偿"后升到 78%；再把第 2 片的偏心公差收紧到 0.005 mm（成本 +30%），
良率升到 94% —— 这就是"用最少成本换良率"的典型迭代。

## 常见问题

* **只做灵敏度不做蒙特卡洛**：误差叠加后良率可能远低于预期。
* **忽略装配倾斜**：倾斜常比偏心更致命（引入像散）。
* **补偿器选错**：焦面补偿只能吸收离焦类误差，不能补偿像散。
* **公差分布假设错误**：加工误差常不是正态（有偏），需按实际分布抽样。
* **忽略温度**：无热化（athermalization）是车载/航天系统的必做项。
* **良率达标但成本爆炸**：敏感项公差过紧，需回到设计阶段"降灵敏度"（改结构）。

补充一个成本视角：公差收紧的代价通常不是线性的。以曲率半径为例，从正负千分之二
收紧到正负千分之一，检测时间与废品率都会明显上升，单价可能翻倍。因此更聪明的做法
是先在设计上降低灵敏度，例如把敏感的非球面改成两个球面、把薄透镜加厚、把大空气
间隔改小，然后再放宽公差。设计端的努力往往比制造端便宜一个数量级。

## 参考来源

1. Wikipedia, *Optical lens design* — https://en.wikipedia.org/wiki/Optical_lens_design
2. Wikipedia, *Optical aberration* — https://en.wikipedia.org/wiki/Optical_aberration
3. Wikipedia, *Ray transfer matrix analysis* — https://en.wikipedia.org/wiki/Ray_transfer_matrix_analysis
4. Wikipedia, *Aspheric lens*（非球面公差敏感性的来源） — https://en.wikipedia.org/wiki/Aspheric_lens
