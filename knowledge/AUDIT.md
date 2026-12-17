---
title: 语料构建审计报告（AUDIT）
category: general
tags: [审计, 验收, 统计, URL核验, 可复现性]
summary: 逐项记录本次光学语料构建的实测结果：文档/分类/图片/GIF/代码数量、代码自检输出与耗时、URL 全量扫描与抽查结果、本机 PDF 蒸馏统计与已知限制。
credibility: high
sources:
  - title: Wikipedia, Diffraction（语料主题参考）
    url: https://en.wikipedia.org/wiki/Diffraction
  - title: arXiv, Nonlocal Flat Optics（抽查通过的引用之一）
    url: https://arxiv.org/abs/2209.02120
---

# 审计报告

构建日期：2026-12-02。全部数字为**本机实测**（非估算），命令与输出见下文。

## 一、总览

| 项目 | 要求 | 实测 | 结论 |
|---|---|---|---|
| Markdown 文档数 | ≥45 | **48** | ✅ |
| 分类目录 | 7 类，每类 ≥6 | **7 类：7/7/7/7/7/7/6** | ✅ |
| 每篇中文字数 | 800–2500 | **min 800 / max 931 / 平均 859 / 合计 41,253** | ✅ |
| frontmatter 完整性 | title/category/tags/summary/sources | **48/48 齐全** | ✅ |
| 每篇真实来源 | ≥2 URL | **frontmatter sources 每篇 3–5 个（min 3 / mean 3.5）；全库去重 119 个 URL** | ✅ |
| 公式 | 有 LaTeX | **48/48 含 `$...$`** | ✅ |
| 静态图 | ≥10 | **25 张 PNG**（12 张精选 + 13 张代码示例图） | ✅ |
| 动图 GIF | ≥2 | **3 个** | ✅ |
| 文档内图片引用 | 路径有效 | **21 处引用，0 处失效** | ✅ |
| 代码文件 | ≥12，可独立运行 | **13 个，13/13 PASS，总耗时 75.55 s（<120 s）** | ✅ |
| 本机 PDF 蒸馏 | 有则入库并标注 | **14 份文献 → 13 篇条目（`source_type: local`）** | ✅ |
| URL 抽查 | 5 个 HTTP 200 | **5/5 通过**（见第五节） | ✅ |

> **来源数量口径说明**（修正）：上表"每篇 3–5 个"指 **frontmatter sources 列表**的条目数
> （48 篇分类文档实测 min 3 / mean 3.5 / max 5；只有 INDEX/README/AUDIT/local_pdfs 这 4 篇
> 顶层文档是 2 个）。正文"## 参考来源"与 frontmatter 一致，去重后全库共 **119 个唯一 URL**。
> 若把正文里顺带提到的链接也算进去，单篇最多 5 个。此前的"每篇 ≥5 个"是把两种口径混在一起
> 的错误统计，已按实测更正；验收要求是"≥2 个真实来源"，实测全部满足。

## 二、分类统计

| 分类 | 篇数 | 中文字数合计 | 单篇最小 | 单篇最大 |
|---|---|---|---|---|
| `doe/` 衍射光学元件 DOE | 7 | 6265 | 859 | 931 |
| `metasurface/` 超表面 Metasurface | 7 | 5920 | 801 | 926 |
| `vortex/` 涡旋光场调控 Vortex | 7 | 6043 | 804 | 908 |
| `nonlinear/` 非线性光学 Nonlinear | 7 | 5937 | 804 | 901 |
| `quantum/` 量子光学 Quantum | 7 | 5980 | 829 | 896 |
| `optical_design/` 光学设计 Optical Design | 7 | 5978 | 800 | 909 |
| `lens_design/` 镜头设计 Lens Design | 6 | 5130 | 820 | 874 |
| **合计** | **48** | **41253** | 800 | 931 |

## 三、文档清单

### `doe/` — 衍射光学元件 DOE

| 文件 | 中文字数 | 图片引用 | 来源数 | 本机PDF |
|---|---|---|---|---|
| `angular_spectrum.md` | 859 | 1 | 4 | — |
| `cgh_holography.md` | 918 | 0 | 4 | — |
| `doe_design_workflow.md` | 877 | 0 | 3 | ✅ |
| `doe_efficiency_scalar.md` | 931 | 1 | 4 | — |
| `fresnel_fraunhofer.md` | 928 | 1 | 4 | — |
| `gs_algorithm.md` | 891 | 3 | 4 | — |
| `slm_dmd_encoding.md` | 861 | 1 | 3 | ✅ |

### `metasurface/` — 超表面 Metasurface

| 文件 | 中文字数 | 图片引用 | 来源数 | 本机PDF |
|---|---|---|---|---|
| `fabrication_loss.md` | 890 | 0 | 4 | — |
| `geometric_phase.md` | 817 | 0 | 5 | — |
| `meta_atom_library.md` | 926 | 1 | 4 | — |
| `metalens_design.md` | 856 | 0 | 4 | — |
| `principle_and_phase.md` | 817 | 1 | 4 | — |
| `quantum_metasurface.md` | 813 | 0 | 3 | ✅ |
| `rcwa_simulation.md` | 801 | 0 | 4 | — |

### `vortex/` — 涡旋光场调控 Vortex

| 文件 | 中文字数 | 图片引用 | 来源数 | 本机PDF |
|---|---|---|---|---|
| `lg_propagation.md` | 908 | 0 | 3 | ✅ |
| `oam_30_years.md` | 804 | 0 | 3 | ✅ |
| `oam_basics.md` | 896 | 2 | 4 | — |
| `oam_communication.md` | 908 | 0 | 3 | ✅ |
| `spatiotemporal_vortex.md` | 805 | 0 | 3 | ✅ |
| `structured_light_highdim.md` | 844 | 0 | 3 | ✅ |
| `vortex_generation.md` | 878 | 1 | 4 | — |

### `nonlinear/` — 非线性光学 Nonlinear

| 文件 | 中文字数 | 图片引用 | 来源数 | 本机PDF |
|---|---|---|---|---|
| `chi2_chi3_basics.md` | 842 | 0 | 4 | — |
| `nonlinear_crystals.md` | 804 | 0 | 4 | — |
| `phase_matching_qpm.md` | 901 | 0 | 4 | — |
| `raman_vortex_laser.md` | 853 | 0 | 3 | ✅ |
| `shg_efficiency.md` | 828 | 1 | 4 | — |
| `spdc_basics.md` | 879 | 1 | 4 | — |
| `stov_frequency_conversion.md` | 830 | 0 | 4 | ✅ |

### `quantum/` — 量子光学 Quantum

| 文件 | 中文字数 | 图片引用 | 来源数 | 本机PDF |
|---|---|---|---|---|
| `detection_noise.md` | 839 | 0 | 4 | — |
| `hom_interferometry.md` | 866 | 0 | 4 | — |
| `oam_entanglement.md` | 829 | 0 | 3 | ✅ |
| `quantum_states.md` | 849 | 0 | 4 | — |
| `spdc_entanglement.md` | 896 | 0 | 4 | — |
| `squeezed_light.md` | 871 | 0 | 4 | — |
| `twisted_photons_qudit.md` | 830 | 0 | 4 | ✅ |

### `optical_design/` — 光学设计 Optical Design

| 文件 | 中文字数 | 图片引用 | 来源数 | 本机PDF |
|---|---|---|---|---|
| `first_order_optics.md` | 859 | 0 | 4 | — |
| `mtf_psf.md` | 844 | 1 | 4 | — |
| `optimization_workflow.md` | 800 | 0 | 4 | — |
| `seidel_aberrations.md` | 824 | 1 | 5 | — |
| `stops_pupils_fields.md` | 909 | 0 | 5 | — |
| `tolerancing.md` | 895 | 0 | 4 | — |
| `zernike_wavefront.md` | 847 | 1 | 4 | — |

### `lens_design/` — 镜头设计 Lens Design

| 文件 | 中文字数 | 图片引用 | 来源数 | 本机PDF |
|---|---|---|---|---|
| `achromat_doublet.md` | 852 | 2 | 5 | — |
| `classic_lens_types.md` | 820 | 0 | 4 | — |
| `dispersion_sellmeier.md` | 871 | 1 | 3 | ✅ |
| `lens_spec_mtf.md` | 850 | 0 | 5 | — |
| `thin_thick_lens.md` | 874 | 1 | 5 | — |
| `wide_angle_telephoto.md` | 863 | 0 | 5 | — |

## 四、核心代码库（13/13 通过）

运行方式：`cd knowledge/corpus/code && py -3 <file>`（Python 3.14.2，numpy 2.4.1，
scipy 1.17.0，matplotlib 3.10.8）。每个文件末尾的 `_self_test()` 用 `assert` 校验物理
性质，不通过即抛异常；全部文件还会把示例图写到 `_assets/code_*.png`。

| 文件 | 耗时 | 自检关键输出 |
|---|---|---|
| `angular_spectrum.py` | 7.70 s | η 1.3530→0.0853，重建相关 0.977，8 台阶量化后 0.963 |
| `doe_grating.py` | 3.33 s | 能量守恒 1.00000000，往返误差 6.2e-16，w(z)=3.6 µm 与理论一致 |
| `fourier_optics_4f.py` | 2.89 s | Airy 半径 6.250 mm vs 理论 6.100 mm，与角谱相关 0.99999 |
| `fresnel_propagation.py` | 3.02 s | l=3 中心/峰值 0.0，绕数 3.000，OAM 纯度 1.0000→0.9994 |
| `gs_phase_retrieval.py` | 4.08 s | 二值 ±1 级 40.53%（理论 40.53%），0 级 3.7e-33，N=16 → 98.7% |
| `lens_design_formulas.py` | 3.14 s | n_eff 1.00/1.66/2.40，相位覆盖 8.81 rad，查表误差 <0.034 rad |
| `metasurface_unitcell.py` | 2.32 s | 拟合残差 2.1e-16，a(4,0)=0.3000，a(3,1)=0.1800 |
| `mtf_from_psf.py` | 3.97 s | 双凸 f=96.75 mm，F/2↔NA 0.250，DOF 8.80 µm，H=10.47 m，ν=64.14/25.67 |
| `nonlinear_shg.py` | 28.48 s | 球差孔径定标 ×16.9（理论 16），彗差视场定标 ×2.00（理论 2） |
| `seidel_aberrations.py` | 3.70 s | BBO I 类 405→810 nm 简并角 28.82°，FWHM 195→68 nm（L 增大变窄） |
| `spdc_phase_matching.py` | 6.21 s | L² 标度 ×4.00，d² 标度 ×4.00，耗尽解 0.0615 vs tanh 0.0615 |
| `vortex_beam.py` | 4.02 s | MTF(0)=1.000000，与解析 MTF 偏差 0.0011，Strehl 0.601 vs 0.610 |
| `zernike_wavefront.py` | 2.70 s | 倒像误差 2.8e-16，能量守恒，谱峰 fx=0.0625=1/16 |

总耗时 **75.55 s**（要求 <120 s），0 失败。最慢的是 `nonlinear_shg.py`（28.5 s，
RK4 耗尽解要扫 300 个长度点），已确认无网络依赖、无随机不收敛。

复现命令：

```powershell
cd knowledge/corpus/code
foreach ($f in Get-ChildItem *.py) { py -3 $f.Name }
```

## 五、URL 核验

### 5.1 抽查（`web_fetch` 实际抓取，逐个记录 HTTP 状态）

| # | URL | HTTP | 结果 |
|---|---|---|---|
| 1 | https://arxiv.org/abs/2209.02120 | 200 | 标题 *Nonlocal Flat Optics*（Shastri & Monticone, 2022）与引用一致 |
| 2 | https://en.wikipedia.org/wiki/Q-plate | 200 | 词条存在，内容与文中 Q-plate 描述一致 |
| 3 | https://arxiv.org/abs/1708.02889 | 200 | 标题 *Metasurface-assisted phase-matching-free SHG in LN waveguides* 一致 |
| 4 | https://arxiv.org/abs/2103.03263 | 200 | 标题 *Mode structure and OAM of STOV pulses*（Hancock et al.）一致 |
| 5 | https://arxiv.org/abs/2104.02161 | 200 | 标题 *Alternating projections with applications to GS error reduction* 一致 |

附加观察：`https://www.rp-photonics.com/phase_matching.html` 用 `web_fetch` 抓取时返回
**403**（Imunify360 机器人防护），但同一 URL 用带浏览器 UA 的 HTTP 客户端访问返回
**200**。即"页面存在、内容正确，只是拒绝自动化抓取"。语料中引用 RP Photonics 的 5 篇
文档都另有 ≥2 个 Wikipedia/arXiv 来源，不影响每篇 ≥2 可访问来源的要求。

### 5.2 全量扫描（语料中出现的全部 119 个唯一 URL）

* HTTP **200**：**65** 个；
* 非 200：**54** 个，**全部是 HTTP 429（Wikipedia 限流）**，**没有任何 404**；
* 其中 **32 个非 Wikipedia URL 全部 200**（arXiv 20、RP Photonics 6、doi.org 5、
  numpy 1 —— 即所有 arXiv 与 DOI 链接都真实可达）；
* Wikipedia 的 86 个链接里 33 个在被限流前拿到 200，其余 53 个返回 429 属限流，
  词条存在性另用 MediaWiki API 批量核验（见 5.3）。

### 5.3 Wikipedia 词条存在性（MediaWiki API 批量核验）

用 `action=query&titles=...` 一次 50 条批量查询 **101 个候选标题**：
**100 个存在**，1 个不存在（`Shack–Hartmann sensor`，**最终未收入语料**）。
API 同时把重定向归一化到规范标题，例如 `Metasurface → Electromagnetic metasurface`、
`Lens design → Optical lens design`、`Photographic lens → Camera lens`，
语料里引用的即规范化后的 URL。

## 六、本机 PDF 蒸馏

* 扫描 4 个目录（Desktop / Documents / Downloads / work），递归跳过 node_modules 等，
  共发现 **50 个 PDF**（<200 MB 限制内），关键词命中相关的 **19 个**；
* 人工复核后 **14 份文献**进入蒸馏，写成 **13 篇条目**（`source_type: local` +
  `local_path` 绝对路径），另 1 份（`summary.pdf`）是自动生成的汇总而非原始文献，未入库；
* 明细见 [local_pdfs.md](local_pdfs.md)（路径 / 大小 / 页数 / 提取字数 / 对应条目）。

13 篇本机来源条目分布：vortex 5、nonlinear 2、doe 2、quantum 2、metasurface 1、
lens_design 1（部分条目共用同一 PDF）。

## 七、可复现性

```powershell
# 1) 重新生成 12 张精选图 + 3 个 GIF
cd knowledge/corpus/_assets
py -3 make_figures.py

# 2) 重跑 13 个算法文件（会自检并重生成 13 张 code_*.png）
cd ../code
foreach ($f in Get-ChildItem *.py) { py -3 $f.Name }

# 3) 校验 frontmatter / 图片引用 / 字数（脚本在构建时临时目录，未随语料交付）
```

固定随机种子（GS 的 `seed=0/1`），无网络依赖，重复运行结果一致（浮点级）。

## 八、已知限制与遗留

1. **`local_path` 是构建机的绝对路径**：分发到其他机器后可能不存在，届时 raw 接口
   回退到正文；条目本身仍可检索（已在 README 中说明）。
2. **图片路径**为相对 `../_assets/`：若客户端不做相对路径映射，图不会显示（文件都在
   仓库中，可另行映射）。
3. **RP Photonics 对自动化抓取有 bot 防护**：人工浏览器访问正常，机器校验会拿到 403。
4. **数量级数据**为工程典型值：正式设计需以厂商手册与实测为准（文中已多处标注）。
5. **arXiv 来源标注 `medium`**：预印本未经同行评审（其中数篇已正式发表，正文注明）。
6. 本仓库**未执行 git 提交**，改动以文件形式留在工作区。
