---
title: 时空涡旋的级联非线性频率转换：拓扑荷守恒与波长调谐
category: nonlinear
tags: [STOV, 倍频, 三倍频, 拓扑荷守恒, 级联非线性, 波长调谐, 相位匹配, 本机PDF]
summary: 基于本机 PDF《Frequency conversion of highly charged femtosecond spatiotemporal optical vortices in cascaded nonlinear crystals》（Nat. Commun. 2026）整理：l=40 高荷 STOV 的级联 SHG/THG、l₂ω=2lω 守恒规则与频域奇点调谐。
credibility: high
source_type: local

sources:
  - title: Frequency conversion of highly charged femtosecond spatiotemporal optical vortices in cascaded nonlinear crystals (DOI 10.1038/s41467-026-75464-0)
    url: https://doi.org/10.1038/s41467-026-75464-0
  - title: Second-harmonic generation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Second-harmonic_generation
  - title: Sum-frequency generation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Sum-frequency_generation
  - title: Optical vortex (Wikipedia)
    url: https://en.wikipedia.org/wiki/Optical_vortex
---

## 原理

本机 PDF《Frequency conversion of highly charged femtosecond spatiotemporal optical
vortices in cascaded nonlinear crystals》（Liang 等，Nature Communications 2026，
DOI 10.1038/s41467-026-75464-0）报告了时空涡旋（STOV）在级联非线性晶体中的频率转换：

* 此前 STOV 的倍频研究多局限于输入拓扑荷 $l^{(\omega)}=1$；该工作实现了**级联二倍频
  与三倍频**，实现更大的光谱覆盖与波长可调性，并把拓扑荷推到 **$l^{(\omega)}=40$**；
* 高拓扑荷来自**拓扑荷守恒规则**：
  $$
  l^{(2\omega)}=2\,l^{(\omega)},\qquad l^{(3\omega)}=3\,l^{(\omega)}
  $$
* 波长调谐通过**控制频域中相位奇点的位置**并结合**非线性相位匹配条件**优化实现；
* 实验把"时空拓扑荷守恒"推广到一般非线性参量过程，为产生**可调、高荷、深紫外**的
  STOV 提供了基础方法。

物理图像：STOV 的相位绕 $(x,t)$ 平面旋转，携带横向 OAM。在 $\chi^{(2)}$ 倍频中，两个
基频光子合成一个倍频光子，相位相加 $\Rightarrow$ 拓扑荷加倍；三倍频同理 $3l$。这与
空间 OAM 在 SHG 中"$l\to2l$"的规则同源，只是"平面"从 $(x,y)$ 换成了 $(x,t)$。

**为什么需要级联**：单级 SHG 只能到二倍频（如 800→400 nm）；再对倍频光做一次 SHG
（400→200 nm）即级联，可进入深紫外。级联的关键是**每一级都要满足相位匹配**，且中间
波长要在晶体透明范围内。

## 设计方法/流程

1. **选晶体与级联方案**：第一级 SHG（如 BBO），第二级对倍频光再 SHG（需另一块晶体或
   同一晶体的不同匹配角）。
2. **算相位匹配**：每级独立满足 $\Delta k=0$；注意群速度失配在 fs 脉冲下限制有效长度。
3. **拓扑荷预算**：目标 $l^{(2\omega)}$ 决定输入的 $l^{(\omega)}=l^{(2\omega)}/2$；
   三倍频时 $l^{(3\omega)}=3l^{(\omega)}$。
4. **波长调谐**：移动频域相位奇点位置改变 STOV 的时空结构，配合匹配角优化输出波长。
5. **诊断**：单发时空干涉（TG-SSSI）测拓扑荷与脉宽；光谱仪测波长。
6. **效率**：级联总效率为各级乘积（典型每级 10%–40%）。

## 关键参数与量级

| 参数 | 典型值 | 说明 |
|---|---|---|
| 输入拓扑荷 | $l^{(\omega)}=1$–40 | 本工作最高 40 |
| 倍频拓扑荷 | $l^{(2\omega)}=2l^{(\omega)}$ | 最高 80 |
| 三倍频拓扑荷 | $l^{(3\omega)}=3l^{(\omega)}$ | 最高 120（规则外推） |
| 波长覆盖 | 近红外 → 深紫外 | 级联扩展 |
| 脉宽 | fs | 需考虑 GVM |
| 每级效率 | 10%–40% | 受匹配与走离限制 |
| 相位匹配 | 角度/温度调谐 | 每级独立 |

## 常见问题

* **级联后效率骤降**：第二级晶体对倍频光的吸收/反射、匹配角偏差。
* **拓扑荷不符合 $2l$**：中间过程存在其他非线性效应（如自相位调制）污染相位。
* **脉冲展宽**：群速度失配导致倍频脉冲比基频长，级联后更明显。
* **深紫外波段晶体吸收**：需选宽带隙晶体（BBO、KBBF）并考虑表面损伤。
* **诊断困难**：STOV 的拓扑荷不能用普通相机测，需要时空干涉。

**实践清单**：

1. 先算每一级的相位匹配，级联时中间波长必须落在晶体透明窗口内；
2. 拓扑荷按倍频规则倍增，设计输入荷时就要为后级留余量；
3. 飞秒脉冲要算群速度失配，晶体过长会让倍频脉冲展宽并降低峰值功率；
4. 诊断必须做单发时空测量，普通相机只能看到积分后的强度；
5. 深紫外级联要特别关注晶体吸收边与表面损伤阈值。

## 参考来源

1. 本机 PDF《Frequency conversion of highly charged femtosecond spatiotemporal optical
   vortices in cascaded nonlinear crystals》, Liang et al., Nat. Commun. (2026) —
   `s41467-026-75464-0.pdf`
   （本条目据其摘要与引言整理，未复制原文段落）
2. DOI: https://doi.org/10.1038/s41467-026-75464-0
3. Wikipedia, *Second-harmonic generation* — https://en.wikipedia.org/wiki/Second-harmonic_generation
4. Wikipedia, *Sum-frequency generation* — https://en.wikipedia.org/wiki/Sum-frequency_generation
