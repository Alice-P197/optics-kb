/**
 * 文章索引（由 scripts/import-knowledge.mjs 生成，请勿手改）
 * 职责：集中维护 public/knowledge 下的文章元数据，供侧栏、分类页与搜索共用
 */

import type { CategoryKey } from '@/types';

export interface ArticleMeta {
  slug: string;
  title: string;
  excerpt: string;
  category: CategoryKey;
}

export const ARTICLES: ArticleMeta[] = [
  {
    slug: "doe/angular_spectrum",
    title: "角谱法传播：平面波展开、采样判据与工程实现",
    excerpt: "从平面波展开推导角谱传播的传递函数，给出 Nyquist 与相位混叠两类采样判据的量化形式，并说明何时必须改用菲涅尔或严格方法。",
    category: "doe",
  },
  {
    slug: "doe/cgh_holography",
    title: "计算全息（CGH）：从干涉记录到数值生成",
    excerpt: "梳理计算全息与传统光学全息的异同，给出载频、零级/共轭像分离、相位编码与三维 CGH 的关键公式与工程做法。",
    category: "doe",
  },
  {
    slug: "doe/doe_design_workflow",
    title: "DOE 设计全流程：从指标到可加工面形（含约束与误差预算）",
    excerpt: "把\"需求→相位设计→量化→面形→加工→测试\"的 DOE 工程链路拆成可执行步骤，给出各环节的量化约束与误差预算分配方法。",
    category: "doe",
  },
  {
    slug: "doe/doe_efficiency_scalar",
    title: "DOE 衍射效率的标量理论：二值化上限、台阶量化与适用边界",
    excerpt: "用傅里叶系数推导二值/多台阶相位光栅的衍射效率，给出 40.5% 二值上限与 sinc² 量化律，并说明标量理论何时失效。",
    category: "doe",
  },
  {
    slug: "doe/fresnel_fraunhofer",
    title: "菲涅尔与夫琅禾费衍射：近似条件、实现与判据",
    excerpt: "给出菲涅尔/夫琅禾费近似的适用判据与 FFT 实现，说明近场环状过渡到远场 Airy 斑的定量规律，并列出常见误用场景。",
    category: "doe",
  },
  {
    slug: "doe/gs_algorithm",
    title: "Gerchberg–Saxton 相位恢复算法：从迭代投影到 DOE 相位图",
    excerpt: "系统讲解 Gerchberg–Saxton 交替投影迭代的数学结构、收敛机理、加速与改进方案，以及在 DOE/计算全息相位图设计中的工程落地细节。",
    category: "doe",
  },
  {
    slug: "doe/slm_dmd_encoding",
    title: "SLM 与 DMD 的相位调制与编码：器件特性决定算法上限",
    excerpt: "对比液晶 SLM 与 DMD 的调制机理、可用自由度与编码方式，说明\"器件响应曲线+编码策略\"如何限制 GS/全息算法的实际效果。",
    category: "doe",
  },
  {
    slug: "metasurface/fabrication_loss",
    title: "超表面加工与损耗：从工艺窗口到实测效率",
    excerpt: "梳理可见光超表面的主流加工路线、各自的工艺窗口与典型缺陷，并给出从加工误差到效率损失的定量估算方法。",
    category: "metasurface",
  },
  {
    slug: "metasurface/geometric_phase",
    title: "几何相位（Pancharatnam–Berry 相位）：自旋-轨道相互作用与偏振器件",
    excerpt: "用琼斯矩阵推导各向异性单元旋转产生的 ±2θ 几何相位，说明自旋-轨道耦合、手性选择规则与宽带的来源，并给出设计约束。",
    category: "metasurface",
  },
  {
    slug: "metasurface/meta_atom_library",
    title: "超表面单元库设计：等效介质、相位标定与查找表",
    excerpt: "给出从单元几何到相位的两条计算路径（等效介质近似与严格仿真），说明单元库构建、相位覆盖判据与查找表使用中的工程细节。",
    category: "metasurface",
  },
  {
    slug: "metasurface/metalens_design",
    title: "超透镜（metalens）设计：聚焦相位、NA 极限与色差校正",
    excerpt: "从聚焦相位分布出发推导超透镜的 NA、效率与色差关系，给出单波长、消色差与多波长设计的三种路线及各自的物理限制。",
    category: "metasurface",
  },
  {
    slug: "metasurface/principle_and_phase",
    title: "超表面原理：广义 Snell 定律、相位调控与两类相位机制",
    excerpt: "从惠更斯原理与相位梯度出发解释超表面如何用亚波长单元重构波前，比较传播相位、几何相位与共振相位三种机制的物理限制。",
    category: "metasurface",
  },
  {
    slug: "metasurface/quantum_metasurface",
    title: "量子超表面：用超构表面对单光子做自旋-轨道纠缠",
    excerpt: "基于本机 PDF《Quantum metamaterials: entanglement of spin and orbital angular momentum of a single photon》整理：介质超表面如何用几何相位产生四个 Bell 态，以及该路线的实验条件与局限。",
    category: "metasurface",
  },
  {
    slug: "metasurface/rcwa_simulation",
    title: "超表面严格仿真：RCWA、局部周期近似与全波方法的取舍",
    excerpt: "说明 RCWA 的数学结构、收敛性与适用场景，对比 FDTD/FEM 与局部周期近似的取舍，给出超表面从单元到整面的仿真工作流。",
    category: "metasurface",
  },
  {
    slug: "vortex/lg_propagation",
    title: "拉盖尔-高斯涡旋光束的传输：光斑尺寸与相位演化",
    excerpt: "基于本机 PDF《拉盖尔高斯涡旋光束的传输》（物理学报 2011）整理：LG 涡旋传播后光斑尺寸不能用高斯公式描述、等相位线由射线变为弧线，并给出定量判据与工程含义。",
    category: "vortex",
  },
  {
    slug: "vortex/oam_30_years",
    title: "光学涡旋三十年：从拓扑荷到多重奇点（综述笔记）",
    excerpt: "基于本机 PDF《Optical vortices 30 years on》（Light: Science & Applications 2019）整理的综述笔记：涡旋研究的三条主线、可调涡旋技术分类与应用谱系。",
    category: "vortex",
  },
  {
    slug: "vortex/oam_basics",
    title: "轨道角动量（OAM）与光学涡旋基础",
    excerpt: "从螺旋相位与相位奇点出发建立 OAM 的物理图像，给出 lℏ 每光子的定量关系、拓扑荷的测量方式与 OAM 的量子化/正交性。",
    category: "vortex",
  },
  {
    slug: "vortex/oam_communication",
    title: "OAM 复用光通信：水下链路、串扰与均衡",
    excerpt: "基于本机 PDF《OAM-based SDM for high-capacity underwater optical communications》（Sci. Rep. 2016）整理：4 路 OAM 复用 40 Gbit/s 链路的系统构成、损伤来源排序与均衡方法。",
    category: "vortex",
  },
  {
    slug: "vortex/spatiotemporal_vortex",
    title: "时空涡旋（STOV）：相位绕时间维旋转的新自由度",
    excerpt: "基于本机 PDF《Spatiotemporal vortex pulses》（Bliokh 2021）与《Free-space propagation of STOVs》（Hancock 2019）整理：时空涡旋的构造、横向 OAM 与传播稳定性。",
    category: "vortex",
  },
  {
    slug: "vortex/structured_light_highdim",
    title: "高维结构光：超越 OAM 的自由度编码",
    excerpt: "基于本机 PDF《Towards higher-dimensional structured light》（LSA 2022）整理的视角笔记：把 OAM 之外的偏振、路径、频率、时间等自由度纳入统一框架，并给出高维编码的机会与工程瓶颈。",
    category: "vortex",
  },
  {
    slug: "vortex/vortex_generation",
    title: "涡旋光束的产生方法：从 SLM 到超表面与片上器件",
    excerpt: "对比五类涡旋产生方案（SLM/DOE、Q-plate、螺旋相位板、超表面、模式转换器）的原理、效率、带宽与适用场景，给出选型判据。",
    category: "vortex",
  },
  {
    slug: "nonlinear/chi2_chi3_basics",
    title: "非线性光学基础：χ⁽²⁾/χ⁽³⁾ 极化率与典型效应",
    excerpt: "从非线性极化展开出发，给出 χ⁽²⁾/χ⁽³⁾ 的物理来源、二阶与三阶效应的分类，以及各效应的量级与典型应用。",
    category: "nonlinear",
  },
  {
    slug: "nonlinear/nonlinear_crystals",
    title: "非线性晶体与材料选型：透明范围、损伤阈值与 d_eff",
    excerpt: "汇总常用非线性晶体的关键参数与选型逻辑（波段、d_eff、走离、损伤阈值、QPM 能力），给出不同应用场景的推荐组合。",
    category: "nonlinear",
  },
  {
    slug: "nonlinear/phase_matching_qpm",
    title: "相位匹配与准相位匹配（QPM）：从双折射到周期极化",
    excerpt: "推导相位失配与相干长度，比较角度匹配、温度匹配与 QPM 三种工程路线，给出极化周期计算与带宽/走离的定量关系。",
    category: "nonlinear",
  },
  {
    slug: "nonlinear/raman_vortex_laser",
    title: "环形泵浦 Nd:YVO₄ 自拉曼涡旋激光器：模式竞争与 OAM 传递",
    excerpt: "基于本机 PDF 关于环形泵浦 Nd:YVO₄ 自拉曼涡旋激光器的两篇材料整理：环形泵浦如何选择 LG 模、拉曼分支竞争与阈值量级、OAM 在受激拉曼过程中的传递规则。",
    category: "nonlinear",
  },
  {
    slug: "nonlinear/shg_efficiency",
    title: "二次谐波转换效率：小信号标度律、耗尽与走离",
    excerpt: "给出 SHG 效率的小信号公式与各标度律（L²、I、d²）、tanh 耗尽模型、走离与聚焦优化，并说明数值实现与验证方法。",
    category: "nonlinear",
  },
  {
    slug: "nonlinear/spdc_basics",
    title: "自发参量下转换（SPDC）：相位匹配、光谱与光子对特性",
    excerpt: "讲解 SPDC 的能量/动量守恒、I/II 类相位匹配与调谐曲线，给出光谱带宽、角度接受度与光子对产率的量级，并连接量子光学应用。",
    category: "nonlinear",
  },
  {
    slug: "nonlinear/stov_frequency_conversion",
    title: "时空涡旋的级联非线性频率转换：拓扑荷守恒与波长调谐",
    excerpt: "基于本机 PDF《Frequency conversion of highly charged femtosecond spatiotemporal optical vortices in cascaded nonlinear crystals》（Nat. Commun. 2026）整理：l=40 高荷 STOV 的级联 SHG/THG、l₂ω=2lω 守恒规则与频域奇点调谐。",
    category: "nonlinear",
  },
  {
    slug: "quantum/detection_noise",
    title: "单光子探测与噪声：从 APD 到 SNSPD 的系统预算",
    excerpt: "对比 APD 与 SNSPD 的关键指标（效率、暗计数、抖动、死时间），给出量子光学实验的链路预算与误码/保真度影响估算。",
    category: "quantum",
  },
  {
    slug: "quantum/hom_interferometry",
    title: "Hong–Ou–Mandel 干涉与双光子干涉度量",
    excerpt: "讲清 HOM 效应的数学来源（玻色聚束与路径不可区分）、dip 的物理含义与测量方法，以及在光子源表征/量子门中的用途。",
    category: "quantum",
  },
  {
    slug: "quantum/oam_entanglement",
    title: "超高阶 OAM 纠缠：从 |l|=1 到 10010 的实验极限",
    excerpt: "基于本机 PDF《Quantum entanglement of angular momentum states with quantum numbers up to 10010》（Fickler 2016）整理：如何产生并验证 >10000 阶 OAM 纠缠，以及高量子数实验的难点。",
    category: "quantum",
  },
  {
    slug: "quantum/quantum_states",
    title: "量子光场与相干态：从 Fock 态到相空间表示",
    excerpt: "建立量子光场的标准描述（Fock 态、相干态、压缩态），给出光子数分布、Wigner 函数与散粒噪声的量级，为后续纠缠/压缩内容打基础。",
    category: "quantum",
  },
  {
    slug: "quantum/spdc_entanglement",
    title: "SPDC 纠缠源：偏振纠缠、相位匹配与 heralded 单光子",
    excerpt: "从两光子态出发说明 SPDC 如何产生偏振/能量-时间纠缠，给出 Bell 态制备、heralded 单光子与纯度指标，并列出实验链路的关键器件。",
    category: "quantum",
  },
  {
    slug: "quantum/squeezed_light",
    title: "压缩光：正交分量压缩、探测与 10 dB 里程碑",
    excerpt: "讲清压缩态的物理内涵（一个正交分量噪声低于真空）、产生方式与探测方法，并给出与散粒噪声极限、引力波探测器应用的定量联系。",
    category: "quantum",
  },
  {
    slug: "quantum/twisted_photons_qudit",
    title: "扭曲光子：用 OAM 做高维量子信息（qudit）",
    excerpt: "基于本机 PDF《Twisted photons: new quantum perspectives in high dimensions》（LSA 2018）整理：qubit 与 qudit 的差异、OAM 编码的实验进展与高维系统的关键难点。",
    category: "quantum",
  },
  {
    slug: "optical_design/first_order_optics",
    title: "一阶光学与光线矩阵：近轴成像的代数框架",
    excerpt: "用 2×2 光线矩阵统一描述透镜、传播与系统组合，给出主平面、光焦度与常见系统的 ABCD 矩阵，以及矩阵法的适用边界。",
    category: "optical_design",
  },
  {
    slug: "optical_design/mtf_psf",
    title: "PSF、OTF 与 MTF：成像质量的频域描述",
    excerpt: "从点扩散函数到光学传递函数，给出 OTF 与光瞳自相关的关系、MTF 的解析式与判读方法，以及 MTF 与像差/衍射极限的联系。",
    category: "optical_design",
  },
  {
    slug: "optical_design/optimization_workflow",
    title: "镜头优化流程：从初始结构到可制造设计",
    excerpt: "把镜头优化拆成\"初始结构→评价函数→局部/全局优化→可制造性收敛\"四段，给出优化变量选择、常用评价函数与跳出局部极小的工程手段。",
    category: "optical_design",
  },
  {
    slug: "optical_design/seidel_aberrations",
    title: "Seidel 像差：五类主阶像差的来源、定标律与校正顺序",
    excerpt: "用波前展开建立五类 Seidel 像差的表达式与孔径/视场定标律，给出实际光路中的校正顺序与\"像差平衡\"思想。",
    category: "optical_design",
  },
  {
    slug: "optical_design/stops_pupils_fields",
    title: "光阑、光瞳与视场：相对照度与渐晕的定量分析",
    excerpt: "厘清孔径光阑/视场光阑/入瞳/出瞳的定义与相互关系，给出 F/#、NA、渐晕与相对照度（cos⁴ 律）的定量表达。",
    category: "optical_design",
  },
  {
    slug: "optical_design/tolerancing",
    title: "光学公差分析：灵敏度、蒙特卡洛与补偿器",
    excerpt: "给出公差分析的完整流程（灵敏度→预算分配→蒙特卡洛→良率），说明补偿器选择、公差项分类与常见良率提升手段。",
    category: "optical_design",
  },
  {
    slug: "optical_design/zernike_wavefront",
    title: "Zernike 多项式与波前拟合：从干涉图到像差系数",
    excerpt: "给出 Zernike 多项式的定义、正交性与经典像差的对应关系，说明最小二乘拟合、RMS/Strehl 换算与拟合中的常见陷阱。",
    category: "optical_design",
  },
  {
    slug: "lens_design/achromat_doublet",
    title: "消色差双胶合：玻璃配对、光焦度分配与二级光谱",
    excerpt: "推导消色差条件与双胶合的光焦度分配，给出玻璃选型判据、二级光谱的不可消除性与复消色差（APO）的工程做法。",
    category: "lens_design",
  },
  {
    slug: "lens_design/classic_lens_types",
    title: "经典镜头结构谱系：Cooke 三片、Tessar 与 Petzval",
    excerpt: "梳理四个里程碑式镜头结构的构成、像差特性与适用视场/F#，说明为什么它们至今仍是光学设计的\"初始结构库\"。",
    category: "lens_design",
  },
  {
    slug: "lens_design/dispersion_sellmeier",
    title: "色散模型与玻璃选型：Sellmeier 公式与折射率数据库",
    excerpt: "基于本机 PDF《Dispersion formulas》（RefractiveIndex.INFO 文档，随 optiland 数据库分发）整理：Sellmeier 及各色散模型的形式、系数单位约定与镜头设计中的玻璃选型流程。",
    category: "lens_design",
  },
  {
    slug: "lens_design/lens_spec_mtf",
    title: "镜头规格书与 MTF 判据：如何给一支镜头写验收标准",
    excerpt: "把镜头需求写成可验收的规格表：一阶量、MTF（多视场/多频率）、畸变、相对照度、色差、环境与公差，并给出各项的典型阈值与检测方法。",
    category: "lens_design",
  },
  {
    slug: "lens_design/thin_thick_lens",
    title: "薄透镜与厚透镜公式：焦距、主平面与光焦度",
    excerpt: "从 lensmaker 公式出发给出薄/厚透镜的焦距、主平面与后焦距计算，配套 NA/F#/景深公式与数值自检，是镜头设计的\"一阶工具箱\"。",
    category: "lens_design",
  },
  {
    slug: "lens_design/wide_angle_telephoto",
    title: "广角、远摄与非球面：大视场/长焦的工程折衷",
    excerpt: "说明反远距（广角）、远摄与折反结构的成像逻辑，非球面如何压缩片数与体积，以及各类结构的主要像差与折衷。",
    category: "lens_design",
  },
];

export function getArticlesByCategory(category: CategoryKey): ArticleMeta[] {
  return ARTICLES.filter((a) => a.category === category);
}

export function getArticleBySlug(slug: string): ArticleMeta | undefined {
  return ARTICLES.find((a) => a.slug === slug);
}
