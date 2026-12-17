---
title: OAM 复用光通信：水下链路、串扰与均衡
category: vortex
tags: [OAM复用, 光通信, 空间复用, 水下通信, 串扰, 湍流, 均衡, 本机PDF]
summary: 基于本机 PDF《OAM-based SDM for high-capacity underwater optical communications》（Sci. Rep. 2016）整理：4 路 OAM 复用 40 Gbit/s 链路的系统构成、损伤来源排序与均衡方法。
credibility: high
source_type: local

sources:
  - title: Orbital Angular Momentum-based Space Division Multiplexing for High-capacity Underwater Optical Communications (DOI 10.1038/srep33306)
    url: https://doi.org/10.1038/srep33306
  - title: Orbital angular momentum of light (Wikipedia)
    url: https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
  - title: Large-scale integrated reconfigurable orbital angular momentum mode multiplexer (arXiv 2008.00680)
    url: https://arxiv.org/abs/2008.00680
---

## 原理

OAM 复用的基本假设是模式正交性：不同 $l$ 的信道互不干扰，

$$
\langle l_i|l_j\rangle=\delta_{ij}
$$

因此同一波长、同一偏振可并行传输 $N$ 路数据，容量近似线性增长。

本机 PDF《Orbital Angular Momentum-based Space Division Multiplexing for High-capacity
Underwater Optical Communications》（Ren 等，Scientific Reports 6:33306, 2016）给出了一个
完整的水下 OAM 链路：

* 用**单孔径**同时复用并传输 **4 路绿光 OAM 光束**，实现 **40 Gbit/s** 链路；
* 数据调制在 1064 nm 红外（10 Gbit/s/beam，因为红外调制器更快），再用**专门设计的
  超表面相位掩模**在 520 nm 绿光上"印"上 OAM；
* 对比 4 Gbit/s 链路时直接用绿光激光二极管调制（1 Gbit/s/beam）；
* 系统研究了**散射/浊度、水流、热梯度湍流**三类损伤：**热梯度造成的畸变最大，
  浊度造成的损耗最大**；
* 热梯度引起的**信道间串扰**可用**多信道均衡**（multi-channel equalisation）抑制。

**损伤机理**：
* 浊度：颗粒散射 → 能量衰减 + 模式扩散；
* 热梯度：折射率不均匀 → 相位畸变 → 模式间串扰（OAM 谱展宽）；
* 水流：动态扰动 → 时变串扰。

**均衡思路**：把信道看成 MIMO 系统 $\mathbf{y}=\mathbf{H}\mathbf{x}+\mathbf{n}$，用训练序列
估计 $\mathbf{H}$ 后做迫零/MMSE 均衡，可显著降低串扰。

## 设计方法/流程

1. **链路预算**：光源功率、水下衰减（浊度决定，清澈海水 ~0.05 /m，浑浊 ~1 /m）、
   接收孔径与探测器灵敏度。
2. **模式选择**：$l$ 间隔足够大（如 $\Delta l\ge2$）以降低串扰；避免 $l=\pm$ 对称对
   （易受共轭串扰）。
3. **复用/解复用**：超表面或 SLM 产生多路 OAM；接收端用逆相位 + 单模光纤耦合。
4. **信道估计与均衡**：发送训练序列，估计串扰矩阵，做 MIMO 均衡。
5. **自适应光学**（可选）：用波前传感器 + 变形镜补偿热梯度畸变。
6. **性能评估**：误码率 vs 距离/浊度/温差；串扰矩阵 $C_{ij}$ 的 dB 值。

## 关键参数与量级

| 参数 | 典型值 | 说明 |
|---|---|---|
| 复用路数 | 4（本 PDF） | 受孔径与串扰限制 |
| 单路速率 | 1–10 Gbit/s | 与调制方式/波长相关 |
| 总容量 | 40 Gbit/s（4×10） | 单孔径 |
| 波长 | 520 nm（绿，水下低损耗）/1064 nm | 绿光在水中的窗口 |
| 水下衰减 | 0.05–1 /m（浊度决定） | 决定传输距离（数米–数十米） |
| 串扰 | −10 至 −20 dB | 热湍流下恶化 |
| 均衡增益 | 数 dB | 多信道均衡 |

**工程算例**：4 路 OAM（$l$=+3、+5、+7、+9，间隔 2）在 10 m 水下链路，清澈海水衰减
0.05 /m → 透过率 $e^{-0.5}=61\%$；若浊度升到 0.5 /m，10 m 只剩 0.7%，链路直接断。
热梯度造成的串扰若为 −15 dB（3%），不做均衡时 4 路复用相当于每路 3 个干扰源，
误码率抬升约一个量级；MMSE 均衡可把串扰压到 −25 dB 以下，这也是论文强调
"多信道均衡"的原因。

## 常见问题

* **误以为 OAM 复用"天然无串扰"**：实际湍流/散射会破坏正交性，必须有均衡。
* **忽略绿光调制瓶颈**：绿光直接调制速率低，故采用"红外调制 + 绿光 OAM 印刻"方案。
* **只用强度测量**：OAM 解复用必须做相位/模式投影，强度相机无法分辨 $l$。
* **水下对准困难**：窄视场 + 水流扰动，需要跟踪与自适应。
* **$l$ 相近模式串扰大**：模式间隔要足够。

**适用边界**：OAM 复用适合"短距离、强视距、弱湍流"的场景（数据中心、水下、星地
下行）。长距离大气链路中湍流导致模式串扰随距离快速上升，容量增益可能被均衡开销
抵销；多模光纤中 OAM 模式与线偏振模耦合，需要用少模光纤设计（环芯光纤）抑制。
文献里"40 Gbit/s"是**单孔径 + 短距离 + 实验室条件**的结果，工程化要按链路预算
重新评估，不能直接外推。

## 参考来源

1. 本机 PDF《Orbital Angular Momentum-based Space Division Multiplexing for High-capacity
   Underwater Optical Communications》, Ren et al., Sci. Rep. 6:33306 (2016) —
   `Ren_2016_OAM_underwater_communications.pdf`
   （本条目据其摘要与系统描述整理，未复制原文段落）
2. DOI: https://doi.org/10.1038/srep33306
3. Wikipedia, *Orbital angular momentum of light* — https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
4. *Large-scale integrated reconfigurable orbital angular momentum mode multiplexer*, arXiv:2008.00680 — https://arxiv.org/abs/2008.00680
