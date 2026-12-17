---
title: 压缩光：正交分量压缩、探测与 10 dB 里程碑
category: quantum
tags: [压缩光, 压缩态, 正交分量, 散粒噪声, 零差探测, 参量放大, 引力波探测]
summary: 讲清压缩态的物理内涵（一个正交分量噪声低于真空）、产生方式与探测方法，并给出与散粒噪声极限、引力波探测器应用的定量联系。
credibility: high
sources:
  - title: Squeezed coherent state (Wikipedia)
    url: https://en.wikipedia.org/wiki/Squeezed_coherent_state
  - title: Observation of squeezed light with 10dB quantum noise reduction (arXiv 0706.1431)
    url: https://arxiv.org/abs/0706.1431
  - title: Quantum vacuum state (Wikipedia)
    url: https://en.wikipedia.org/wiki/Quantum_vacuum_state
  - title: RP Photonics, Parametric Amplification
    url: https://www.rp-photonics.com/parametric_amplification.html
---

## 原理

压缩态由一个**压缩算符**作用在真空/相干态上得到：

$$
\hat S(\xi)=\exp\left[\frac12\left(\xi^*\hat a^2-\xi\hat a^{\dagger2}\right)\right],
\qquad \xi=re^{i\theta}
$$

正交分量 $\hat X_1=(\hat a+\hat a^\dagger)/2$、$\hat X_2=(\hat a-\hat a^\dagger)/(2i)$ 的方差变为

$$
\mathrm{Var}(\hat X_1)=\frac14e^{-2r},\qquad
\mathrm{Var}(\hat X_2)=\frac14e^{2r}
$$

即一个分量被压缩（噪声低于真空的 1/4），另一个被放大，乘积保持最小不确定度
$\mathrm{Var}(\hat X_1)\mathrm{Var}(\hat X_2)=1/16$（海森堡极限）。

**压缩度（dB）**：

$$
\text{squeezing (dB)}=10\log_{10}\frac{\mathrm{Var}_{squeezed}}{\mathrm{Var}_{vacuum}}=-10\log_{10}e^{2r}\cdot\frac{1}{?}
$$

工程上用相对散粒噪声的 dB 表示：$r=1$ 约对应 −8.7 dB（理想无损）。

**产生**：光学参量放大（OPA，$\chi^{(2)}$ 晶体 + 泵浦）或四波混频（$\chi^{(3)}$，光纤/原子）。
OPA 的哈密顿量 $\hat H\propto i\hbar(\eta^*\hat a^2-\eta\hat a^{\dagger2})$ 直接把真空压缩。

**探测**：平衡零差探测（balanced homodyne）—— 信号与强本地振荡（LO）在 50:50 分束器
混合后相减，光电流正比于选定正交分量；扫描 LO 相位得到噪声椭圆。

**应用**：引力波探测器（LIGO 注入压缩真空降低高频散粒噪声，已常规运行）、
量子计量、连续变量量子信息。

## 设计方法/流程

1. **选产生方式**：OPA（PPLN/PPKTP，需泵浦与相位锁定）或光纤四波混频（易集成）。
2. **相位锁定**：泵浦与信号相对相位必须稳定（<$\lambda/100$），否则压缩退化。
3. **探测**：平衡零差，LO 功率远大于信号（否则电子噪声主导）；共模抑制比 >60 dB。
4. **校准散粒噪声**：挡住信号（只用真空）测散粒噪声基线。
5. **扫相位**：LO 相位扫描，得到噪声随相位的正弦变化，最大/最小即压缩/反压缩。
6. **扣损修正**：测总效率 $\eta$（含探测效率与光路损耗），把测得的压缩修正到源处。

## 关键参数与量级

| 参数 | 典型值 | 说明 |
|---|---|---|
| 压缩度 | 3–10 dB（常规）；>15 dB 纪录 | 1064 nm 10 dB 里程碑（2007） |
| 波长 | 1064 nm（LIGO）/1550 nm（通信） | 与探测器匹配 |
| LO 功率 | 1–10 mW | 需高于电子噪声 |
| 共模抑制 | >60 dB | 平衡探测的关键 |
| 相位稳定 | <10 mrad | 否则压缩被"旋转"掉 |
| 总效率 | 80%–95%（优化） | 每 3 dB 损耗使压缩减半 |
| 带宽 | MHz–百 MHz | OPA 腔带宽 |

**工程算例**：OPA 产生 6 dB 压缩，光路与探测总效率 85%，则实测压缩为
$V_{meas}=0.85\times10^{-0.6}+0.15\approx0.36$（约 −4.4 dB）—— 损失 1.6 dB。
若总效率只有 60%，实测只剩约 −2.9 dB。所以压缩实验里"提高效率"比"提高泵浦"更划算：
每 3 dB 损耗直接吃掉约 3 dB 压缩。

## 常见问题

* **测不到压缩**：相位未锁定、LO 模式不匹配、共模抑制不足、损耗过大。
* **压缩度低于预期**：把总效率代入 $\eta$ 修正：$V_{meas}=\eta V_{sq}+(1-\eta)V_{vac}$。
* **低频噪声抬升**：激光技术噪声、机械振动、电子噪声。
* **模式匹配差**：信号与 LO 波前/偏振不匹配，等效为损耗。
* **误用 dB 定义**：注意是功率比还是方差比，−3 dB 对应方差减半。

**实践清单**：

1. 先做平衡零差探测的共模抑制调试，抑制比不够时测不到压缩；
2. 锁定本地振荡与泵浦的相对相位，相位漂移会把压缩旋转成反压缩；
3. 逐项测量光路效率并换算到源处，否则报出的压缩度会虚高；
4. 低频段优先排查技术噪声，高频段才由散粒噪声主导；
5. 模式匹配要好，波前或偏振不匹配等效为额外损耗。

还有一个经常被忽略的点：压缩态的测量对本地振荡功率很敏感。功率太低时电子噪声占
主导，测不出压缩；功率太高时探测器饱和或引入额外相位噪声。通常的做法是扫描本地
振荡功率，找到"散粒噪声基线开始平台化"的区间再正式测量。这个平台区间往往只有一个
数量级宽，需要耐心找。

## 参考来源

1. Wikipedia, *Squeezed coherent state* — https://en.wikipedia.org/wiki/Squeezed_coherent_state
2. *Observation of squeezed light with 10dB quantum noise reduction*, arXiv:0706.1431 — https://arxiv.org/abs/0706.1431
3. Wikipedia, *Quantum vacuum state* — https://en.wikipedia.org/wiki/Quantum_vacuum_state
4. RP Photonics, *Parametric Amplification* — https://www.rp-photonics.com/parametric_amplification.html
