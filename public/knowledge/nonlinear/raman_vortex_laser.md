---
title: 环形泵浦 Nd:YVO₄ 自拉曼涡旋激光器：模式竞争与 OAM 传递
category: nonlinear
tags: [自拉曼激光, 涡旋激光, Nd:YVO4, 环形泵浦, 受激拉曼散射, 模式竞争, 本机PDF]
summary: 基于本机 PDF 关于环形泵浦 Nd:YVO₄ 自拉曼涡旋激光器的两篇材料整理：环形泵浦如何选择 LG 模、拉曼分支竞争与阈值量级、OAM 在受激拉曼过程中的传递规则。
credibility: high
source_type: local

sources:
  - title: Stimulated Raman scattering (Wikipedia)
    url: https://en.wikipedia.org/wiki/Stimulated_Raman_scattering
  - title: Optical vortex (Wikipedia)
    url: https://en.wikipedia.org/wiki/Optical_vortex
  - title: Orbital angular momentum of light (Wikipedia)
    url: https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
---

## 原理

本机两份 PDF 材料（《Transient multimode competition and orbital-angular-momentum transfer
in a ring-pumped 2-mm Nd:YVO₄ self-Raman vortex laser》与扬州大学《环形泵浦 Nd:YVO₄
自拉曼涡旋光激光器的研究》，激光与光电子学进展 2026, 63(1): 0114008）讨论同一条技术路线：

**环形泵浦 + 自拉曼 = 直接输出涡旋激光**。

* **环形泵浦的作用**：把泵浦光做成环形（如 axicon 产生 1° 环），使增益分布呈环状，
  与 LG₀,±₁ 模的环形光强重叠更好，从而**抑制基模、选择高阶涡旋模**。理论材料给出
  环形泵浦/LG 模重叠率 0.8 的算例。
* **自拉曼过程**：Nd:YVO₄ 同时是激光介质与拉曼介质。1066.6 nm 基频经 259 cm⁻¹ 与
  890 cm⁻¹ 两个拉曼分支频移，产生 1096.90、1178.47、1215.57 nm 的斯托克斯光；
  对应拉曼增益系数约 2.3 与 4.5 cm/GW（特定偏振/散射几何）。
* **OAM 传递**：受激拉曼散射是 $\chi^{(3)}$ 过程，泵浦光子的 OAM 由斯托克斯光子继承，
  因此基频涡旋（$l$）拉曼后仍为同一 $l$ 的涡旋 —— 这是"涡旋激光"的物理基础。
* **阈值量级**（理论材料给出的小信号算例）：5% 斯托克斯输出耦合、输入镜反射率 99.8%、
  内损耗 0.2 m⁻¹、重叠 0.8 时，两个一阶斯托克斯分支的阈值分别为 **73.5 与
  37.6 MW/cm²**（对应约 20 W、808 nm 二极管泵浦 + 1° axicon 的算例）。
* **模式竞争**：多模竞争 + 瞬态拉曼相干决定最终输出的模式与手性；谐振腔不对称或插入
  标准具可选择性 $\pm l$。

## 设计方法/流程

1. **泵浦整形**：axicon 或环形光阑得到环形泵浦，环半径匹配 LG 模环半径
   $r_{max}\approx w\sqrt{|l|/2}$。
2. **腔设计**：基频与斯托克斯同时谐振（双共振）可降低阈值；计算腔长与纵模间隔。
3. **拉曼分支选择**：镀膜（对目标斯托克斯波长高反/部分透射）与晶体长度决定哪个分支
   起振；两分支竞争时阈值差决定主导分支。
4. **手性选择**：腔内标准具/不对称光阑实现 $+l$ 或 $-l$ 选择。
5. **热管理**：Nd:YVO₄ 热透镜随泵浦功率变化，需计算热焦距对模体积的影响。
6. **输出验证**：测光谱（确认斯托克斯波长）、光束形貌（环形）、OAM（干涉/模式投影）。

## 关键参数与量级

| 参数 | 典型值 | 说明 |
|---|---|---|
| 泵浦 | 808 nm, ~20 W | 连续二极管 |
| 晶体 | 2 mm c-cut Nd:YVO₄ | 自拉曼介质 |
| 基频 | 1066.6 nm | Nd³⁺ 跃迁 |
| 拉曼频移 | 259 / 890 cm⁻¹ | 两分支竞争 |
| 斯托克斯波长 | 1096.90 / 1178.47 / 1215.57 nm | 对应不同分支 |
| 拉曼增益 | 2.3 / 4.5 cm/GW | 依偏振/几何 |
| 阈值（算例） | 37.6–73.5 MW/cm² | 5% 输出耦合 |
| 重叠效率 | ~0.8 | 环形泵浦/LG |
| 输出拓扑荷 | $|l|=1$（典型） | 由泵浦/腔决定 |

## 常见问题

* **起振在两个分支间跳变**：镀膜与晶体长度未把阈值拉开；调节输出耦合或温度。
* **输出不是涡旋而是环状多模**：环形泵浦与 LG 模重叠不足，或腔不对称破坏模式选择。
* **阈值远高于理论**：未计入热透镜、腔损耗估计偏低、拉曼增益的偏振依赖被忽略。
* **手性不可控**：腔内无可选择元件，$+l$ 与 $-l$ 随机跳变。
* **瞬态效应**：脉冲泵浦时拉曼相干建立时间影响模式竞争（理论材料的瞬态部分即讨论此）。

## 参考来源

1. 本机 PDF《Transient multimode competition and orbital-angular-momentum transfer in a
   ring-pumped 2-mm Nd:YVO4 self-Raman vortex laser》—
   `NdYVO4_Raman_Vortex_Theory.pdf`
   （摘要与引言整理：拉曼分支、阈值与模式竞争结论）
2. 本机 PDF《环形泵浦 Nd:YVO₄ 自拉曼涡旋光激光器的研究》，陆庆烨等，激光与光电子学进展
   2026, 63(1): 0114008 —
   `扬州大学-Lu et al.-环形泵浦Nd_YVO4自拉曼涡旋激光器的研究.pdf`
3. Wikipedia, *Stimulated Raman scattering* — https://en.wikipedia.org/wiki/Stimulated_Raman_scattering
4. Wikipedia, *Optical vortex* — https://en.wikipedia.org/wiki/Optical_vortex
