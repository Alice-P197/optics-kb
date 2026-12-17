---
title: 本机 PDF 扫描索引（local_pdfs）
category: general
tags: [本机PDF, 本地语料, 扫描索引, 蒸馏来源]
summary: 记录本次扫描到的本机光学相关 PDF（路径/大小/页数/提取字数/是否入库/对应条目），用于追溯本地蒸馏来源。
credibility: high
sources:
  - title: Wikipedia, PDF（PDF 格式与文本提取说明）
    url: https://en.wikipedia.org/wiki/PDF
  - title: Wikipedia, Sellmeier equation（本机 PDF 内容交叉参考）
    url: https://en.wikipedia.org/wiki/Sellmeier_equation
---

# 本机 PDF 扫描索引

扫描范围：`Desktop`、`Documents`、`Downloads`、`work`（递归，每个目录跳过 node_modules/__pycache__ 等）。

筛选规则：单文件 <200 MB、最多 200 个；用 `pypdf` 提取前 12 页文本，按 7 大主题关键词（中英文）计命中数，命中 >0 视为相关。

**扫描结果：共发现 50 个 PDF，其中 19 个关键词命中相关；人工复核后 14 份文献进入语料蒸馏（写成 13 篇条目，部分条目共用同一 PDF）。**

## 一、已入库（写入 7 大分类）

| 文件名 | 大小 | 页数 | 提取字数 | 主题命中 | 对应条目 | 路径 |
|---|---|---|---|---|---|---|
| Shen_2019_Optical_vortices_30_years.pdf | 11.81 MB | 29 | 44,100 | vortex×114, metasurface×6, quantum×4 | `vortex/oam_30_years.md` | `Shen_2019_Optical_vortices_30_years.pdf` |
| He_2022_Higher_dimensional_structured_light.pdf | 4.09 MB | 17 | 52,398 | vortex×91, metasurface×18, quantum×9 | `vortex/structured_light_highdim.md` | `He_2022_Higher_dimensional_structured_light.pdf` |
| Ren_2016_OAM_underwater_communications.pdf | 5.94 MB | 10 | 42,248 | vortex×111, metasurface×8, optical_design×4 | `vortex/oam_communication.md` | `Ren_2016_OAM_underwater_communications.pdf` |
| Erhard_2018_Twisted_photons.pdf | 1.82 MB | 11 | 76,441 | vortex×87, quantum×22, metasurface×1 | `quantum/twisted_photons_qudit.md` | `Erhard_2018_Twisted_photons.pdf` |
| Fickler_2016_Quantum_entanglement_OAM_10010.pdf | 0.93 MB | 13 | 39,877 | vortex×93, quantum×5, doe×1 | `quantum/oam_entanglement.md` | `Fickler_2016_Quantum_entanglement_OAM_10010.pdf` |
| Stav_2018_Quantum_entanglement_metamaterials.pdf | 1.82 MB | 14 | 18,638 | metasurface×55, vortex×22, quantum×6 | `metasurface/quantum_metasurface.md` | `Stav_2018_Quantum_entanglement_metamaterials.pdf` |
| Bliokh_2021_Spatiotemporal_vortex_pulses.pdf | 1.98 MB | 6 | 25,893 | vortex×51, doe×1, quantum×1 | `vortex/spatiotemporal_vortex.md` | `Bliokh_2021_Spatiotemporal_vortex_pulses.pdf` |
| Hancock_2019_Spatiotemporal_optical_vortices.pdf | 1.15 MB | 11 | 32,535 | vortex×17, nonlinear×2, quantum×2 | `vortex/spatiotemporal_vortex.md` | `Hancock_2019_Spatiotemporal_optical_vortices.pdf` |
| Ding_2011_LG_vortex_beam_propagation.pdf | 2.79 MB | 5 | 7,257 | vortex×43 | `vortex/lg_propagation.md` | `Ding_2011_LG_vortex_beam_propagation.pdf` |
| s41467-026-75464-0.pdf | 1.69 MB | 7 | 31,829 | nonlinear×18, vortex×15, quantum×3 | `nonlinear/stov_frequency_conversion.md` | `s41467-026-75464-0.pdf` |
| NdYVO4_Raman_Vortex_Theory.pdf | 3.08 MB | 7 | 28,350 | vortex×15, nonlinear×4, optical_design×2 | `nonlinear/raman_vortex_laser.md` | `NdYVO4_Raman_Vortex_Theory.pdf` |
| 扬州大学-Lu et al.-环形泵浦Nd_YVO4自拉曼涡旋激光器的研究.pdf | 1.38 MB | 9 | 32,690 | vortex×63, nonlinear×4, optical_design×1 | `nonlinear/raman_vortex_laser.md` | `扬州大学-Lu et al.-环形泵浦Nd_YVO4自拉曼涡旋激光器的研究.pdf` |
| 光学算法工程师SLM-DMD学习清单.pdf | 0.42 MB | 5 | 2,990 | optical_design×4, doe×2, vortex×1 | `doe/doe_design_workflow.md`<br>`doe/slm_dmd_encoding.md` | `光学算法工程师SLM-DMD学习清单.pdf` |
| Dispersion formulas.pdf | 0.07 MB | 1 | 1,010 |  | `lens_design/dispersion_sellmeier.md` | `Dispersion formulas.pdf` |

## 二、相关但未入库（非文献 / 重复 / 信息量低）

| 文件名 | 说明 | 路径 |
|---|---|---|
| summary.pdf | auto_sender 自动生成的论文汇总（派生文件，非原始文献） | `summary.pdf` |
| 龚XX-光学工程师简历.pdf | 个人简历，非光学内容语料 | `龚XX-光学工程师简历.pdf` |
| 刘杰-个人简历.pdf | 个人简历，非光学内容语料 | `刘杰-个人简历.pdf` |
| 刘杰-光学工程师简历.pdf | 个人简历（重复副本） | `刘杰-光学工程师简历.pdf` |
| 刘杰-AI开发工程师简历.pdf | 个人简历，非光学内容语料 | `刘杰-AI开发工程师简历.pdf` |
| 段延敏.pdf | 1 页，提取仅 194 字（疑似扫描/图片型 PDF） | `段延敏.pdf` |

## 三、未命中的 PDF（示例）

其余 31 个 PDF 与 7 大主题关键词无命中（多为教学文档、报告模板、 自身导出的测试 PDF 等），未纳入。部分示例：

- `AxiconLens.pdf`（0.05 MB, 2 页）
- `CustomLens.pdf`（0.04 MB, 2 页）
- `L1018.pdf`（0.05 MB, 2 页）
- `L1046.pdf`（0.06 MB, 2 页）
- `L1072.pdf`（0.05 MB, 2 页）
- `L1084.pdf`（0.05 MB, 2 页）
- `L1097.pdf`（0.05 MB, 2 页）
- `L1167.pdf`（0.05 MB, 2 页）

## 四、说明

* 入库条目只做**摘要 + 要点 + 与公开资料交叉**，不整段复制原文；正文标注「本机 PDF《文件名》」。
* frontmatter 中 `source_type: local` + `local_path: <绝对路径>` 指向原文件；该路径是**本机绝对路径**，分发到其他机器后可能不存在（届时 raw 接口回退正文，条目仍可检索）。
* 提取字数只统计前 12 页，用于判断相关性，不代表全文长度。
