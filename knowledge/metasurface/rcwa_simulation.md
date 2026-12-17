---
title: 超表面严格仿真：RCWA、局部周期近似与全波方法的取舍
category: metasurface
tags: [RCWA, 严格耦合波, FDTD, 局部周期近似, 仿真流程, 收敛性, 超表面建模]
summary: 说明 RCWA 的数学结构、收敛性与适用场景，对比 FDTD/FEM 与局部周期近似的取舍，给出超表面从单元到整面的仿真工作流。
credibility: high
sources:
  - title: Rigorous coupled-wave analysis (Wikipedia)
    url: https://en.wikipedia.org/wiki/Rigorous_coupled-wave_analysis
  - title: Diffraction grating (Wikipedia)
    url: https://en.wikipedia.org/wiki/Diffraction_grating
  - title: Effective medium approximations (Wikipedia)
    url: https://en.wikipedia.org/wiki/Effective_medium_approximations
---

## 原理

**RCWA（严格耦合波分析）**把周期性结构沿传播方向分层，每层内介电常数沿横向周期变化，
把场按**空间谐波（Floquet–Bloch 模式）**展开：

$$
E(x,y,z)=\sum_{m,n}\mathbf{S}_{mn}(z)\,e^{i(k_{x0}+mK_x)x}\,e^{i(k_{y0}+nK_y)y}
$$

代入麦克斯韦方程得到关于 $\mathbf{S}_{mn}(z)$ 的一阶耦合微分方程组，用本征值分解求解：

$$
\frac{\mathrm{d}\mathbf{S}}{\mathrm{d}z}=\mathbf{A}\,\mathbf{S}
\quad\Rightarrow\quad
\mathbf{S}(z)=\mathbf{V}e^{\mathbf{\Lambda}z}\mathbf{V}^{-1}\mathbf{S}(0)
$$

最后用散射矩阵（S-matrix）把各层串联，避免大厚度时的数值不稳定（这是"稳定 RCWA"
的关键改进）。RCWA 的复杂度 $O(N^3)$（$N$ 为保留的谐波数），对 2D 周期结构通常取
$N=15\times15$ 到 $31\times31$。

**收敛性**：TM 偏振（电场平行于光栅矢量）收敛慢，需对介电常数做 Li 规则傅里叶分解；
谐波数不足会给出错误的相位与效率。

**局部周期近似（LPA）**：假设每个单元的行为与无限周期阵列中相同，逐单元用 RCWA 算相位
后再拼接。LPA 在相位梯度较小（$\mathrm{d}\varphi/\mathrm{d}x\cdot\Lambda\ll2\pi$）、
NA<0.5 时误差可接受（效率误差 3%–10%）；高 NA 或强共振时误差显著，需要整面仿真。

**FDTD/FEM** 是时域/频域全波方法，可处理非周期、有限尺寸、材料色散与非线性，但三维
大阵列计算量巨大（TB 级内存、小时级机时）。工程策略通常是：单元用 RCWA，整面用小尺寸
FDTD 抽检，再用 LPA 放大。

## 设计方法/流程

1. **单元级**：RCWA 扫参数（周期、柱宽、柱高），$\Lambda$ 取一到两个周期，边界取周期
   边界；谐波数做收敛扫描（相位变化 <0.5°）。
2. **验证 EMA**：把 RCWA 的 $(w,\varphi,T)$ 与 EMA 对比，判断是否处于共振区。
3. **拼面验证**：取 10×10 单元左右的超胞，用 FDTD 算聚焦效率，与 LPA 结果比较。
4. **整面评估**：LPA 拼接得到效率图；对大角度区域做局部 FDTD 修正。
5. **加工偏差仿真**：把侧壁角（85° vs 90°）、圆角、材料损耗加入 RCWA，评估效率下降。

## 关键参数与量级

| 方法 | 适用 | 典型规模 | 误差来源 |
|---|---|---|---|
| EMA | 快速初筛 | 解析 | 共振区误差 30%+ |
| RCWA | 周期单元 | $N$=15×15–31×31 | 谐波截断、TM 收敛 |
| LPA | 整面拼接 | 逐单元 | 忽略单元间耦合 |
| FDTD | 有限阵列/非周期 | 10–50 µm 见方 | 网格色散、PML |
| FEM | 复杂几何 | 小区域 | 网格量 |

| 量 | 典型值 |
|---|---|
| RCWA 谐波数 | 15×15 – 31×31 |
| 单点计算时间 | 1–20 s（2D 周期） |
| 收敛判据 | 相位差 <0.5°、效率差 <0.5% |
| FDTD 网格 | $\lambda/20$ 以内 |
| LPA 适用 NA | <0.5 |

**工程算例**：可见光 TiO$_2$ 单元（$\Lambda$=400 nm、$H$=600 nm），RCWA 谐波数从
11×11 加到 21×21 时相位只变 0.4°，效率变 0.3%，说明已收敛；换成 TM 偏振（电场平行
于光栅矢量）时同样谐波数下相位差 3.2°，必须用 Li 规则分解介电常数并加到 31×31。
一个 10×10 单元的超胞用 FDTD（网格 25 nm、10 µm 见方）约需 20–40 GB 内存，
所以整面评估仍以"RCWA 单元库 + 局部周期近似"为主，FDTD 只做抽检。

## 常见问题

* **RCWA 不收敛**：TM 偏振未用 Li 规则；谐波数不够；层内结构有斜边（需分段近似）。
* **仿真效率 90%，实测 60%**：加工侧壁、材料损耗（a-Si 在可见光吸收大）、测量收光
  口径不足。
* **LPA 预测大角度效率偏高**：单元间耦合被忽略，需整面 FDTD 校正。
* **周期取太大**：出现高阶衍射（$\Lambda>\lambda/n$），能量泄漏到非目标级次。
* **材料数据不准**：使用实测椭偏数据而不是手册值（薄膜折射率与体材料差异明显）。

## 参考来源

1. Wikipedia, *Rigorous coupled-wave analysis* — https://en.wikipedia.org/wiki/Rigorous_coupled-wave_analysis
2. Wikipedia, *Diffraction grating*（RCWA 的经典应用对象） — https://en.wikipedia.org/wiki/Diffraction_grating
3. Wikipedia, *Effective medium approximations* — https://en.wikipedia.org/wiki/Effective_medium_approximations
4. Wikipedia, *Electromagnetic metasurface* — https://en.wikipedia.org/wiki/Electromagnetic_metasurface
