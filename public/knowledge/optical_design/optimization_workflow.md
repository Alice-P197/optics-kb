---
title: 镜头优化流程：从初始结构到可制造设计
category: optical_design
tags: [优化, 评价函数, 阻尼最小二乘, 全局优化, 初始结构, 像差平衡, 可制造性]
summary: 把镜头优化拆成"初始结构→评价函数→局部/全局优化→可制造性收敛"四段，给出优化变量选择、常用评价函数与跳出局部极小的工程手段。
credibility: high
sources:
  - title: Optical lens design (Wikipedia)
    url: https://en.wikipedia.org/wiki/Optical_lens_design
  - title: History of photographic lens design (Wikipedia)
    url: https://en.wikipedia.org/wiki/History_of_photographic_lens_design
  - title: Aspheric lens (Wikipedia)
    url: https://en.wikipedia.org/wiki/Aspheric_lens
  - title: Zernike polynomials (Wikipedia)
    url: https://en.wikipedia.org/wiki/Zernike_polynomials
---

## 原理

光学设计软件（Zemax/CodeV/Optiland）的核心是**阻尼最小二乘**：

$$
\min_{\mathbf x}\;\sum_i w_i\left[f_i(\mathbf x)-t_i\right]^2
\;\Longrightarrow\;
(\mathbf J^{\mathsf T}\mathbf W\mathbf J+\lambda\mathbf I)\,\Delta\mathbf x
=-\mathbf J^{\mathsf T}\mathbf W\,\mathbf f
$$

其中 $\mathbf f$ 为像差/评价项（如各视场各频率的 MTF、RMS 波前、畸变），$w_i$ 为权重，
$\lambda$ 为阻尼因子（Levenberg–Marquardt）。$\lambda$ 大时接近梯度下降（稳），
小时接近牛顿法（快）。

**评价函数设计**是优化成败的关键：
* **RMS 波前/点列图**：单视场精细优化的首选；
* **MTF 相关**：直接但计算慢；
* **Zernike 系数加权**：可针对特定像差；
* **约束项**：焦距、后焦、总长、边缘厚度、空气间隔（必须 >0）。

**局部极小问题**：光学优化地形高度非凸。常用对策：
1. 好的**初始结构**（专利/经典结构：Cooke、Tessar、双高斯）——这是行业共识，比算法更重要；
2. **全局优化**（模拟退火/遗传算法/多起点）；
3. **变量释放策略**（先曲率、后厚度、再偏心/非球面）；
4. **人工干预**（换玻璃、拆/合透镜、加非球面）。

## 设计方法/流程

1. **规格书**：焦距、F/#、视场、波段、总长、后焦、畸变、MTF 指标、环境要求。
2. **选初始结构**：按视场/F# 查经典结构（三片 Cooke、四片 Tessar、双高斯、广角反远距、
   远摄）。缩放焦距、调整 F/#。
3. **设变量与约束**：曲率半径、厚度、空气间隔、玻璃（离散/连续）；约束焦距、总长、
   边缘厚度、间隔下限。
4. **粗优化**：RMS 波前 + 少量视场，放开曲率与厚度。
5. **细优化**：加全视场、加 MTF 项、玻璃替换（glass substitution）。
6. **非球面/特殊面**：若指标不够，加 1–2 个非球面（从偶次非球面低阶项开始）。
7. **可制造性收敛**：限制曲率半径与口径比、中心/边缘厚度比、空气间隔、公差敏感项。
8. **公差分析**（见公差条目）→ 迭代。
9. **输出**：面形数据、公差表、镀膜、装配图。

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| 变量数 | 10–50（手机镜头更多） | 曲率+厚度+间隔+非球面项 |
| 评价项数 | 数十–数百 | 视场×频率×像差 |
| 阻尼因子 λ | $10^{-3}$–$10^{2}$ 自适应 | LM 算法 |
| 优化迭代 | 数十–数千次 | 与变量数相关 |
| 经典结构片数 | 3（Cooke）–6+（双高斯/广角） | 视场/F# 决定 |
| 非球面项数 | 4–16（偶次） | 手机镜头常用 10+ |
| 收敛判据 | 评价函数变化 <0.1% | 或人工判断 |

**工程算例**：一个 6 片双高斯、$f$=50 mm、$F$/1.8、±20° 视场，变量约 30 个
（曲率 12 + 厚度 12 + 间隔 5 + 光阑位置），评价项 3 视场 × 3 频率 × 2 方向 = 18 项
加 6 个约束。LM 优化从 RMS 波前 0.9λ 收敛到 0.06λ 通常需 30–80 次迭代；若直接上
MTF 项，迭代数增加 3–5 倍且易卡住 —— 经验做法是"先 RMS 粗收敛，再切 MTF 精修"。

## 常见问题

* **陷入局部极小**：换初始结构、放宽后重优化、用全局优化；不要只在一个结构上死磕。
* **优化后不可制造**：曲率半径过小、镜片过薄/过厚、间隔为负；必须在评价函数里加约束。
* **玻璃被优化成不存在的材料**：用玻璃目录的离散替换（glass substitution）而非连续折射率。
* **MTF 好但公差极敏感**：优化时把"公差灵敏度"作为惩罚项。
* **忽略热/杂光**：红外系统需无热化；广角需考虑杂散光（鬼像）。
* **约束太紧导致无解**：先放松约束找到可行域，再逐步收紧。

## 参考来源

1. Wikipedia, *Optical lens design* — https://en.wikipedia.org/wiki/Optical_lens_design
2. Wikipedia, *History of photographic lens design* — https://en.wikipedia.org/wiki/History_of_photographic_lens_design
3. Wikipedia, *Aspheric lens* — https://en.wikipedia.org/wiki/Aspheric_lens
4. Wikipedia, *Zernike polynomials* — https://en.wikipedia.org/wiki/Zernike_polynomials
