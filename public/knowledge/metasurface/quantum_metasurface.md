---
title: 量子超表面：用超构表面对单光子做自旋-轨道纠缠
category: metasurface
tags: [量子超表面, 自旋轨道纠缠, Bell态, 几何相位, 单光子, 量子光源, 超构材料]
summary: 基于本机 PDF《Quantum metamaterials: entanglement of spin and orbital angular momentum of a single photon》整理：介质超表面如何用几何相位产生四个 Bell 态，以及该路线的实验条件与局限。
credibility: high
source_type: local

sources:
  - title: Engineering Quantum Light Sources with Flat Optics (arXiv 2402.16265)
    url: https://arxiv.org/abs/2402.16265
  - title: Electromagnetic metasurface (Wikipedia)
    url: https://en.wikipedia.org/wiki/Electromagnetic_metasurface
  - title: Geometric phase (Wikipedia)
    url: https://en.wikipedia.org/wiki/Geometric_phase
---

## 原理

本机 PDF《Quantum metamaterials: entanglement of spin and orbital angular momentum of
a single photon》（Stav, Faerman, Maguid, Oren, Kleiner, Hasman, Segev，Technion）报告的
核心思想是：**超表面本身就是量子态制备器**。

介质超表面由亚波长纳米天线构成，每个天线的散射相位可独立设计。对圆偏振单光子，
几何相位（PB 相位）给出

$$
\varphi_{PB}=\pm2\theta
$$

即"自旋翻转 ⇒ 轨道相位 $\pm2\theta$"。若把转角按 $\theta=\alpha\phi/2$（$\phi$ 为方位角）
排布，则自旋翻转分量获得螺旋相位 $e^{i\alpha\phi}$，即携带 OAM。

对单个光子，自旋（$\sigma=\pm1$）与轨道（$l=\pm\alpha$）由此**绑定**，形成纠缠态

$$
|\Psi\rangle=\frac{1}{\sqrt2}\left(|L,+l\rangle+e^{i\chi}|R,-l\rangle\right)
$$

通过设计 $\chi$（由单元几何与全局相位决定）可以构造四个 Bell 态：

$$
|\Phi^\pm\rangle=\frac{|L,l\rangle\pm|R,-l\rangle}{\sqrt2},\qquad
|\Psi^\pm\rangle=\frac{|L,-l\rangle\pm|R,l\rangle}{\sqrt2}
$$

论文的实验要点（据 PDF 摘要与正文）：采用介质（而非金属）超表面以避免等离激元的
吸收损耗；用几何相位实现四个 Bell 态的片上产生；通过量子态层析（quantum state
tomography）验证纠缠，测得保真度高于经典极限。作者把这一方向称为 "quantum
metamaterials"——把超构材料当作量子光学元件使用。

**为什么重要**：传统上产生自旋-轨道纠缠需要干涉仪（多端口、需相位稳定），超表面把
整个干涉仪"压缩"成一片厚度不到 1 µm 的器件，且天然对准、可批量制造。这是量子光源
片上化的关键一步。

## 设计方法/流程

1. **确定目标 Bell 态**：选择 $l$、$\chi$ 与自旋分配。
2. **单元设计**：介质纳米柱（TiO₂/Si₃N₄），矩形截面提供 $\pi$ 相位延迟（半波片条件），
   转角 $\theta$ 编码几何相位。
3. **空间排布**：$\theta(\phi)=(\chi\pm\alpha\phi)/2$，使自旋翻转分量的相位即为目标态。
4. **同手性抑制**：未翻转的自旋分量不带相位（相当于零级），需在探测端用偏振滤波
   或设计"全偏振转换"单元抑制。
5. **量子态层析**：用 QWP+HWP+偏振片 + 单光子探测器做投影测量，重构密度矩阵，
   用保真度与 concurrence 判定纠缠。

## 关键参数与量级

| 参数 | 典型值 | 说明 |
|---|---|---|
| 工作波长 | 800 nm / 1550 nm | 常用 SPDC 波段 |
| 器件厚度 | 0.5–1 µm | 远小于干涉仪 |
| 拓扑荷 $|l|$ | 1–10 | 由 $\alpha$ 决定 |
| Bell 态保真度 | >0.9（实验） | 高于经典极限 0.5（两比特） |
| 单光子源 | SPDC（BBO/PPLN） | 与超表面配合 |
| 探测 | SNSPD/APD | 暗计数 <100 Hz（SNSPD） |
| 效率 | 10%–60% | 单光子计数率受限 |

**工程算例**：SPDC 源（405 nm 泵浦，810 nm 简并）每秒产生 $10^5$ 对光子，超表面
单光子透射效率 60%、收集与滤波 50%、SNSPD 效率 90%，则符合计数约
$10^5\times0.6\times0.5\times0.9\approx2.7\times10^4$/s —— 足以在几分钟内完成
16 组投影的态层析。若保真度只有 0.85 而不是 0.95，通常是同手性泄漏（未偏振滤波）
或波片相位误差，而不是超表面本身。

## 常见问题

* **同手性分量造成"白background"**：未翻转分量不经几何相位，形成未调制背景，降低
  纠缠可见度；需偏振滤波或全转换单元。
* **保真度不达标**：态层析的投影基未校准、波片相位误差、探测器暗计数。
* **损耗**：单光子实验对损耗极敏感，超表面的透射效率直接决定计数率。
* **波长不匹配**：SPDC 光子带宽可能超出超表面的共振带宽。
* **对准**：单模光纤耦合对波前质量敏感，超表面的相位误差会被放大。

## 参考来源

1. 本机 PDF《Quantum metamaterials: entanglement of spin and orbital angular momentum of
   a single photon》(Stav et al., Technion) —
   `Stav_2018_Quantum_entanglement_metamaterials.pdf`
   （本条目据其摘要与引言整理，未复制原文段落）
2. *Engineering Quantum Light Sources with Flat Optics*, arXiv:2402.16265 — https://arxiv.org/abs/2402.16265
3. Wikipedia, *Electromagnetic metasurface* — https://en.wikipedia.org/wiki/Electromagnetic_metasurface
4. Wikipedia, *Geometric phase* — https://en.wikipedia.org/wiki/Geometric_phase
