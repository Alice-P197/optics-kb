---
title: Gerchberg–Saxton 相位恢复算法：从迭代投影到 DOE 相位图
category: doe
tags: [GS算法, 相位恢复, 交替投影, DOE设计, 衍射光学, 计算全息, 收敛性]
summary: 系统讲解 Gerchberg–Saxton 交替投影迭代的数学结构、收敛机理、加速与改进方案，以及在 DOE/计算全息相位图设计中的工程落地细节。
credibility: high
sources:
  - title: Gerchberg–Saxton algorithm (Wikipedia)
    url: https://en.wikipedia.org/wiki/Gerchberg%E2%80%93Saxton_algorithm
  - title: Phase retrieval (Wikipedia)
    url: https://en.wikipedia.org/wiki/Phase_retrieval
  - title: Benchmarking the Gerchberg-Saxton Algorithm (arXiv 2005.08623)
    url: https://arxiv.org/abs/2005.08623
  - title: Alternating projections with applications to Gerchberg-Saxton error reduction (arXiv 2104.02161)
    url: https://arxiv.org/abs/2104.02161
---

## 原理

Gerchberg–Saxton（GS）算法解决的是"已知两个平面上的强度、求相位"的相位恢复问题。设
输入面（SLM/DOE 面）振幅约束为 $|A_0|$，输出面（靶面）振幅约束为 $|A_t|$，两者由传播
算子 $P$（FFT 或角谱）联系：

$$
U_1 = \mathcal{P}\{U_0\},\qquad U_0 = |A_0|e^{i\varphi}
$$

一次迭代包含四次操作：

$$
\begin{aligned}
U_1 &= \mathcal{P}\{U_0\} \\
U_1' &= |A_t|\,e^{i\arg U_1} \\
U_0' &= \mathcal{P}^{-1}\{U_1'\} \\
\varphi &\leftarrow \arg U_0'
\end{aligned}
$$

从几何角度看，GS 是**交替投影**（alternating projection）：$|A_0|$ 与 $|A_t|$ 分别定义了两个
约束集合，每一步都用"最近点投影"把当前点投到其中一个集合上。POCS（凸集投影）理论给出：
当两个集合都是凸的时，交替投影收敛到交集；但"固定振幅"约束集合**不是凸集**，因此 GS
只保证误差单调不增，收敛到局部极小，可能出现停滞（stagnation）与孪生像（conjugate image）。

误差度量为归一化均方误差：

$$
\eta = \frac{\sum \left(|U_1| - |A_t|\right)^2}{\sum |A_t|^2}
$$

实际使用的两个关键变体：

* **加权 GS（GSW）**：对靶面不同区域乘权重 $w(x,y)$，优先保证关键区域（如光斑均匀区、
  边缘锐度）：$U_1' = |A_t|e^{i\arg U_1}$ 改为带权重的混合；
* **增益反馈 GS**：把输出面的相位误差按增益 $g$ 反馈回输入面，
  $\varphi \leftarrow \arg U_0' + g\cdot \mathrm{wrap}(\arg U_1 - \arg U_1^{\text{prev}})$，
  $g\approx 0.3\sim0.7$ 时能明显跳出停滞。

![GS 迭代流程](../_assets/fig_gs_flow.png)

## 设计方法/流程

1. **明确物理约束**：写清输入面照明（高斯/平顶/多模）、靶面尺寸与采样、传播距离与波长。
   传播算子必须与真实光路一致（FFT 型对应无穷远傅里叶面，角谱型对应有限距离）。
2. **设置采样**：FFT 型满足 $d_{out} = \lambda f/(N d_{in})$；窗口要容纳整个靶面且留边，
   否则循环卷积会把能量绕回。
3. **初相位**：随机相位（多次 restart 取最优）通常优于零相位；对轴对称靶面可用涡旋相位
   $\exp(il\varphi)$ 作初值以打破对称、加速收敛。
4. **迭代与监控**：每轮记录 $\eta$，绘制收敛曲线；典型 20–60 轮进入平台区，继续迭代收益
   递减（这也是深度学习相位生成被引入的原因）。
5. **量化**：把连续相位量化到 $N$ 台阶（$N=2^q$），台阶数越多效率越高，$N=8$ 时理论效率
   $\mathrm{sinc}^2(\pi/8)\approx 95\%$，$N=16$ 约 98.7%。
6. **验证**：用同一传播算子重建靶面，检查均匀性 $U=(I_{max}-I_{min})/(I_{max}+I_{min})$
   与衍射效率；再换算成面形深度 $h = \lambda\varphi/[2\pi(n-1)]$。

![GS 收敛曲线与中心行剖面](../_assets/fig_gs_convergence.png)

![GS 迭代收敛动图](../_assets/gif_gs_iteration.gif)

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| 迭代次数 | 20–100 | 40 轮后 $\eta$ 通常只降 1%–3% |
| 收敛后 $\eta$ | 0.02–0.15 | 取决于靶面复杂度与自由度 |
| 相位台阶数 | 2 / 4 / 8 / 16 | 效率 40.5% / 81.1% / 95.0% / 98.7% |
| 计算规模 | 512²–2048² | 单次 FFT 在 CPU 上 10–100 ms 量级 |
| 均匀性 $U$ | 0.05–0.3 | 多模整形要求 <0.1 需加权 GS |
| 台阶深度 | $\lambda/(n-1)$ 的 1/N | 熔石英 @532 nm 全程约 1.16 µm |

代码参考：`code/gs_phase_retrieval.py`（含 FFT 型 GS、增益反馈版、相位量化与自检）。

## 常见问题

* **孪生像/共轭像**：靶面实振幅导致正负一级对称，可用载频（给靶面加线性相位斜坡）把
  目标移到一级衍射位置来分离。
* **停滞不降**：改用加权 GS、加入增益反馈、换初相位或 restart；根本原因是交替投影在
  非凸集合上会卡在局部极小。
* **边缘发暗/能量外溢**：靶面超出窗口或采样不足，检查 $d_{out}$ 与窗口尺寸。
* **量化后性能骤降**：量化误差等效为随机相位噪声，8 台阶以下下降明显，可在量化后再做
  几轮"量化感知"迭代（每次迭代都把相位量化回去）。
* **实际效率远低于仿真**：忽略了口径渐晕、加工侧壁角、抗反射镀膜与零级漏光。

## 参考来源

1. Wikipedia, *Gerchberg–Saxton algorithm* — https://en.wikipedia.org/wiki/Gerchberg%E2%80%93Saxton_algorithm
2. Wikipedia, *Phase retrieval* — https://en.wikipedia.org/wiki/Phase_retrieval
3. *Benchmarking the Gerchberg-Saxton Algorithm*, arXiv:2005.08623 — https://arxiv.org/abs/2005.08623
4. *Alternating projections with applications to Gerchberg-Saxton error reduction*, arXiv:2104.02161 — https://arxiv.org/abs/2104.02161

> 说明：正文为原创综述；收敛数据由本仓库 `code/gs_phase_retrieval.py` 在 128×128 环形
> 靶面上实跑得到（$\eta$ 从 1.35 降到 0.085，重建相关系数 0.977，8 台阶量化后 0.963）。
