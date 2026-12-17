---
title: 色散模型与玻璃选型：Sellmeier 公式与折射率数据库
category: lens_design
tags: [色散, Sellmeier, 折射率, 玻璃选型, 阿贝数, 消色差, 材料数据库, 本机PDF]
summary: 基于本机 PDF《Dispersion formulas》（RefractiveIndex.INFO 文档，随 optiland 数据库分发）整理：Sellmeier 及各色散模型的形式、系数单位约定与镜头设计中的玻璃选型流程。
credibility: high
source_type: local

sources:
  - title: Sellmeier equation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Sellmeier_equation
  - title: Chromatic aberration (Wikipedia)
    url: https://en.wikipedia.org/wiki/Chromatic_aberration
  - title: Refractive index 数据库文档（RefractiveIndex.INFO, "Dispersion formulas"）
    url: https://en.wikipedia.org/wiki/Sellmeier_equation
---

## 原理

本机 PDF《Dispersion formulas》（RefractiveIndex.INFO, 2014-06-29，随 optiland 材料数据库
分发）开篇即给出**首选模型 Sellmeier**：

$$
n^2-1=\frac{C_1\lambda^2}{\lambda^2-C_3^2}+\frac{C_2\lambda^2}{\lambda^2-C_5^2}
+\cdots+\frac{C_{17}\lambda^2}{\lambda^2-C_{19}^2}
$$

（PDF 中把它写成连加形式，$\lambda$ 单位 µm；本仓库代码用 Schott 常见的三系数写法
$n^2-1=\sum_i B_i\lambda^2/(\lambda^2-C_i)$）。

**其他模型**（PDF 同节列出，用于不同材料/波段）：
* **Cauchy**：$n=A+B/\lambda^2+C/\lambda^4$（简单、适合可见光近似）；
* **Herzberger**：适合红外（Ge、Si）；
* **Sellmeier 2（带 $E$、$F$ 项）**：Schott 新版系数；
* **Conrady / Handbook of Optics** 形式：某些塑料/液体；
* **空气折射率模型**（Ciddor/Edlén）：高精度干涉测量必须用。

**为什么色散模型对镜头设计关键**：
1. 消色差需要准确的 $n_F-n_C$（阿贝数）；模型错 1e-5 就会让焦移估算偏差数 µm；
2. 二级光谱需要**部分色散**（$P_{g,F}$），不同模型精度不同；
3. 红外材料（Ge、Si、ZnSe）在可见光模型下完全失效，必须用对应模型。

**玻璃选型的三步判据**：
* 折射率 $n_d$ → 决定光焦度与曲率；
* 阿贝数 $\nu_d$ → 决定色差与配对；
* 部分色散 $P$ → 决定二级光谱（APO 用异常部分色散材料）。

## 设计方法/流程

1. **确认波段的模型**：可见光用 Sellmeier/Cauchy；红外用 Herzberger/Sellmeier（含声子项）；
   紫外注意吸收边与模型外推风险。
2. **确认单位**：Sellmeier 系数通常按 $\lambda$ 以 µm 给出；代码里若输入 m 必须换算
   （本仓库 `code/lens_design_formulas.py` 的 `sellmeier_n` 即内部 ×1e6）。
3. **算特征波长折射率**：$n_d$、$n_F$、$n_C$、$n_g$，再算 $\nu_d$ 与 $P_{g,F}$。
4. **配对玻璃**：$\nu$ 差大 → 消色差容易；$P$ 差大 → 可压二级光谱（APO）。
5. **核对可得性**：优先选玻璃目录中的牌号（Schott/Ohara/Hoya/CDGM），不要用连续
   折射率"优化"出不存在的材料。
6. **温度/湿度修正**：精密系统需 $dn/dT$ 与热膨胀系数。

## 关键参数与量级

| 材料 | $n_d$ | $\nu_d$ | 备注 |
|---|---|---|---|
| N-BK7 | 1.5168 | 64.17 | 最常用冕牌 |
| N-SF11 | 1.7847 | 25.68 | 常用火石 |
| N-LAK22 | 1.6511 | 55.89 | 高折射率冕牌 |
| 熔石英 | 1.4585 | 67.8 | 宽透射（UV–IR） |
| CaF₂ | 1.4338 | 95.0 | 异常部分色散（APO） |
| Ge | 4.0（10 µm） | — | 红外，需专用模型 |

| 量 | 典型值 |
|---|---|
| Sellmeier 系数数 | 3（可见）/ 5–6（宽谱） |
| 模型精度 | $10^{-5}$–$10^{-6}$（折射率） |
| 波长范围 | 0.3–2.5 µm（普通玻璃） |
| $\nu_d$ 精度要求 | ±0.5%（影响色差预算） |

代码参考：`code/lens_design_formulas.py`（内置 N-BK7/N-SF11/N-LAK22/熔石英的 Sellmeier
系数与 `sellmeier_n`、`abbe_number`；自检：ν(N-BK7)=64.14、ν(N-SF11)=25.67）。

![三种常用玻璃的 Sellmeier 色散曲线](../_assets/fig_sellmeier.png)

**工程算例**：N-BK7 在 486.1 nm（F 线）$n=1.5224$、656.3 nm（C 线）$n=1.5143$，
$\Delta n=0.0081$；一块 $f$=100 mm 的单片 BK7 透镜在 F 与 C 线的焦距差约
$\Delta f/f=\Delta n/(n-1)=0.0157$，即 1.57 mm —— 对应约 15.7 个焦深（$F$/4 时
焦深约 0.1 mm）。这解释了"为什么单片透镜拍彩色照片一定有色边"，也是双胶合存在的
全部理由。

## 常见问题

* **单位搞错**：把 $\lambda$ 以米代入 µm 系数的 Sellmeier 公式，得到荒谬的 $n$（本仓库
  代码已做换算，早期版本曾因此返回负阿贝数）。
* **外推超出模型范围**：紫外/远红外用可见光系数外推，误差可达 0.01–0.1。
* **忽略温度**：$dn/dT$ 在红外材料（Ge、Si）很大，常温数据不能用于高温工况。
* **用体材料数据代替薄膜**：镀膜/蒸镀材料的 $n$ 与体材料差异明显，需椭偏实测。
* **不核对玻璃牌号**：设计出的 $n_d$=1.6237 没有对应产品，需替换后重优化。

最后一个实践建议：建立自己的材料表时，把每个牌号的色散模型、适用波段、数据来源与
测量日期一起记录。不同批次的玻璃折射率会有微小差异，高精度系统应当要求厂商提供
批次实测值，或者在装配后用干涉仪实测波前并做补偿。把材料数据当作"活的资料"而不是
一次性抄来的常数，是长期做镜头设计的基本习惯。

## 参考来源

1. 本机 PDF《Dispersion formulas》（RefractiveIndex.INFO, 2014-06-29，optiland 材料数据库
   文档）— `Dispersion formulas.pdf`
   （本条目据其色散模型清单与 Sellmeier 公式整理，未复制原文段落）
2. Wikipedia, *Sellmeier equation* — https://en.wikipedia.org/wiki/Sellmeier_equation
3. Wikipedia, *Chromatic aberration* — https://en.wikipedia.org/wiki/Chromatic_aberration
4. Wikipedia, *Achromatic lens* — https://en.wikipedia.org/wiki/Achromatic_lens
