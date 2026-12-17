---
title: 光学知识库 · 语料索引
category: general
tags: [索引, 目录, 光学知识库, 语料]
summary: 7 大分类 48 篇光学语料的目录索引（标题 + 一句话 + 相对路径），以及配图/动图与代码算法库入口。
credibility: high
sources:
  - title: Wikipedia, Diffraction（语料主题参考）
    url: https://en.wikipedia.org/wiki/Diffraction
  - title: Wikipedia, Orbital angular momentum of light（语料主题参考）
    url: https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
---

# 光学知识库语料索引

共 **7 个分类 / 48 篇 Markdown**、**12 张示意图 + 3 个动图**、**13 个可独立运行的算法文件**。每篇正文为原创综述，frontmatter 的 `sources` 均为可核验的公开来源；`source_type: local` 的条目另有本机 PDF 来源（见 [local_pdfs.md](local_pdfs.md)）。

## 目录

1. [衍射光学元件 DOE `doe/`](#1-doe)
2. [超表面 Metasurface `metasurface/`](#2-metasurface)
3. [涡旋光场调控 Vortex `vortex/`](#3-vortex)
4. [非线性光学 Nonlinear `nonlinear/`](#4-nonlinear)
5. [量子光学 Quantum `quantum/`](#5-quantum)
6. [光学设计 Optical Design `optical_design/`](#6-optical_design)
7. [镜头设计 Lens Design `lens_design/`](#7-lens_design)
8. [核心算法库 `code/`](#8-核心算法库-code)
9. [配图仓库 `_assets/`](#9-配图仓库-_assets)

<a id="1-doe"></a>

## 1. 衍射光学元件 DOE `doe/`

| # | 标题 | 一句话 | 路径 |
|---|---|---|---|
| 1 | 角谱法传播：平面波展开、采样判据与工程实现 | 从平面波展开推导角谱传播的传递函数，给出 Nyquist 与相位混叠两类采样判据的量化形式，并说明何时必须改用菲涅尔或严格方法。 | [doe/angular_spectrum.md](doe/angular_spectrum.md) |
| 2 | 计算全息（CGH）：从干涉记录到数值生成 | 梳理计算全息与传统光学全息的异同，给出载频、零级/共轭像分离、相位编码与三维 CGH 的关键公式与工程做法。 | [doe/cgh_holography.md](doe/cgh_holography.md) |
| 3 | DOE 设计全流程：从指标到可加工面形（含约束与误差预算） 📄 | 把"需求→相位设计→量化→面形→加工→测试"的 DOE 工程链路拆成可执行步骤，给出各环节的量化约束与误差预算分配方法。 | [doe/doe_design_workflow.md](doe/doe_design_workflow.md) |
| 4 | DOE 衍射效率的标量理论：二值化上限、台阶量化与适用边界 | 用傅里叶系数推导二值/多台阶相位光栅的衍射效率，给出 40.5% 二值上限与 sinc² 量化律，并说明标量理论何时失效。 | [doe/doe_efficiency_scalar.md](doe/doe_efficiency_scalar.md) |
| 5 | 菲涅尔与夫琅禾费衍射：近似条件、实现与判据 | 给出菲涅尔/夫琅禾费近似的适用判据与 FFT 实现，说明近场环状过渡到远场 Airy 斑的定量规律，并列出常见误用场景。 | [doe/fresnel_fraunhofer.md](doe/fresnel_fraunhofer.md) |
| 6 | Gerchberg–Saxton 相位恢复算法：从迭代投影到 DOE 相位图 | 系统讲解 Gerchberg–Saxton 交替投影迭代的数学结构、收敛机理、加速与改进方案，以及在 DOE/计算全息相位图设计中的工程落地细节。 | [doe/gs_algorithm.md](doe/gs_algorithm.md) |
| 7 | SLM 与 DMD 的相位调制与编码：器件特性决定算法上限 📄 | 对比液晶 SLM 与 DMD 的调制机理、可用自由度与编码方式，说明"器件响应曲线+编码策略"如何限制 GS/全息算法的实际效果。 | [doe/slm_dmd_encoding.md](doe/slm_dmd_encoding.md) |

<a id="2-metasurface"></a>

## 2. 超表面 Metasurface `metasurface/`

| # | 标题 | 一句话 | 路径 |
|---|---|---|---|
| 1 | 超表面加工与损耗：从工艺窗口到实测效率 | 梳理可见光超表面的主流加工路线、各自的工艺窗口与典型缺陷，并给出从加工误差到效率损失的定量估算方法。 | [metasurface/fabrication_loss.md](metasurface/fabrication_loss.md) |
| 2 | 几何相位（Pancharatnam–Berry 相位）：自旋-轨道相互作用与偏振器件 | 用琼斯矩阵推导各向异性单元旋转产生的 ±2θ 几何相位，说明自旋-轨道耦合、手性选择规则与宽带的来源，并给出设计约束。 | [metasurface/geometric_phase.md](metasurface/geometric_phase.md) |
| 3 | 超表面单元库设计：等效介质、相位标定与查找表 | 给出从单元几何到相位的两条计算路径（等效介质近似与严格仿真），说明单元库构建、相位覆盖判据与查找表使用中的工程细节。 | [metasurface/meta_atom_library.md](metasurface/meta_atom_library.md) |
| 4 | 超透镜（metalens）设计：聚焦相位、NA 极限与色差校正 | 从聚焦相位分布出发推导超透镜的 NA、效率与色差关系，给出单波长、消色差与多波长设计的三种路线及各自的物理限制。 | [metasurface/metalens_design.md](metasurface/metalens_design.md) |
| 5 | 超表面原理：广义 Snell 定律、相位调控与两类相位机制 | 从惠更斯原理与相位梯度出发解释超表面如何用亚波长单元重构波前，比较传播相位、几何相位与共振相位三种机制的物理限制。 | [metasurface/principle_and_phase.md](metasurface/principle_and_phase.md) |
| 6 | 量子超表面：用超构表面对单光子做自旋-轨道纠缠 📄 | 基于本机 PDF《Quantum metamaterials: entanglement of spin and orbital angular momentum of a single photon》整理：介质超表面如何用几何相位产生四个 Bell 态，以及该路线的实验条件与局限。 | [metasurface/quantum_metasurface.md](metasurface/quantum_metasurface.md) |
| 7 | 超表面严格仿真：RCWA、局部周期近似与全波方法的取舍 | 说明 RCWA 的数学结构、收敛性与适用场景，对比 FDTD/FEM 与局部周期近似的取舍，给出超表面从单元到整面的仿真工作流。 | [metasurface/rcwa_simulation.md](metasurface/rcwa_simulation.md) |

<a id="3-vortex"></a>

## 3. 涡旋光场调控 Vortex `vortex/`

| # | 标题 | 一句话 | 路径 |
|---|---|---|---|
| 1 | 拉盖尔-高斯涡旋光束的传输：光斑尺寸与相位演化 📄 | 基于本机 PDF《拉盖尔高斯涡旋光束的传输》（物理学报 2011）整理：LG 涡旋传播后光斑尺寸不能用高斯公式描述、等相位线由射线变为弧线，并给出定量判据与工程含义。 | [vortex/lg_propagation.md](vortex/lg_propagation.md) |
| 2 | 光学涡旋三十年：从拓扑荷到多重奇点（综述笔记） 📄 | 基于本机 PDF《Optical vortices 30 years on》（Light: Science & Applications 2019）整理的综述笔记：涡旋研究的三条主线、可调涡旋技术分类与应用谱系。 | [vortex/oam_30_years.md](vortex/oam_30_years.md) |
| 3 | 轨道角动量（OAM）与光学涡旋基础 | 从螺旋相位与相位奇点出发建立 OAM 的物理图像，给出 lℏ 每光子的定量关系、拓扑荷的测量方式与 OAM 的量子化/正交性。 | [vortex/oam_basics.md](vortex/oam_basics.md) |
| 4 | OAM 复用光通信：水下链路、串扰与均衡 📄 | 基于本机 PDF《OAM-based SDM for high-capacity underwater optical communications》（Sci. Rep. 2016）整理：4 路 OAM 复用 40 Gbit/s 链路的系统构成、损伤来源排序与均衡方法。 | [vortex/oam_communication.md](vortex/oam_communication.md) |
| 5 | 时空涡旋（STOV）：相位绕时间维旋转的新自由度 📄 | 基于本机 PDF《Spatiotemporal vortex pulses》（Bliokh 2021）与《Free-space propagation of STOVs》（Hancock 2019）整理：时空涡旋的构造、横向 OAM 与传播稳定性。 | [vortex/spatiotemporal_vortex.md](vortex/spatiotemporal_vortex.md) |
| 6 | 高维结构光：超越 OAM 的自由度编码 📄 | 基于本机 PDF《Towards higher-dimensional structured light》（LSA 2022）整理的视角笔记：把 OAM 之外的偏振、路径、频率、时间等自由度纳入统一框架，并给出高维编码的机会与工程瓶颈。 | [vortex/structured_light_highdim.md](vortex/structured_light_highdim.md) |
| 7 | 涡旋光束的产生方法：从 SLM 到超表面与片上器件 | 对比五类涡旋产生方案（SLM/DOE、Q-plate、螺旋相位板、超表面、模式转换器）的原理、效率、带宽与适用场景，给出选型判据。 | [vortex/vortex_generation.md](vortex/vortex_generation.md) |

<a id="4-nonlinear"></a>

## 4. 非线性光学 Nonlinear `nonlinear/`

| # | 标题 | 一句话 | 路径 |
|---|---|---|---|
| 1 | 非线性光学基础：χ⁽²⁾/χ⁽³⁾ 极化率与典型效应 | 从非线性极化展开出发，给出 χ⁽²⁾/χ⁽³⁾ 的物理来源、二阶与三阶效应的分类，以及各效应的量级与典型应用。 | [nonlinear/chi2_chi3_basics.md](nonlinear/chi2_chi3_basics.md) |
| 2 | 非线性晶体与材料选型：透明范围、损伤阈值与 d_eff | 汇总常用非线性晶体的关键参数与选型逻辑（波段、d_eff、走离、损伤阈值、QPM 能力），给出不同应用场景的推荐组合。 | [nonlinear/nonlinear_crystals.md](nonlinear/nonlinear_crystals.md) |
| 3 | 相位匹配与准相位匹配（QPM）：从双折射到周期极化 | 推导相位失配与相干长度，比较角度匹配、温度匹配与 QPM 三种工程路线，给出极化周期计算与带宽/走离的定量关系。 | [nonlinear/phase_matching_qpm.md](nonlinear/phase_matching_qpm.md) |
| 4 | 环形泵浦 Nd:YVO₄ 自拉曼涡旋激光器：模式竞争与 OAM 传递 📄 | 基于本机 PDF 关于环形泵浦 Nd:YVO₄ 自拉曼涡旋激光器的两篇材料整理：环形泵浦如何选择 LG 模、拉曼分支竞争与阈值量级、OAM 在受激拉曼过程中的传递规则。 | [nonlinear/raman_vortex_laser.md](nonlinear/raman_vortex_laser.md) |
| 5 | 二次谐波转换效率：小信号标度律、耗尽与走离 | 给出 SHG 效率的小信号公式与各标度律（L²、I、d²）、tanh 耗尽模型、走离与聚焦优化，并说明数值实现与验证方法。 | [nonlinear/shg_efficiency.md](nonlinear/shg_efficiency.md) |
| 6 | 自发参量下转换（SPDC）：相位匹配、光谱与光子对特性 | 讲解 SPDC 的能量/动量守恒、I/II 类相位匹配与调谐曲线，给出光谱带宽、角度接受度与光子对产率的量级，并连接量子光学应用。 | [nonlinear/spdc_basics.md](nonlinear/spdc_basics.md) |
| 7 | 时空涡旋的级联非线性频率转换：拓扑荷守恒与波长调谐 📄 | 基于本机 PDF《Frequency conversion of highly charged femtosecond spatiotemporal optical vortices in cascaded nonlinear crystals》（Nat. Commun. 2026）整理：l=40 高荷 STOV 的级联 SHG/THG、l₂ω=2lω 守恒规则与频域奇点调谐。 | [nonlinear/stov_frequency_conversion.md](nonlinear/stov_frequency_conversion.md) |

<a id="5-quantum"></a>

## 5. 量子光学 Quantum `quantum/`

| # | 标题 | 一句话 | 路径 |
|---|---|---|---|
| 1 | 单光子探测与噪声：从 APD 到 SNSPD 的系统预算 | 对比 APD 与 SNSPD 的关键指标（效率、暗计数、抖动、死时间），给出量子光学实验的链路预算与误码/保真度影响估算。 | [quantum/detection_noise.md](quantum/detection_noise.md) |
| 2 | Hong–Ou–Mandel 干涉与双光子干涉度量 | 讲清 HOM 效应的数学来源（玻色聚束与路径不可区分）、dip 的物理含义与测量方法，以及在光子源表征/量子门中的用途。 | [quantum/hom_interferometry.md](quantum/hom_interferometry.md) |
| 3 | 超高阶 OAM 纠缠：从 |l|=1 到 10010 的实验极限 📄 | 基于本机 PDF《Quantum entanglement of angular momentum states with quantum numbers up to 10010》（Fickler 2016）整理：如何产生并验证 >10000 阶 OAM 纠缠，以及高量子数实验的难点。 | [quantum/oam_entanglement.md](quantum/oam_entanglement.md) |
| 4 | 量子光场与相干态：从 Fock 态到相空间表示 | 建立量子光场的标准描述（Fock 态、相干态、压缩态），给出光子数分布、Wigner 函数与散粒噪声的量级，为后续纠缠/压缩内容打基础。 | [quantum/quantum_states.md](quantum/quantum_states.md) |
| 5 | SPDC 纠缠源：偏振纠缠、相位匹配与 heralded 单光子 | 从两光子态出发说明 SPDC 如何产生偏振/能量-时间纠缠，给出 Bell 态制备、heralded 单光子与纯度指标，并列出实验链路的关键器件。 | [quantum/spdc_entanglement.md](quantum/spdc_entanglement.md) |
| 6 | 压缩光：正交分量压缩、探测与 10 dB 里程碑 | 讲清压缩态的物理内涵（一个正交分量噪声低于真空）、产生方式与探测方法，并给出与散粒噪声极限、引力波探测器应用的定量联系。 | [quantum/squeezed_light.md](quantum/squeezed_light.md) |
| 7 | 扭曲光子：用 OAM 做高维量子信息（qudit） 📄 | 基于本机 PDF《Twisted photons: new quantum perspectives in high dimensions》（LSA 2018）整理：qubit 与 qudit 的差异、OAM 编码的实验进展与高维系统的关键难点。 | [quantum/twisted_photons_qudit.md](quantum/twisted_photons_qudit.md) |

<a id="6-optical_design"></a>

## 6. 光学设计 Optical Design `optical_design/`

| # | 标题 | 一句话 | 路径 |
|---|---|---|---|
| 1 | 一阶光学与光线矩阵：近轴成像的代数框架 | 用 2×2 光线矩阵统一描述透镜、传播与系统组合，给出主平面、光焦度与常见系统的 ABCD 矩阵，以及矩阵法的适用边界。 | [optical_design/first_order_optics.md](optical_design/first_order_optics.md) |
| 2 | PSF、OTF 与 MTF：成像质量的频域描述 | 从点扩散函数到光学传递函数，给出 OTF 与光瞳自相关的关系、MTF 的解析式与判读方法，以及 MTF 与像差/衍射极限的联系。 | [optical_design/mtf_psf.md](optical_design/mtf_psf.md) |
| 3 | 镜头优化流程：从初始结构到可制造设计 | 把镜头优化拆成"初始结构→评价函数→局部/全局优化→可制造性收敛"四段，给出优化变量选择、常用评价函数与跳出局部极小的工程手段。 | [optical_design/optimization_workflow.md](optical_design/optimization_workflow.md) |
| 4 | Seidel 像差：五类主阶像差的来源、定标律与校正顺序 | 用波前展开建立五类 Seidel 像差的表达式与孔径/视场定标律，给出实际光路中的校正顺序与"像差平衡"思想。 | [optical_design/seidel_aberrations.md](optical_design/seidel_aberrations.md) |
| 5 | 光阑、光瞳与视场：相对照度与渐晕的定量分析 | 厘清孔径光阑/视场光阑/入瞳/出瞳的定义与相互关系，给出 F/#、NA、渐晕与相对照度（cos⁴ 律）的定量表达。 | [optical_design/stops_pupils_fields.md](optical_design/stops_pupils_fields.md) |
| 6 | 光学公差分析：灵敏度、蒙特卡洛与补偿器 | 给出公差分析的完整流程（灵敏度→预算分配→蒙特卡洛→良率），说明补偿器选择、公差项分类与常见良率提升手段。 | [optical_design/tolerancing.md](optical_design/tolerancing.md) |
| 7 | Zernike 多项式与波前拟合：从干涉图到像差系数 | 给出 Zernike 多项式的定义、正交性与经典像差的对应关系，说明最小二乘拟合、RMS/Strehl 换算与拟合中的常见陷阱。 | [optical_design/zernike_wavefront.md](optical_design/zernike_wavefront.md) |

<a id="7-lens_design"></a>

## 7. 镜头设计 Lens Design `lens_design/`

| # | 标题 | 一句话 | 路径 |
|---|---|---|---|
| 1 | 消色差双胶合：玻璃配对、光焦度分配与二级光谱 | 推导消色差条件与双胶合的光焦度分配，给出玻璃选型判据、二级光谱的不可消除性与复消色差（APO）的工程做法。 | [lens_design/achromat_doublet.md](lens_design/achromat_doublet.md) |
| 2 | 经典镜头结构谱系：Cooke 三片、Tessar 与 Petzval | 梳理四个里程碑式镜头结构的构成、像差特性与适用视场/F#，说明为什么它们至今仍是光学设计的"初始结构库"。 | [lens_design/classic_lens_types.md](lens_design/classic_lens_types.md) |
| 3 | 色散模型与玻璃选型：Sellmeier 公式与折射率数据库 📄 | 基于本机 PDF《Dispersion formulas》（RefractiveIndex.INFO 文档，随 optiland 数据库分发）整理：Sellmeier 及各色散模型的形式、系数单位约定与镜头设计中的玻璃选型流程。 | [lens_design/dispersion_sellmeier.md](lens_design/dispersion_sellmeier.md) |
| 4 | 镜头规格书与 MTF 判据：如何给一支镜头写验收标准 | 把镜头需求写成可验收的规格表：一阶量、MTF（多视场/多频率）、畸变、相对照度、色差、环境与公差，并给出各项的典型阈值与检测方法。 | [lens_design/lens_spec_mtf.md](lens_design/lens_spec_mtf.md) |
| 5 | 薄透镜与厚透镜公式：焦距、主平面与光焦度 | 从 lensmaker 公式出发给出薄/厚透镜的焦距、主平面与后焦距计算，配套 NA/F#/景深公式与数值自检，是镜头设计的"一阶工具箱"。 | [lens_design/thin_thick_lens.md](lens_design/thin_thick_lens.md) |
| 6 | 广角、远摄与非球面：大视场/长焦的工程折衷 | 说明反远距（广角）、远摄与折反结构的成像逻辑，非球面如何压缩片数与体积，以及各类结构的主要像差与折衷。 | [lens_design/wide_angle_telephoto.md](lens_design/wide_angle_telephoto.md) |

<a id="8-核心算法库-code"></a>

## 8. 核心算法库 `code/`

每个文件可独立运行（`py -3 <file>`），自带 docstring、示例与 `_self_test()` 断言（能量守恒、MTF(0)=1、相位范围等），只依赖 numpy/scipy/matplotlib。

| 文件 | 内容 | 自检要点 |
|---|---|---|
| [`code/gs_phase_retrieval.py`](code/gs_phase_retrieval.py) | Gerchberg–Saxton 相位恢复 + 收敛曲线 + 相位量化 | 收敛单调、相位∈[0,2π)、重建相关性>0.7 |
| [`code/angular_spectrum.py`](code/angular_spectrum.py) | 角谱传播（含补零/采样条件检查） | 能量守恒 1e-6、往返 1e-10、w(z) 误差<5% |
| [`code/fresnel_propagation.py`](code/fresnel_propagation.py) | 菲涅尔/夫琅禾费传播 + 菲涅尔数判据 | Airy 半径误差<10%、与角谱相关>0.99 |
| [`code/vortex_beam.py`](code/vortex_beam.py) | LG 涡旋生成、传播与 OAM 谱分析 | 中心奇点、绕数=l、OAM 纯度>0.98 |
| [`code/doe_grating.py`](code/doe_grating.py) | 光栅/DOE 衍射效率（标量近似） | 二值 ±1 级 40.53%、0 级≈0、N 级单调 |
| [`code/metasurface_unitcell.py`](code/metasurface_unitcell.py) | 超表面单元相位/透射率扫描（等效介质） | n_eff 单调、相位覆盖>2π、查表<0.25 rad |
| [`code/zernike_wavefront.py`](code/zernike_wavefront.py) | Zernike 多项式、Noll 索引与波前拟合 | 拟合残差 1e-10、正交性、Strehl |
| [`code/lens_design_formulas.py`](code/lens_design_formulas.py) | 薄/厚透镜、NA/F#、景深、色散、消色差 | F#↔NA 互推、Airy/DOF/超焦距、ν 校验 |
| [`code/seidel_aberrations.py`](code/seidel_aberrations.py) | 单透镜真实光线追迹 → Seidel 系数 | 球差 ∝ 孔径⁴、彗差 ∝ 视场 |
| [`code/spdc_phase_matching.py`](code/spdc_phase_matching.py) | SPDC 相位匹配曲线（BBO/KDP） | 简并角≈28.8°、Δk≈0、FWHM∝1/L |
| [`code/nonlinear_shg.py`](code/nonlinear_shg.py) | SHG 效率（平面波/耗尽解） | L² 与 d² 标度、tanh 耗尽、sinc² 零点 |
| [`code/mtf_from_psf.py`](code/mtf_from_psf.py) | 从 PSF 计算 MTF（光瞳→PSF→OTF） | MTF(0)=1、与解析式偏差<0.03、Strehl |
| [`code/fourier_optics_4f.py`](code/fourier_optics_4f.py) | 4f 系统空间滤波（低通/高通/方向） | 倒像误差 1e-10、能量守恒、谱峰位置 |

<a id="9-配图仓库-_assets"></a>

## 9. 配图仓库 `_assets/`

全部由 [`_assets/make_figures.py`](_assets/make_figures.py) 生成，可重复运行：`py -3 make_figures.py`（`--png` / `--gif` 可选）。代码示例图由各 `code/*.py` 运行时生成（`code_*.png`）。

| 文件 | 内容 |
|---|---|
| [`_assets/fig_gs_flow.png`](_assets/fig_gs_flow.png) | GS 算法流程图 |
| [`_assets/fig_gs_convergence.png`](_assets/fig_gs_convergence.png) | GS 迭代误差收敛曲线（真实迭代数据） |
| [`_assets/gif_gs_iteration.gif`](_assets/gif_gs_iteration.gif) | GS 迭代收敛动图 |
| [`_assets/fig_angular_spectrum.png`](_assets/fig_angular_spectrum.png) | 角谱域传播波/衰逝波划分与传播相位 |
| [`_assets/fig_metasurface_unitcell.png`](_assets/fig_metasurface_unitcell.png) | 超表面单元相位-尺寸标定曲线 |
| [`_assets/fig_vortex_intensity_phase.png`](_assets/fig_vortex_intensity_phase.png) | 涡旋光强与相位（l=1,3） |
| [`_assets/gif_vortex_propagation.gif`](_assets/gif_vortex_propagation.gif) | 涡旋光传播动图 |
| [`_assets/fig_spdc_phase_matching.png`](_assets/fig_spdc_phase_matching.png) | BBO I 类 SPDC 相位匹配调谐曲线 |
| [`_assets/fig_zernike_wavefront.png`](_assets/fig_zernike_wavefront.png) | Zernike 前 9 项波前 |
| [`_assets/gif_zernike_psf.gif`](_assets/gif_zernike_psf.gif) | Zernike 系数扫描 → PSF 动图 |
| [`_assets/fig_lens_layout.png`](_assets/fig_lens_layout.png) | 薄透镜/双胶合光路示意 |
| [`_assets/fig_mtf.png`](_assets/fig_mtf.png) | MTF 曲线（衍射极限 vs 像差 vs F/#） |
| [`_assets/fig_doe_efficiency.png`](_assets/fig_doe_efficiency.png) | DOE 标量衍射效率 |
| [`_assets/fig_fourier_4f.png`](_assets/fig_fourier_4f.png) | 4f 相干处理系统示意 |
| [`_assets/fig_sellmeier.png`](_assets/fig_sellmeier.png) | 三种玻璃的 Sellmeier 色散曲线 |
