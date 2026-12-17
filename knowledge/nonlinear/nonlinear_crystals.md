---
title: 非线性晶体与材料选型：透明范围、损伤阈值与 d_eff
category: nonlinear
tags: [非线性晶体, BBO, KDP, KTP, PPLN, 损伤阈值, 透明范围, 选型, 走离]
summary: 汇总常用非线性晶体的关键参数与选型逻辑（波段、d_eff、走离、损伤阈值、QPM 能力），给出不同应用场景的推荐组合。
credibility: high
sources:
  - title: Nonlinear optics (Wikipedia)
    url: https://en.wikipedia.org/wiki/Nonlinear_optics
  - title: Crystal optics (Wikipedia)
    url: https://en.wikipedia.org/wiki/Crystal_optics
  - title: RP Photonics, Birefringence
    url: https://www.rp-photonics.com/birefringence.html
  - title: Sellmeier equation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Sellmeier_equation
---

## 原理

非线性晶体选型的核心是四条约束的交集：

1. **透明范围**：避免吸收（尤其深紫外与中红外）；
2. **有效非线性系数 $d_{eff}$**：决定效率（$\eta\propto d_{eff}^2$）；
3. **相位匹配能力**：双折射（角度/温度）或 QPM（周期极化）；
4. **损伤阈值**：决定可用峰值功率；
5. 附加：走离角、潮解性、热导率、能否大尺寸生长。

**$d_{eff}$ 与偏振**：$d_{eff}$ 是 $d_{ijk}$ 在特定偏振组合上的投影，因此同一晶体对不同
匹配类型（I/II 类）的 $d_{eff}$ 不同；例如 LiNbO₃ 的 $d_{33}\approx27$ pm/V 只在
"全部同偏振"时可用（需 QPM 才能匹配）。

**QPM 的价值**：允许使用晶体的最大非线性系数分量，且可通过设计极化周期匹配任意波长，
无走离（当偏振方向一致时）。代价是 $(2/\pi)^2$ 的固有因子与极化工艺成本。

**损伤**：ns 脉冲下表面损伤阈值通常 1–10 J/cm²（BBO ~5 J/cm² @1064 nm, 10 ns）；
fs 脉冲下机制不同（多光子/雪崩），阈值更高但需考虑自聚焦。

## 设计方法/流程

1. **列需求**：泵浦波长/带宽/脉宽、目标波长、峰值功率、重复频率、效率目标。
2. **筛透明范围**：目标波长必须在透明窗口内且远离吸收边。
3. **算匹配**：双折射晶体解 $\theta$（或 $T$）；无合适匹配则考虑 QPM 晶体。
4. **比 $d_{eff}$**：在满足匹配的候选里选 $d_{eff}$ 最大的。
5. **查走离与接收角**：走离大 → 有效长度短 → 换 NCPM 或 QPM。
6. **查损伤与热**：算峰值功率密度与平均功率，留 2–3 倍安全裕度。
7. **考虑工程性**：潮解（KDP 类）、温控需求、成本、可得尺寸。

## 关键参数与量级

| 晶体 | 透明范围 | $d_{eff}$ (pm/V) | 走离 | 特点 |
|---|---|---|---|---|
| BBO | 190–2600 nm | ~2.0（I 类） | 3°–5° | 紫外/深紫外，宽带 |
| KDP/DKDP | 200–1500 nm | ~0.3 | 小 | 大口径、高损伤、可生长大晶体 |
| KTP | 350–4500 nm | ~3.2 | 小 | 高 $d_{eff}$、无潮解 |
| LiNbO₃（QPM） | 350–5000 nm | 14–17（$d_{33}$） | 0（QPM） | 通信/中红外，需极化 |
| LBO | 160–2600 nm | ~0.85 | 小 | 高损伤、NCPM |
| GaAs（QPM） | 1–17 µm | ~90（$d_{14}$） | — | 中红外/THz |
| KBBF | 深紫外 | 小 | — | 深紫外（层状晶体） |

| 指标 | 典型值 |
|---|---|
| 损伤阈值（ns） | 1–10 J/cm² |
| 走离角 | 0°–5° |
| 温控精度 | ±0.1 °C（温度匹配） |
| 通光孔径 | 2–50 mm |

代码参考：`code/spdc_phase_matching.py` 内置 BBO/KDP 的 Sellmeier 与匹配计算；
`code/nonlinear_shg.py` 内置常用材料的 $d_{eff}$ 量级表。

**工程算例**：1064→532 nm 倍频，若用 KDP（$d_{eff}$=0.3 pm/V）需 ~30 mm 晶体才能达到
10% 效率；换 KTP（3.2 pm/V）只要 3 mm 量级（$\eta\propto d^2L^2$，$d$ 大 10 倍 →
长度可短 10 倍）；再换 PPLN（$d_{eff}$=16 pm/V，QPM）只需 ~1 mm，但受光折变限制
需加热到 100 °C 以上。选型时先算"达到目标效率所需长度"，再查该长度的走离与损伤是否
可接受。

## 常见问题

* **深紫外效率极低**：材料吸收 + 表面损伤 + 走离，常需 NCPM + 短晶体 + 高重复率。
* **KDP 潮解**：湿度控制或选 KTP/LBO 替代。
* **PPLN 光折变损伤**：高功率下需加热（100–200 °C）运行以降低光折变。
* **数值比较 $d$ 时口径不一致**：不同文献对 $d$ 与 $\chi^{(2)}$ 的 1/2 因子约定不同。
* **忽略空间走离导致仿真偏乐观**：必须把走离计入有效长度。

**适用边界**：本节的 $d_{eff}$ 是"量级参考"，具体数值依赖偏振组合、匹配类型与波长，
且不同文献对 $d$ 与 $\chi^{(2)}$ 的 1/2 因子约定不同，直接比较会差 2 倍。工程上
必须用**厂商数据手册 + 实测**校核。另外，损伤阈值随脉宽（ns/ps/fs）、重复频率、
光斑尺寸与表面处理变化很大，手册值只能作为起点，实际系统要留 2–3 倍裕度。

## 参考来源

1. Wikipedia, *Nonlinear optics* — https://en.wikipedia.org/wiki/Nonlinear_optics
2. Wikipedia, *Crystal optics* — https://en.wikipedia.org/wiki/Crystal_optics
3. RP Photonics, *Birefringence* — https://www.rp-photonics.com/birefringence.html
4. Wikipedia, *Sellmeier equation* — https://en.wikipedia.org/wiki/Sellmeier_equation
