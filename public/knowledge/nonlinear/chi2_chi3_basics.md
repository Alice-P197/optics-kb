---
title: 非线性光学基础：χ⁽²⁾/χ⁽³⁾ 极化率与典型效应
category: nonlinear
tags: [非线性光学, 极化率, chi2, chi3, 倍频, 克尔效应, 参量过程, 相位匹配]
summary: 从非线性极化展开出发，给出 χ⁽²⁾/χ⁽³⁾ 的物理来源、二阶与三阶效应的分类，以及各效应的量级与典型应用。
credibility: high
sources:
  - title: Nonlinear optics (Wikipedia)
    url: https://en.wikipedia.org/wiki/Nonlinear_optics
  - title: Second-harmonic generation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Second-harmonic_generation
  - title: Kerr effect (Wikipedia)
    url: https://en.wikipedia.org/wiki/Kerr_effect
  - title: RP Photonics, Nonlinear Optics
    url: https://www.rp-photonics.com/nonlinear_optics.html
---

## 原理

介质极化强度对光场的响应在强场下不再线性，展开：

$$
P_i=\varepsilon_0\left[\chi^{(1)}_{ij}E_j+\chi^{(2)}_{ijk}E_jE_k+\chi^{(3)}_{ijkl}E_jE_kE_l+\cdots\right]
$$

**对称性选择定则**：$\chi^{(2)}$ 只在**非中心对称**介质中非零（晶体、表面、界面）。
液体、气体、非晶固体 $\chi^{(2)}=0$（但界面处因对称性破缺而有单分子层贡献，这是
表面 SHG 的来源）。$\chi^{(3)}$ 对所有介质都存在。

**二阶效应（$\chi^{(2)}$）**：
* 二次谐波产生（SHG）：$\omega+\omega\to2\omega$
* 和频/差频（SFG/DFG）：$\omega_1\pm\omega_2$
* 光参量放大/振荡（OPA/OPO）：$\omega_p\to\omega_s+\omega_i$
* 自发参量下转换（SPDC）：量子真空种子
* 线性电光效应（Pockels）

**三阶效应（$\chi^{(3)}$）**：
* 三次谐波（THG）、四波混频（FWM）
* 克尔效应：$n=n_0+n_2I$，$n_2=\frac{3}{4n_0^2\varepsilon_0c}\chi^{(3)}$
* 自相位调制（SPM）、交叉相位调制（XPM）、自聚焦
* 双光子吸收（TPA）、受激拉曼/布里渊散射

**能量与动量守恒**（参量过程）：

$$
\omega_3=\omega_1+\omega_2,\qquad \mathbf{k}_3=\mathbf{k}_1+\mathbf{k}_2
$$

后者即**相位匹配**，决定效率。二阶过程在量子图像下是"一个泵浦光子分裂成两个"或
"两个光子合成一个"，因此可用来产生压缩态与纠缠光子对。

## 设计方法/流程

1. **判断介质对称性**：需要 $\chi^{(2)}$ 就用非中心对称晶体（BBO、KDP、KTP、LiNbO₃、
   GaAs）或界面/超晶格结构。
2. **选过程**：倍频（SHG）→ 选 $d_{eff}$ 大的晶体 + 相位匹配；参量放大 → OPO/OPA；
   超快非线性 → $\chi^{(3)}$（光纤、气体、固体）。
3. **算相位匹配**：角度匹配（双折射）或 QPM（周期极化）；见相关条目。
4. **算效率**：小信号 $\eta\propto d_{eff}^2L^2I$，大信号考虑耗尽；走离角与带宽决定
   有效长度。
5. **实验条件**：脉冲激光（峰值功率高，非线性效率 $\propto I$）、温控（晶体温度改变
   折射率）、偏振控制。

## 关键参数与量级

| 效应 | 系数典型值 | 备注 |
|---|---|---|
| $\chi^{(2)}$（BBO, $d_{22}$） | ~2.2 pm/V | 紫外–可见 |
| $\chi^{(2)}$（PPLN, $d_{33}$） | ~27 pm/V（$d_{eff}$ ~14–17） | 通信/中红外 |
| $\chi^{(2)}$（KDP） | ~0.3 pm/V | 大口径、高损伤阈值 |
| $\chi^{(3)}$（熔石英 $n_2$） | $2.6\times10^{-20}$ m²/W | 光纤非线性 |
| $\chi^{(3)}$（CS₂） | $1.2\times10^{-18}$ m²/W | 高非线性液体 |
| 脉冲峰值功率 | kW–GW | 达到可观效率所需 |
| 典型转换效率 | 10%–60%（SHG，优化后） | 受相位匹配与走离限制 |

代码参考：`code/nonlinear_shg.py`（SHG 小信号/耗尽解与 $\mathrm{sinc}^2$ 自检）。

**工程算例**：1064 nm、10 ns、10 mJ 脉冲聚焦到 1 mm²（峰值功率密度
$10\ \mathrm{MW/cm^2}$ 量级），在 10 mm KTP 中倍频：$d_{eff}\approx3.2$ pm/V，
小信号效率约 $\eta\propto d^2L^2I$ 给出百分之几十量级，实际受走离与耗尽限制。
同样的峰值功率换成连续光（1 W 聚焦到 1 mm² → $0.1\ \mathrm{kW/cm^2}$），
效率低 5 个数量级 —— 这就是"非线性实验几乎都用脉冲激光"的定量原因。

## 常见问题

* **在玻璃/液体里找 SHG**：中心对称介质 $\chi^{(2)}=0$，只可能来自界面或电场诱导。
* **效率随长度不增反降**：相位失配导致 $\mathrm{sinc}^2$ 振荡，超过相干长度后能量回流。
* **算效率时忽略走离**：双折射走离使泵浦与谐波空间分离，有效长度降到孔径/走离角。
* **用连续光做 SHG**：效率 $\propto I$，连续光峰值功率低，通常需要腔内或波导增强。
* **混淆 $d$ 与 $\chi^{(2)}$**：$d_{ijk}=\chi^{(2)}_{ijk}/2$（约定依文献），比较数值时注意。

**适用边界**：本节公式基于"慢变振幅 + 平面波 + 无耗尽"的简化。实际工程中三种偏差
最常见：强聚焦时横向分布不可忽略，需用 Boyd–Kleinman 聚焦修正；超短脉冲时群速度
失配限制有效长度，效率不再随 $L^2$ 增长；高转换效率时泵浦耗尽，必须解耦合波方程。
此外，$\chi^{(2)}$ 的对称性选择定则严格成立，但"表面/界面 SHG"在中心对称介质中
依然存在，做薄膜表征时容易被误判为体效应。

## 参考来源

1. Wikipedia, *Nonlinear optics* — https://en.wikipedia.org/wiki/Nonlinear_optics
2. Wikipedia, *Second-harmonic generation* — https://en.wikipedia.org/wiki/Second-harmonic_generation
3. Wikipedia, *Kerr effect* — https://en.wikipedia.org/wiki/Kerr_effect
4. RP Photonics, *Nonlinear Optics* — https://www.rp-photonics.com/nonlinear_optics.html
