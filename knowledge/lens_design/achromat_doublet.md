---
title: 消色差双胶合：玻璃配对、光焦度分配与二级光谱
category: lens_design
tags: [消色差, 双胶合, 阿贝数, 冕牌玻璃, 火石玻璃, 二级光谱, 色差校正, 复消色差]
summary: 推导消色差条件与双胶合的光焦度分配，给出玻璃选型判据、二级光谱的不可消除性与复消色差（APO）的工程做法。
credibility: high
sources:
  - title: Achromatic lens (Wikipedia)
    url: https://en.wikipedia.org/wiki/Achromatic_lens
  - title: Doublet (lens) (Wikipedia)
    url: https://en.wikipedia.org/wiki/Doublet_%28lens%29
  - title: Chromatic aberration (Wikipedia)
    url: https://en.wikipedia.org/wiki/Chromatic_aberration
  - title: Apochromat (Wikipedia)
    url: https://en.wikipedia.org/wiki/Apochromat
---

## 原理

**色差的来源**：材料折射率随波长变化。定义**阿贝数**（dispersion measure）：

$$
\nu_d=\frac{n_d-1}{n_F-n_C}
$$

（$d$=587.6 nm，$F$=486.1 nm，$C$=656.3 nm）。$\nu$ 越大色散越小（冕牌 $\nu\approx60$–70，
火石 $\nu\approx25$–40）。

**消色差条件**（两片薄透镜接触，$d=0$）：

$$
\phi_1+\phi_2=\phi,\qquad
\frac{\phi_1}{\nu_1}+\frac{\phi_2}{\nu_2}=0
$$

解得

$$
\phi_1=\phi\,\frac{\nu_1}{\nu_1-\nu_2},\qquad
\phi_2=-\phi\,\frac{\nu_2}{\nu_1-\nu_2}
$$

因为 $\nu_1>\nu_2$（冕牌在前），$\phi_1>0$、$\phi_2<0$：**正冕牌 + 负火石**，这就是双胶合
（achromatic doublet）的基本结构。

**二级光谱（secondary spectrum）**：消色差只让两个波长（F、C）焦点重合，第三个波长
（d 或 g）仍有残余离焦：

$$
\Delta f_{secondary}\propto f\,\frac{P_1-P_2}{\nu_1-\nu_2}
$$

其中 $P$ 为**部分色散比**（relative partial dispersion）。普通玻璃的 $P$–$\nu$ 近似线性
（"玻璃线"），因此二级光谱**无法用普通玻璃消除** —— 这是消色差镜头的理论极限，约
$f/2000$ 量级。

**复消色差（APO）**：用三种波长校正 + 特殊部分色散材料（萤石 CaF₂、ED 玻璃、FK 系列），
把二级光谱压到 $f/10000$ 量级。

![三种常用玻璃的色散曲线与消色差原理](../_assets/fig_sellmeier.png)

![双胶合光路（共焦点）](../_assets/fig_lens_layout.png)

## 设计方法/流程

1. **算 $\nu$**：由 Sellmeier 系数算 $n_d,n_F,n_C$ 与 $\nu_d$（`code/lens_design_formulas.py`
   的 `abbe_number`）。
2. **选玻璃对**：$\nu$ 差越大，光焦度分配越"轻松"（$\phi_2$ 不致过大）；常用
   N-BK7/N-SF11（$\nu$ 64/26）。
3. **分配光焦度**：按上式；检查 $\phi_2$ 是否过大（会导致曲率过弯、高级像差大）。
4. **定曲率**：先定第一片形状（等凸或最佳弯曲），再由胶合面连续性与 $\phi_2$ 解出
   第三面曲率（`achromat_doublet`）。
5. **优化**：放开曲率与厚度，用真实玻璃替换，压缩球差与二级光谱。
6. **验收**：看 F/C 焦点差（应 <焦深）、g 线离焦（二级光谱）。

## 关键参数与量级

| 玻璃 | $n_d$ | $\nu_d$ | 角色 |
|---|---|---|---|
| N-BK7 | 1.5168 | 64.17 | 正透镜（冕牌） |
| N-K5 | 1.5225 | 59.5 | 正透镜 |
| N-SF11 | 1.7847 | 25.7 | 负透镜（火石） |
| N-F2 | 1.6200 | 36.4 | 负透镜 |
| CaF₂ | 1.4338 | 95.0 | APO 用（异常部分色散） |

| 指标 | 典型值 |
|---|---|
| 双胶合二级光谱 | $f/2000$–$f/3000$ |
| APO 二级光谱 | $f/10000$ 量级 |
| 消色差带宽 | F–C（约 170 nm） |
| 胶合面曲率 | 与第一片后表面相同 |

代码参考：`code/lens_design_formulas.py`（`abbe_number` 算 N-BK7 ν=64.14、N-SF11 ν=25.67；
`achromat_split`/`achromat_doublet` 给出光焦度与曲率，自检：$\phi_1/\nu_1+\phi_2/\nu_2=0$）。

**工程算例**：$f$=100 mm 的双胶合，取 N-BK7（ν=64.17）与 N-SF11（ν=25.68）：
$\phi_1=1/100\times64.17/(64.17-25.68)=0.0167$ mm$^{-1}$（$f_1$=60 mm），
$\phi_2=-0.0100$（$f_2$=-100 mm），两片光焦度比约 1.67:1。若换成 ν 差更小的
N-BK7/N-F2（64/36），$f_1$ 变成 54 mm、$f_2$ 变 −122 mm —— 负片曲率更平缓，
但消色差能力也变弱（二级光谱近似不变，F–C 消色差仍成立）。

## 常见问题

* **以为消色差=无色差**：只校两个波长，二级光谱仍在（约 $f/2000$）。
* **玻璃对 $\nu$ 差太小**：$\phi_2$ 过大，负片曲率过弯，高级像差与公差恶化。
* **胶合面脱胶**：紫外胶老化/热失配；大口径用光胶或分离式。
* **消色差但球差大**：色差与球差要联合优化，弯曲形状同时影响两者。
* **用折射率差代替阿贝数选玻璃**：色差看 $\nu$，不是看 $n$ 差。

还有两个工程细节值得记录。第一，胶合面的曲率必须与第一片后表面完全一致，否则会
产生额外空气层，等于引入了未校正的面；第二，胶合胶层的折射率应接近两侧玻璃的平均
值，否则胶层本身会成为第三个光学面。这两点在图纸上很容易被忽略，却直接决定装配后
能否达到设计值。

再补充一个成本视角：双胶合的胶合工序本身有良率损失，口径越大、曲率越弯，脱胶风险
越高。因此小口径镜头偏好胶合以简化装配，大口径或高低温环境则常用"分离式消色差"。
设计时若把胶合面曲率做得过弯，装配端往往会要求改成空气间隔，这会带来额外自由度
与像差变化，需要在设计阶段就与工艺方确认。

## 参考来源

1. Wikipedia, *Achromatic lens* — https://en.wikipedia.org/wiki/Achromatic_lens
2. Wikipedia, *Doublet (lens)* — https://en.wikipedia.org/wiki/Doublet_%28lens%29
3. Wikipedia, *Chromatic aberration* — https://en.wikipedia.org/wiki/Chromatic_aberration
4. Wikipedia, *Apochromat* — https://en.wikipedia.org/wiki/Apochromat
5. Wikipedia, *Sellmeier equation* — https://en.wikipedia.org/wiki/Sellmeier_equation
