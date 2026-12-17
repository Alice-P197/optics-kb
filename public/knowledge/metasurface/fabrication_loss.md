---
title: 超表面加工与损耗：从工艺窗口到实测效率
category: metasurface
tags: [超表面加工, EBL, DUV, ALD, 纳米压印, 侧壁角, 损耗, 实测效率, 大面积]
summary: 梳理可见光超表面的主流加工路线、各自的工艺窗口与典型缺陷，并给出从加工误差到效率损失的定量估算方法。
credibility: high
sources:
  - title: Electromagnetic metasurface (Wikipedia)
    url: https://en.wikipedia.org/wiki/Electromagnetic_metasurface
  - title: Anti-reflective coating (Wikipedia)
    url: https://en.wikipedia.org/wiki/Anti-reflective_coating
  - title: Metamaterial (Wikipedia)
    url: https://en.wikipedia.org/wiki/Metamaterial
---

## 原理

超表面的实测效率可写成工艺因子的乘积：

$$
\eta_{meas}\approx\eta_{design}\cdot\eta_{material}\cdot\eta_{sidewall}\cdot\eta_{AR}\cdot\eta_{fill}
$$

* **材料吸收**：可见光常用 TiO₂（几乎无吸收）、Si₃N₄（低损耗）、a-Si（532 nm 处
  $k\approx0.05$，吸收明显）。材料复折射率的虚部直接给出吸收损耗：
  $\alpha=4\pi k/\lambda$，a-Si 在 532 nm 约 $1.2\times10^{4}\,\mathrm{cm^{-1}}$。
* **侧壁角**：理想垂直侧壁 90°，实际 80°–88°。侧壁倾斜使柱的有效高度与截面偏离设计，
  相位行程不足，效率按 $\cos^2(\delta\varphi/2)$ 型下降。
* **填充因子/圆角**：EBL 与刻蚀的横向偏差改变占空比，等效折射率偏离标定曲线。
* **抗反射**：高折射率柱阵列本身有强菲涅尔反射（TiO₂/空气界面约 17%/面），需
  AR 镀膜或多层设计，否则单面反射损失就 >10%。
* **大面积均匀性**：DUV/纳米压印可做 cm 级，但厚度与线宽均匀性（±5%）会导致相位
  误差累积。

**加工路线对比**：

| 路线 | 最小特征 | 面积 | 成本 | 适用 |
|---|---|---|---|---|
| EBL | <20 nm | mm 级 | 高、慢 | 科研原型 |
| DUV 步进 | ~100 nm | cm 级 | 高（掩模） | 量产 |
| 纳米压印（NIL） | ~50 nm | 4–8 英寸 | 中 | 大面积、低成本 |
| 灰度光刻 | ~1 µm | cm 级 | 中 | DOE/微透镜 |
| 双光子/激光直写 | ~200 nm | cm 级 | 中 | 快速原型 |

## 设计方法/流程

1. **确定工艺**：原型用 EBL，量产用 DUV/NIL。
2. **工艺偏差建模**：把侧壁角、圆角、线宽偏差作为参数输入 RCWA，得到"工艺-相位"关系，
   再反推设计容差。
3. **可制造性设计（DFM）**：限制最小线宽/间距、避免孤立柱（刻蚀负载效应）、
   给关键尺寸留 bias。
4. **镀膜**：AR 镀膜（MgF₂/SiO₂ 多层）或用低折射率顶层（"嵌入式"树脂方案）。
5. **量测**：SEM 看形貌、椭偏测薄膜折射率、白光干涉测高度、积分球测效率。
6. **闭环**：把实测效率与仿真对比，反推工艺损失来源。

## 关键参数与量级

| 参数 | 典型值 | 对效率的影响 |
|---|---|---|
| 侧壁角 | 80°–88° | 每偏 5° 效率降 2%–8% |
| 线宽偏差 | ±10 nm | 相位误差 ~5°–10° |
| 高度误差 | ±5% | 相位误差 ~18°（$2\pi$ 行程） |
| 材料吸收（a-Si@532） | $k\approx0.05$ | 数百 nm 厚即显著损耗 |
| AR 镀膜反射 | <1%/面 | 未镀膜单面 10%–17% |
| 大面积均匀性 | ±5% | 阵列边缘离焦/效率下降 |
| 典型实测效率 | 60%–85%（可见） | 相对仿真低 10–30 个百分点 |

**工程算例**：可见光 TiO$_2$ 超透镜，设计效率 88%。实测 63%，按因子拆解：
材料吸收（ALD 膜 $k<10^{-3}$）损失 ≈2%；侧壁 85°（相位行程从 $2\pi$ 掉到
$1.87\pi$）损失 ≈6%；未镀 AR（单面反射 17%）损失 ≈14%；量测口径只收 90% 能量
再损失 ≈10%。2%×6%×14%×10% 的乘积正好对上 25 个百分点的差距 —— **先查 AR 与量测口径**
往往最快找到原因。

## 常见问题

* **仿真 90% 实测 60%**：按"材料吸收 → 侧壁 → AR → 量测口径"顺序排查。
* **刻蚀负载效应**：孤立柱比密集区刻蚀更深/更浅，导致同一阵列内相位不一致；
  加 dummy 结构均衡负载。
* **柱倾斜/倒伏**：高深宽比（>10:1）结构在干燥时倒伏，用超临界干燥或低表面能处理。
* **镀膜改变相位**：AR 膜自身相位也会计入传播相位，需重标定。
* **大面积颜色不均**：厚度不均导致谐振波长漂移（人眼对 5 nm 级漂移已敏感）。

**适用边界**：本节效率拆解适用于"单层、可见光、介质柱"的超表面。换成金属等离激元
结构时，欧姆损耗成为主项（可见光下金/银的 $k$ 不小，效率常低于 50%）；换成多层/
级联结构时，层间对准误差成为新的主项（每层 ±20 nm 对准误差就足以让效率掉 10%）；
大面积（>cm）时还要叠加厚度与线宽的**空间不均匀性**，此时用"平均值"估算会高估良率，
应按 3σ 分布做良率分析。

## 参考来源

1. Wikipedia, *Electromagnetic metasurface* — https://en.wikipedia.org/wiki/Electromagnetic_metasurface
2. Wikipedia, *Anti-reflective coating* — https://en.wikipedia.org/wiki/Anti-reflective_coating
3. Wikipedia, *Metamaterial* — https://en.wikipedia.org/wiki/Metamaterial
4. *Metasurface Holography over 90% Efficiency in the Visible via Nanoparticle-Embedded-Resin Printing*, arXiv:2109.01141 — https://arxiv.org/abs/2109.01141
