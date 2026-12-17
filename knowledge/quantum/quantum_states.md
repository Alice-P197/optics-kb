---
title: 量子光场与相干态：从 Fock 态到相空间表示
category: quantum
tags: [量子光学, 相干态, Fock态, 光子数, 相空间, Wigner函数, 泊松分布, 量子噪声]
summary: 建立量子光场的标准描述（Fock 态、相干态、压缩态），给出光子数分布、Wigner 函数与散粒噪声的量级，为后续纠缠/压缩内容打基础。
credibility: high
sources:
  - title: Quantum optics (Wikipedia)
    url: https://en.wikipedia.org/wiki/Quantum_optics
  - title: Coherent state (Wikipedia)
    url: https://en.wikipedia.org/wiki/Coherent_state
  - title: Fock state (Wikipedia)
    url: https://en.wikipedia.org/wiki/Fock_state
  - title: Wigner quasiprobability distribution (Wikipedia)
    url: https://en.wikipedia.org/wiki/Wigner_quasiprobability_distribution
---

## 原理

单模光场用湮灭/产生算符描述：

$$
[\hat a,\hat a^\dagger]=1,\qquad \hat H=\hbar\omega\left(\hat a^\dagger\hat a+\tfrac12\right)
$$

**Fock 态** $|n\rangle$（光子数确定）：

$$
\hat n|n\rangle=n|n\rangle,\qquad \hat a|n\rangle=\sqrt n\,|n-1\rangle,\qquad
\hat a^\dagger|n\rangle=\sqrt{n+1}\,|n+1\rangle
$$

$\langle n|\hat E|n\rangle=0$，但 $\langle \hat E^2\rangle\neq0$：**光子数态没有确定的相位**，
其 Wigner 函数是圆环（负值区体现非经典性）。

**相干态** $|\alpha\rangle$（最接近经典场的量子态）：

$$
|\alpha\rangle=e^{-|\alpha|^2/2}\sum_{n}\frac{\alpha^n}{\sqrt{n!}}|n\rangle,
\qquad \hat a|\alpha\rangle=\alpha|\alpha\rangle
$$

光子数服从**泊松分布**：

$$
P(n)=\frac{\bar n^n e^{-\bar n}}{n!},\qquad \bar n=|\alpha|^2,
\qquad \Delta n=\sqrt{\bar n}
$$

相位不确定度与光子数不确定度满足 $\Delta n\,\Delta\phi\gtrsim1/2$。

**散粒噪声极限**：相干态的光电流噪声 $\Delta i_{sn}=\sqrt{2eI\Delta f}$，是"标准量子极限"。
在此基础上的低于散粒噪声即"压缩"。

**相空间表示**：Wigner 函数 $W(x,p)$ 是准概率分布；相干态为高斯圆斑（$\Delta x=\Delta p=1/\sqrt2$
in shot-noise units），压缩态为椭圆（一个正交分量噪声 <1），Fock 态为圆环。

$$
W_{\alpha}(x,p)=\frac{1}{\pi}e^{-(x-x_0)^2-(p-p_0)^2}
$$

## 设计方法/流程

1. **明确态的类型**：实验需要哪种量子态（单光子、相干态、压缩态、纠缠态）。
2. **建立算符模型**：写出相互作用哈密顿量（如 $\hat H_I\propto\hat a^\dagger\hat b+\mathrm{h.c.}$），
   用 Heisenberg 方程或 Lindblad 方程演化。
3. **选探测**：直接探测（测光子数/强度噪声）、零差探测（测正交分量）、符合探测（测关联）。
4. **标定噪声基准**：用相干态/真空态标定散粒噪声电平，压缩/反聚束都以它为参照。
5. **考虑损耗**：损耗把量子态与真空混合（$\hat a\to\sqrt\eta\hat a+\sqrt{1-\eta}\hat v$），
   直接退化非经典性。

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| 平均光子数 $\bar n$ | 0.1–10（单光子级） | 量子光学实验常用 |
| 泊松涨落 | $\Delta n=\sqrt{\bar n}$ | $\bar n$=1 → 100% |
| 散粒噪声 | $\Delta i_{sn}=\sqrt{2eI\Delta f}$ | 相干态基准 |
| 压缩度 | 3–15 dB | 实验室纪录 >15 dB |
| 单光子探测效率 | APD 50%–70%；SNSPD 90%+ | 影响态保真度 |
| 二阶相干度 $g^{(2)}(0)$ | 相干态=1；单光子≈0；热光=2 | 态判据 |
| 损耗容忍 | 压缩度每 3 dB 损耗减半 | 对损耗极敏感 |

**工程算例**：平均光子数 $\bar n$=0.1 的弱相干光，单光子成分
$P(1)=\bar ne^{-\bar n}\approx9.0\%$，双光子 $P(2)\approx0.45\%$，真空
$P(0)\approx90.5\%$ —— 这就是"弱相干光冒充单光子源"时 $g^{(2)}(0)=1$ 的来源，
用它做 QKD 必须引入诱骗态（decoy state）才能安全。压缩态则没有这个问题，但每 3 dB
光路损耗就会让 6 dB 压缩退化为 3 dB。

## 常见问题

* **把"平均光子数小"当"单光子"**：$g^{(2)}(0)$ 才是判据，衰减激光（相干态）即使
  $\bar n\ll1$ 也满足 $g^{(2)}(0)=1$。
* **忽略损耗**：单光子/压缩态对损耗极敏感（分束器模型）。
* **探测器饱和/死时间**：高计数率下 APD 非线性，导致 $g^{(2)}$ 估计偏差。
* **零差探测相位未锁定**：相位漂移使测得正交分量混叠。
* **把 Wigner 负值当"一定能测到"**：需要高探测效率 + 低损耗才能重构。

**实践清单**：

1. 先明确实验需要什么态，不要用衰减激光冒充单光子源；
2. 用二阶相干度而不是平均光子数判断单光子性；
3. 标定散粒噪声基线，一切压缩与反聚束都以它为参照；
4. 逐项列出光路损耗，量子态对损耗极其敏感；
5. 探测器效率与暗计数要写进误差预算，不能只报理想值。

关于相空间表示还有一点实用价值：维格纳函数的负值区是"非经典性"的直接证据，但重构
它需要做层析，而层析对探测效率极其敏感。实验上常见的问题是重构出的维格纳函数
被平滑掉，负值消失，于是有人误以为态是经典的。正确做法是把探测效率代入重构模型
做损失修正，再判断是否仍有负值，而不是直接看原始数据。

## 参考来源

1. Wikipedia, *Quantum optics* — https://en.wikipedia.org/wiki/Quantum_optics
2. Wikipedia, *Coherent state* — https://en.wikipedia.org/wiki/Coherent_state
3. Wikipedia, *Fock state* — https://en.wikipedia.org/wiki/Fock_state
4. Wikipedia, *Wigner quasiprobability distribution* — https://en.wikipedia.org/wiki/Wigner_quasiprobability_distribution
