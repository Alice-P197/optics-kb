---
title: 单光子探测与噪声：从 APD 到 SNSPD 的系统预算
category: quantum
tags: [单光子探测, APD, SNSPD, 暗计数, 后脉冲, 探测效率, 时间抖动, 噪声预算]
summary: 对比 APD 与 SNSPD 的关键指标（效率、暗计数、抖动、死时间），给出量子光学实验的链路预算与误码/保真度影响估算。
credibility: high
sources:
  - title: Photon antibunching (Wikipedia)
    url: https://en.wikipedia.org/wiki/Photon_antibunching
  - title: Quantum key distribution (Wikipedia)
    url: https://en.wikipedia.org/wiki/Quantum_key_distribution
  - title: Hanbury Brown and Twiss effect (Wikipedia)
    url: https://en.wikipedia.org/wiki/Hanbury_Brown_and_Twiss_effect
---

## 原理

单光子探测把"光子到达"转成电脉冲。核心指标：

* **探测效率（PDE）** $\eta$：光子→脉冲的概率；
* **暗计数（DCR）**：无光时的计数率（热/隧穿）；
* **时间抖动（jitter）**：到达时间测量不确定度；
* **死时间（dead time）**：一次探测后无法响应的时长；
* **后脉冲（afterpulsing）**：雪崩后载流子释放造成的虚假计数。

**系统效率预算**：

$$
\eta_{total}=\eta_{source}\cdot\eta_{optics}\cdot\eta_{fiber}\cdot\eta_{detector}
$$

**误码率与信噪**：对 QKD/纠缠分发，误码率

$$
\mathrm{QBER}\approx\frac{p_{dark}+p_{misalign}}{p_{signal}+p_{dark}}
$$

暗计数相当于"错误事件"，直接抬高误码率；因此 DCR/PDE 之比是关键品质因子。

**二阶相干度**测量：

$$
g^{(2)}(\tau)=\frac{\langle \hat n(t)\hat n(t+\tau)\rangle}{\langle\hat n\rangle^2}
$$

用 HBT 装置（分束器 + 两个探测器 + 符合）测；单光子源要求 $g^{(2)}(0)<0.5$。

## 设计方法/流程

1. **选探测器**：可见/近红外小规模 → Si-APD（便宜、效率 50%–70%）；通信波段/高效率 →
   InGaAs APD（效率 10%–30%，需门控）或 SNSPD（效率 >90%，需低温）。
2. **算链路预算**：从源亮度、光学损耗、光纤耦合、探测器效率算符合/计数率。
3. **控暗计数**：制冷（APD 热电制冷；SNSPD 液氦/闭循环）、缩小探测面积、门控。
4. **时间同步**：用 jitter 决定符合窗（通常 2–5× jitter）。
5. **校准**：用衰减激光 + 标准功率计标定 PDE；用暗计数测 DCR；用脉冲激光测 jitter。
6. **安全阈值**：确保 DCR 引起的误码在可接受范围（QKD 通常要求 QBER < 11%）。

## 关键参数与量级

| 探测器 | 波段 | PDE | DCR | Jitter | 工作温度 |
|---|---|---|---|---|---|
| Si-APD | 400–1000 nm | 50%–70% | 10–1000 Hz | 300–600 ps | −20 °C（TE） |
| InGaAs APD | 900–1700 nm | 10%–30% | 1–10 kHz | 100–300 ps | −40 °C，门控 |
| SNSPD | 400–2000 nm | 80%–95% | <100 Hz | 20–100 ps | 2–4 K |
| PMT | 200–900 nm | 10%–30% | 低 | ns | 室温 |

| 系统指标 | 典型值 |
|---|---|
| 符合窗 | 0.5–2 ns |
| 单光子源 $g^{(2)}(0)$ | <0.1（好） |
| QKD QBER 阈值 | ~11%（BB84） |
| 死时间 | 50 ns（APD）– 数十 ns（SNSPD） |

**工程算例**：光源每秒产生 $10^6$ 对光子，收集效率 30%，SNSPD 效率 90%、暗计数 50 Hz，
则单路计数 $2.7\times10^5$ /s；符合窗 1 ns 时偶然符合率
$R_{acc}=R_1R_2\Delta t\approx2.7\times10^5\times2.7\times10^5\times10^{-9}\approx73$ /s，
是真实符合（约 $2.7\times10^5\times0.9$）的 0.03%，可忽略。但若把符合窗放宽到 100 ns
（例如用 jitter 大的 APD），偶然符合升到 7300 /s，占比 3% —— 直接体现在 $g^{(2)}$
与纠缠可见度上，所以"符合窗 ≈ 2–3 倍 jitter"是硬规则。

## 常见问题

* **死时间导致计数非线性**：高计数率下需做死时间修正 $R_{true}=R/(1-R\tau_d)$。
* **后脉冲抬高 $g^{(2)}$**：降低偏压/门控或用 SNSPD。
* **把暗计数当信号**：符合测量中暗计数产生偶然符合，$R_{acc}\propto R_1R_2\Delta t$。
* **jitter 与符合窗不匹配**：窗太窄丢失真符合，太宽引入偶然符合。
* **SNSPD 饱和**：高计数率下效率下降，需注意光源亮度。

**实践清单**：

1. 先按源亮度与光学效率做链路预算，算出预期计数率再选探测器；
2. 暗计数与探测效率之比决定误码率下限，通信波段优先选超导纳米线探测器；
3. 符合窗按时间抖动的两到三倍设置，太窄丢真符合，太宽引入偶然符合；
4. 高计数率下必须做死时间修正，否则测得的二阶相干度会偏高；
5. 后脉冲明显的探测器要降低偏压或改门控模式，否则单光子纯度评估会失真。

需要强调的是，暗计数并不是恒定的：它随温度上升、偏压升高而增加，还会被环境光、
光纤荧光与探测器自身的后脉冲污染。长时间实验中应当定期重测暗计数，并把它与信号
计数分开记录。判断数据可不可信，最简单的方法是看"无光时的背景计数率是否稳定"，
如果背景在漂移，那么后面所有关于纯度的结论都值得怀疑。

## 参考来源

1. Wikipedia, *Photon antibunching* — https://en.wikipedia.org/wiki/Photon_antibunching
2. Wikipedia, *Quantum key distribution* — https://en.wikipedia.org/wiki/Quantum_key_distribution
3. Wikipedia, *Hanbury Brown and Twiss effect* — https://en.wikipedia.org/wiki/Hanbury_Brown_and_Twiss_effect
4. Wikipedia, *Spontaneous parametric down-conversion*（光子源侧） — https://en.wikipedia.org/wiki/Spontaneous_parametric_down-conversion
