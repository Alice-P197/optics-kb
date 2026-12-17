---
title: 扭曲光子：用 OAM 做高维量子信息（qudit）
category: quantum
tags: [扭曲光子, qudit, 高维量子, OAM编码, 量子通信, 量子态层析, 本机PDF]
summary: 基于本机 PDF《Twisted photons: new quantum perspectives in high dimensions》（LSA 2018）整理：qubit 与 qudit 的差异、OAM 编码的实验进展与高维系统的关键难点。
credibility: high
source_type: local

sources:
  - title: Twisted photons: new quantum perspectives in high dimensions (DOI 10.1038/lsa.2017.146)
    url: https://doi.org/10.1038/lsa.2017.146
  - title: Orbital angular momentum of light (Wikipedia)
    url: https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
  - title: Quantum key distribution (Wikipedia)
    url: https://en.wikipedia.org/wiki/Quantum_key_distribution
  - title: Realising high-dimensional quantum entanglement with orbital angular momentum (arXiv 1305.7102)
    url: https://arxiv.org/abs/1305.7102
---

## 原理

本机 PDF《Twisted photons: new quantum perspectives in high dimensions》（Erhard, Fickler,
Krenn, Zeilinger；Light: Science & Applications 2018, 7:17146）的核心论点是：
**用 OAM 做"字母表"，每个光子可编码超过 1 bit**。

* **qubit vs qudit**：qubit 是二维（1 bit/光子）；qudit 是 $d$ 维，每光子
  $\log_2 d$ bit。OAM 的 $l$ 理论上无上限，故 $d$ 可做得很大（实验上 $d$ 从 4 到 >10）。
* **高维的优势**：
  * **更高信道容量**：每光子更多比特；
  * **更高安全性**：高维 QKD 可容忍更高误码率，且对"截获-重发"攻击更敏感；
  * **更强的违背 Bell 不等式**：高维纠缠违背量更大，对探测效率要求更低（"高维 Bell
    测试"可关闭探测漏洞的条件更宽松）；
  * **更抗噪**：在特定噪声模型下高维纠缠的部分信息存活更好。
* **实验手段**：用 SLM/超表面产生 $|\ell\rangle$ 叠加态；用模式投影或"多平面光转换"
  做高维测量；用符合计数做两光子高维态层析。
* **难点**（综述明确指出的挑战）：高维态的**产生、传输、探测**都更难；模式串扰随维度
  上升；自由空间传输受湍流影响；探测器效率与模式分辨率的权衡。

## 设计方法/流程

1. **选定维度**：$d=4$（两比特）是常见起点，$d$ 增大则串扰与测量复杂度上升。
2. **编码基**：取 $l\in\{-l_0,\dots,l_0\}$ 或"弱/强"混合基（测量互补性）。
3. **态制备**：SLM 加载叠加相位；用 OAM 分束器/模式分类器分离模式。
4. **传输**：自由空间（湍流）或多模光纤（模式耦合）；需要模式串扰矩阵。
5. **测量**：模式投影（SLM + 单模光纤）或高维 Bell 测量；做 $d^2$ 组投影的态层析。
6. **指标**：保真度、concurrence（或高维纠缠度量）、QKD 的密钥率与误码率。

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| 维度 $d$ | 4–10（实验常用）；更高有报道 | 受模式分辨限制 |
| 每光子信息 | $\log_2 d$ | $d$=4 → 2 bit |
| 模式串扰 | −10 至 −20 dB | 湍流/光纤耦合下变差 |
| 态层析投影数 | $d^2$（两光子 $d^4$） | 随维度激增 |
| 高维 QKD 误码容忍 | 高于 qubit 方案 | 与维度相关 |
| 单光子探测器 | APD/SNSPD | 效率直接决定保真度 |

**工程算例**：$d$=4 的 OAM qudit，每光子 2 bit；两光子态层析需要 $d^2\times d^2=256$
组投影（每组计数 $10^4$ 需 1 s 量级），总测量时间约 4 分钟 —— 可接受。但 $d$=8 时
投影数升到 4096 组，时间超过 1 小时，且模式串扰使高维密度矩阵难以正定；这是
"高维好用但难测"的定量体现。

## 常见问题

* **维度提高但容量不增**：串扰与探测效率抵消增益。
* **把 OAM 维度与偏振混用**：偏振是 2 维，可做"混合编码"，但需考虑耦合（矢量涡旋）。
* **态层析不完备**：投影基不全或未校准，导致密度矩阵不正定。
* **湍流下模式扩散**：需要自适应光学或 MIMO。
* **误码率估计偏乐观**：未计入探测器暗计数与后脉冲。

**实践清单**：

1. 先定维度与编码基，维度越高测量复杂度增长越快；
2. 用模式投影或模式分类器做测量，投影基要覆盖互补基；
3. 态层析前做系统校准，探测器效率与串扰要写进模型；
4. 传输链路要测串扰矩阵，不能假设模式始终正交；
5. 报告结果时同时给保真度与密钥率，只看其中一个容易误判优劣。

## 参考来源

1. 本机 PDF《Twisted photons: new quantum perspectives in high dimensions》, Erhard et al.,
   Light Sci. Appl. 7:17146 (2018) —
   `Erhard_2018_Twisted_photons.pdf`
   （本条目据其摘要与引言整理，未复制原文段落）
2. DOI: https://doi.org/10.1038/lsa.2017.146
3. Wikipedia, *Orbital angular momentum of light* — https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
4. *Realising high-dimensional quantum entanglement with orbital angular momentum*, arXiv:1305.7102 — https://arxiv.org/abs/1305.7102
