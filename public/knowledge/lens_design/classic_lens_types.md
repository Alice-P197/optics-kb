---
title: 经典镜头结构谱系：Cooke 三片、Tessar 与 Petzval
category: lens_design
tags: [Cooke三片, Tessar, Petzval, 双高斯, 镜头结构, 历史, 初始结构, 像差平衡]
summary: 梳理四个里程碑式镜头结构的构成、像差特性与适用视场/F#，说明为什么它们至今仍是光学设计的"初始结构库"。
credibility: high
sources:
  - title: Cooke triplet (Wikipedia)
    url: https://en.wikipedia.org/wiki/Cooke_triplet
  - title: Tessar (Wikipedia)
    url: https://en.wikipedia.org/wiki/Tessar
  - title: Petzval lens (Wikipedia)
    url: https://en.wikipedia.org/wiki/Petzval_lens
  - title: History of photographic lens design (Wikipedia)
    url: https://en.wikipedia.org/wiki/History_of_photographic_lens_design
---

## 原理

**Cooke 三片（1893，Dennis Taylor）**：正-负-正三片分离薄透镜，光焦度约
$+,-,+$，光阑位于中间负片附近。

它是**最小可校正全部五类 Seidel 像差**的结构：三个曲率 + 两个空气间隔 + 光阑位置，
自由度刚好够。视场约 ±20°–25°，F/4–F/6。

像差平衡逻辑：
* 光阑在中间负片附近 → 彗差与畸变天然较小（对称性）；
* 前后正片的球差与负片反号 → 可互相抵消；
* 场曲靠"正负正"分离的 Petzval 和压制。

**Tessar（1902，Paul Rudolph）**：Cooke 的改进 —— 把中间负片换成"负胶合 + 正片"或
"正胶合"，常用 4 片 3 组。视场 ±25°–30°，F/2.8–F/4，是 20 世纪最普及的镜头结构
（"鹰眼"）。

**Petzval（1840，Joseph Petzval）**：正-正（或正胶合）-负 的四片结构，F/3.6 在当时
惊人地快，但视场小（±10° 级）、场曲大 —— 因为它只优化了轴上与大孔径，未做场平。
今天仍用于大孔径小视场场景（投影、夜视、天文）。

**双高斯（Double-Gauss）**：两组几乎对称的"正-负"（或胶合）结构围绕光阑，
视场可到 ±30°–40°，F/1.4–F/2，是现代大孔径标准镜头的基础。

## 设计方法/流程

1. **按指标选谱系**：视场小 + 大孔径 → Petzval/双高斯；中等视场 + 通用 → Tessar；
   极小体积/低成本 → Cooke 三片。
2. **缩放**：把经典结构的焦距缩放到目标值（保持 F/# 与视场角）。
3. **替换玻璃**：按色差与成本选（冕牌/火石对）。
4. **优化**：放开曲率与间隔，约束总长/后焦/边缘厚度。
5. **加面**：指标不够时加非球面或分裂透镜（Cooke → Tessar → 双高斯 的演化路径）。

## 关键参数与量级

| 结构 | 片数 | 视场 | F/# | 特点 |
|---|---|---|---|---|
| Petzval | 4 | ±10° | F/1.8–3.6 | 大孔径、场曲大 |
| Cooke 三片 | 3 | ±20°–25° | F/4–6 | 最小可校正五像差 |
| Tessar | 4 | ±25°–30° | F/2.8–4 | 高性价比、体积小 |
| 双高斯 | 6–7 | ±30°–40° | F/1.4–2 | 大孔径标准镜头 |
| 反远距（广角） | 6–12 | ±40°+ | F/2.8–4 | 后焦长、畸变大 |
| 远摄 | 4–8 | ±15° | F/2.8–4 | 总长 < 焦距 |

**工程算例**：把经典 Cooke 三片（$f$=100 mm、$F$/4.5、±20°）按 1/2 缩放到
$f$=50 mm，所有曲率半径与厚度同时乘 0.5，F/# 与视场角不变，像差按比例缩小 ——
这是"缩放"的标准操作。若只改焦距不改 F/#，实际是重新分配光焦度，必须重新优化。
实践中最常见的错误是"缩放后忘了同步改光阑位置"，导致彗差明显变差。

## 常见问题

* **直接拿经典结构不改就优化**：经典结构是为特定规格设计的，需先缩放并调整光阑位置。
* **Petzval 用于广角**：场曲无法校正，边缘会糊。
* **忽略后焦要求**：单反相机需要长后焦（反远距结构），否则反光镜会碰镜片。
* **玻璃不可得**：优化出的折射率对没有对应玻璃，需做玻璃替换。
* **片数越多越好**：每加一片引入两个面与装配误差，性价比需权衡。

使用经典结构时还要注意它们的"隐含前提"：Cooke 三片的优良像质建立在光阑位于中间负片
附近这个条件上，一旦为了机械结构把光阑移开，彗差与畸变会迅速恶化；Tessar 的高性价比
建立在胶合面数量上，胶合工艺出问题整批都会废；双高斯的对称性带来畸变与倍率色差的
天然抵消，破坏对称就要重新平衡。理解这些前提，比记住结构图更有用。

## 参考来源

1. Wikipedia, *Cooke triplet* — https://en.wikipedia.org/wiki/Cooke_triplet
2. Wikipedia, *Tessar* — https://en.wikipedia.org/wiki/Tessar
3. Wikipedia, *Petzval lens* — https://en.wikipedia.org/wiki/Petzval_lens
4. Wikipedia, *History of photographic lens design* — https://en.wikipedia.org/wiki/History_of_photographic_lens_design
