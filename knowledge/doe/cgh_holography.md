---
title: 计算全息（CGH）：从干涉记录到数值生成
category: doe
tags: [计算全息, CGH, 全息图, 载频, 零级抑制, 相位全息, 三维显示]
summary: 梳理计算全息与传统光学全息的异同，给出载频、零级/共轭像分离、相位编码与三维 CGH 的关键公式与工程做法。
credibility: high
sources:
  - title: Computer-generated holography (Wikipedia)
    url: https://en.wikipedia.org/wiki/Computer-generated_holography
  - title: Holography (Wikipedia)
    url: https://en.wikipedia.org/wiki/Holography
  - title: Phase retrieval (Wikipedia)
    url: https://en.wikipedia.org/wiki/Phase_retrieval
---

## 原理

光学全息记录的是物光与参考光的干涉条纹：

$$
I(x,y)=|O|^2+|R|^2+O R^{*}+O^{*}R
$$

后两项分别对应**原始像**与**共轭像**，线性载频 $R=e^{i2\pi f_c x}$ 把两者在空间频率上分开。

**计算全息（CGH）**不记录真实干涉，而是数值合成复场并编码成可显示的透过率/相位：

* 目标复场 $U_t=|A_t|e^{i\varphi_t}$（由 GS 或解析式给出）；
* 编码方式：**相位全息** $t=e^{i\varphi_t}$（效率最高，需相位型 SLM/DOE）；
  **二值振幅全息** $t=\frac12[1+\cos(\varphi_t+2\pi f_c x)]$（可用 DMD/打印）；
  **Lee 编码**用 4 个像素表示一个复振幅（幅度 + 相位）。
* 再现：用参考光照明 $t$，在傅里叶面/像面得到 $U_t$ 及其共轭、零级。

**零级抑制**是 CGH 的核心工程问题。振幅型编码的零级来自直流分量 $|O|^2+|R|^2$，
可在编码时减去均值（"零级消除"）或用离轴载频把像搬离光轴。相位型 CGH 的零级来自
相位量化误差与像素填充，可用载频或双相位编码抑制。

**三维 CGH** 用层析法：把三维场景切成 $M$ 个深度层，每层做一次菲涅尔传播后叠加相位，

$$
\varphi_{total}=\arg\left[\sum_{m=1}^{M}\mathcal{P}_{z_m}\{A_m e^{i\varphi_m}\}\right]
$$

再对 $\varphi_{total}$ 做 GS/优化迭代以补偿层间串扰。

## 设计方法/流程

1. **确定编码类型**：相位型（效率优先）或振幅型（器件限制/可打印）。
2. **加载频**：选择 $f_c$ 使一级像与零级、共轭像在空间上分离；$f_c$ 由像素间距与
   再现距离决定，常用 1/4–1/2 Nyquist。
3. **零级与共轭像处理**：减去直流、使用单边带（SSB）编码、或用相位型器件配合载频。
4. **迭代优化**：对目标振幅做 GS，迭代中加入"编码模型"（量化、非线性响应）。
5. **数值再现验证**：用同一传播算子算再现面强度，检查串扰（目标区外能量比）。
6. **输出**：位图/相位图（SLM）、GDS（DOE）、或打印全息（振幅型）。

## 关键参数与量级

| 参数 | 典型值 | 说明 |
|---|---|---|
| 像素间距 | 3–10 µm（SLM/DMD） | 决定最大衍射角 $\theta_{max}=\lambda/(2p)$ |
| 载频 | 0.1–0.4 /pixel | 与像素间距、再现距离匹配 |
| 相位台阶 | 8–256 | 8 bit 时量化误差可忽略 |
| 再现距离 | 0.1–1 m（显示） | 菲涅尔区 |
| 零级抑制比 | 20–40 dB | 载频 + 直流消除 |
| 三维层数 | 10–100 | 层间距需 > 景深避免串扰 |

**工程算例**：SLM 像素间距 $p=8$ µm、λ=532 nm，最大衍射角
$\theta_{max}=\arcsin(\lambda/2p)\approx1.9°$，在 0.5 m 处一级像最远只能到 16 mm；
若载频取 $f_c=1/(4p)$，零级与一级在再现面上分开约 8 mm，足以放 0.5 mm 级的目标图样。
这组数字说明：CGH 的视场由像素间距与再现距离共同锁死，换更大的靶面只能缩短距离或
提高分辨率。

## 常见问题

* **再现像被零级淹没**：未加载频或未做直流消除；振幅型全息必须处理。
* **共轭像重叠**：载频过大导致一级与共轭像折叠（混叠），需满足 $f_c<1/(2p)$ 且
  与像带宽配合。
* **视场太小**：像素间距大 → 最大衍射角小；用更高分辨率器件或缩短再现距离。
* **散斑/噪声**：随机相位初值 + 相干照明，多帧平均或部分相干可缓解。
* **三维串扰**：层数过多、层间距小于系统景深，导致不同层互相成像。

**适用边界**：CGH 的保真度受三个硬约束。其一是**像素化**：SLM/DMD 的有限像素间距把
最大衍射角锁在 $\arcsin(\lambda/2p)$，视场无法靠算法突破。其二是**相位量化**：8 bit
以下量化误差会形成共轭噪声，通常需要"量化感知迭代"。其三是**空间相干性**：CGH 假设
完全相干照明，用 LED/部分相干光时条纹对比度下降、再现像模糊；此时应改用部分相干
全息或计算成像的反卷积方案。

## 参考来源

1. Wikipedia, *Computer-generated holography* — https://en.wikipedia.org/wiki/Computer-generated_holography
2. Wikipedia, *Holography* — https://en.wikipedia.org/wiki/Holography
3. Wikipedia, *Phase retrieval* — https://en.wikipedia.org/wiki/Phase_retrieval
4. *Optimized holographic optical traps*（GS 类迭代在 CGH 中的经典应用，arXiv:cond-mat/0504203） — https://arxiv.org/abs/cond-mat/0504203
