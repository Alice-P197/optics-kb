---
title: 涡旋光束的产生方法：从 SLM 到超表面与片上器件
category: vortex
tags: [涡旋产生, SLM, Q-plate, 螺旋相位板, 超表面, 模式转换, 片上集成]
summary: 对比五类涡旋产生方案（SLM/DOE、Q-plate、螺旋相位板、超表面、模式转换器）的原理、效率、带宽与适用场景，给出选型判据。
credibility: high
sources:
  - title: Q-plate (Wikipedia)
    url: https://en.wikipedia.org/wiki/Q-plate
  - title: Spatial light modulator (Wikipedia)
    url: https://en.wikipedia.org/wiki/Spatial_light_modulator
  - title: Orbital angular momentum of light (Wikipedia)
    url: https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
  - title: Large-scale integrated reconfigurable orbital angular momentum mode multiplexer (arXiv 2008.00680)
    url: https://arxiv.org/abs/2008.00680
---

## 原理

产生涡旋的本质是给光束叠加螺旋相位 $e^{il\phi}$，三条物理路径：

**(1) 相位调制（SLM/DOE/SPP）**

$$
t(r,\phi)=e^{il\phi}
$$

SLM 动态可编程（刷新 60–120 Hz），效率 60%–90%；螺旋相位板（SPP）是固定面形的透明
元件，台阶深度

$$
h=\frac{l\lambda}{n-1}
$$

（$l$ 阶为 $l$ 个 $\lambda/(n-1)$ 台阶），效率高、损伤阈值高、无偏振依赖。

**(2) 几何相位（Q-plate）**：液晶/超表面的各向异性单元按 $\theta=q\phi+\theta_0$ 排布，
圆偏振入射时获得 $\varphi_{PB}=\pm2q\phi$，即 $l=\pm2q$。Q-plate 是液晶器件，可电调谐；
超表面版本可做到超薄、批量。

**(3) 模式转换**：用柱透镜对（$\pi/2$ 转换器）把 HG$_{n,m}$ 模转换成 LG 模，
$$
\mathrm{HG}_{n,m}\xrightarrow{\pi/2}\mathrm{LG}_{p,l},\qquad l=m-n,\ p=\min(n,m)
$$
转换效率可 >95%，但只能产生与输入 HG 阶数对应的离散 $l$，需可调输入模式。

**(4) 片上集成**：硅光子微环、光栅耦合器、超表面波导等把 OAM 发射器集成到芯片上，
适合 OAM 复用通信的发射端；插损与模式纯度是主要指标。

**(5) 直接腔内产生**：在激光谐振腔内插入螺旋相位元件或使用环形泵浦，让激光直接输出
涡旋模（见"环形泵浦 Nd:YVO₄ 自拉曼涡旋激光器"条目）。

![涡旋光强与相位（由 SLM/DOE 加载螺旋相位）](../_assets/fig_vortex_intensity_phase.png)

## 设计方法/流程

1. **选方案**：需要动态可编程 → SLM；需要高功率/高效率 → SPP 或 DOE；需要超薄/集成
   → 超表面；需要与现有激光器兼容 → 腔内或模式转换；需要圆偏振选择 → Q-plate。
2. **算相位图**：$\varphi=l\phi$，注意 SLM 的像素化与相位量化（8 bit 足够）。
3. **配套光学**：SLM 后接 4f 系统滤波（挡掉零级），并成像到靶面。
4. **效率标定**：测入射功率与一级衍射（或目标手性）功率；SLM 方案典型 40%–80%。
5. **模式纯度**：用 OAM 谱投影测量（`code/vortex_beam.py` 的 `oam_spectrum`）。
6. **损伤阈值**：高功率场景优先 SPP/DOE（熔石英）而非液晶 SLM。

## 关键参数与量级

| 方案 | 效率 | 波长范围 | 可调 | 典型 $l$ |
|---|---|---|---|---|
| SLM（LCOS） | 40%–85% | 可见–NIR | 动态 | 任意 |
| DOE/SPP | 70%–95% | 宽（材料决定） | 固定 | 固定 $l$ |
| Q-plate | 80%–95% | 较窄 | 电调 | $l=2q$ |
| 超表面 | 50%–90% | 窄带 | 固定 | 任意（设计） |
| 模式转换器 | >95% | 宽 | 需换输入模 | 离散 |
| 片上器件 | 10%–60% | 通信波段 | 电调 | 少模 |

**工程算例**：λ=532 nm、熔石英 SPP，$l$=1 的台阶深度 $h=\lambda/(n-1)=1.16$ µm，
$l$=5 就是 5.8 µm（多次套刻或灰度）；SLM 方案加载 $\varphi=5\phi$ 时，256 级灰度
对应每圈相位误差约 0.02 rad，衍射效率（一级）约 70%–80%，其余能量进入零级与高级。
若只看效率不看纯度，容易把"零级漏光"当成"涡旋质量差"。

## 常见问题

* **SLM 产生涡旋中心有亮斑**：像素填充导致的零级漏光，用 4f 空间滤波或载频分离。
* **Q-plate 只对圆偏振有效**：线偏振入射会得到两个共轭涡旋的叠加（径向/角向偏振）。
* **SPP 台阶深度算错**：$l$ 阶 SPP 的台阶高度是 $\lambda/(n-1)$ 的整数倍，需按工作波长
  设计，否则效率骤降。
* **模式转换器对准困难**：柱透镜间距与角度敏感，需精密位移台。
* **超表面带宽窄**：几何相位方案相位无色散但效率有色散。
* **高功率下 SLM 损伤**：液晶吸收导致热效应，换 SPP/DOE。

**适用边界**：不同产生方式的可扩展性差异很大。SLM 灵活但刷新率与损伤阈值受限，适合
实验室与低速系统；SPP/DOE 效率高、能承受高功率，但 $l$ 固定；超表面可批量、超薄，
但带宽窄且效率随 NA 下降；片上器件适合通信波段，插损与模式纯度仍在优化。选型时
先问三个问题：**要不要动态？功率多高？带宽多宽？** 三者往往互斥，必须折衷。

## 参考来源

1. Wikipedia, *Q-plate* — https://en.wikipedia.org/wiki/Q-plate
2. Wikipedia, *Spatial light modulator* — https://en.wikipedia.org/wiki/Spatial_light_modulator
3. Wikipedia, *Orbital angular momentum of light* — https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
4. *Large-scale integrated reconfigurable orbital angular momentum mode multiplexer*, arXiv:2008.00680 — https://arxiv.org/abs/2008.00680
