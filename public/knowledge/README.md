---
title: 光学知识库 · 说明与许可
category: general
tags: [说明, 许可, 来源, 原创综述, 引用规范, 数据来源]
summary: 说明语料的组织方式、写作方法（原创综述 + 公开资料交叉核验 + 本机 PDF 蒸馏）、来源与许可边界、以及图片/代码的可重复生成方式。
credibility: high
sources:
  - title: Wikipedia, Optics（术语与概念交叉参考）
    url: https://en.wikipedia.org/wiki/Diffraction
  - title: Wikipedia, Nonlinear optics（术语与概念交叉参考）
    url: https://en.wikipedia.org/wiki/Nonlinear_optics
  - title: Wikipedia, Orbital angular momentum of light（术语与概念交叉参考）
    url: https://en.wikipedia.org/wiki/Orbital_angular_momentum_of_light
---

# 说明与许可

## 1. 这是什么

`knowledge/corpus/` 是 Windows 桌面应用「光学知识库」的**光学知识库语料**，
面向 7 个方向：衍射光学元件（DOE）、超表面、涡旋光场调控、非线性光学、量子光学、
光学设计、镜头设计。目标是既能被检索/问答系统消费（每篇有明确标题层级与 frontmatter），
又能当作工程手册直接查公式与量级。

规模：**48 篇 Markdown**（7 类，每类 6–7 篇）、**12 张示意图 + 3 个 GIF 动图**、
**13 个可独立运行的算法文件**。

## 2. 写作方法（原创综述，非搬运）

每篇的结构固定为：

```
## 原理          关键公式（LaTeX）+ 物理图像
## 设计方法/流程  可执行的工程步骤
## 关键参数与量级 真实数量级表格
## 常见问题      踩坑与排查顺序
## 参考来源      与 frontmatter 一致的可核验出处
```

三条原则：

1. **正文为原创综述**：用自己的语言重写原理、推导与工程经验，**不整段复制**任何网页/PDF
   原文；引用观点时在文末标注出处。
2. **来源可核验**：`sources` 里的每个 `url` 都经过实际访问核验（Wikipedia 用 MediaWiki API
   批量确认词条存在、RP Photonics / arXiv / docs.scipy.org 等直接 HTTP 访问返回 200）。
   **没有编造 URL 或论文**。
3. **区分可信度**：frontmatter 的 `credibility` 字段标注 `high`（教材/综述/官方文档/
   百科）或 `medium`（arXiv 预印本，已在文中说明其性质）。数量级数据若来自本仓库代码
   实跑，会在文末注明。

## 3. 来源类型

| 类型 | 例子 | 用途 |
|---|---|---|
| 百科（Wikipedia 英文） | `en.wikipedia.org/wiki/...` | 概念、定义、公式的交叉核验 |
| 厂商/专业资料库 | `rp-photonics.com`、`docs.scipy.org` | 器件参数、算法/API 文档 |
| 预印本 | `arxiv.org/abs/...` | 前沿方法（标 medium） |
| 本机 PDF | 见 [local_pdfs.md](local_pdfs.md) | 用户已有文献的蒸馏（`source_type: local`） |

**本机 PDF 蒸馏**：扫描 `Desktop / Documents / Downloads / work` 下的 PDF（pypdf 提取文本、
关键词筛主题），对相关文献做"摘要 + 要点 + 与公开资料交叉"，frontmatter 标注
`source_type: local` 与 `local_path`（本机绝对路径）。**只做摘要，不复制原文段落**。
注意：`local_path` 是构建这台机器上的路径，分发到其他机器后可能不存在（此时接口回退
到正文，条目仍可检索）。

## 4. 许可与再分发

* 本仓库中的**正文、图、代码为原创**，随  项目一起分发；代码为示例性质，
  按项目许可使用（无担保）。
* **引用的外部资料不随本仓库再分发**：只保留题名 + URL 链接，读者按链接访问原站，
  遵守各站点的许可（Wikipedia 为 CC BY-SA；arXiv 论文许可各异；厂商文档版权归厂商）。
* 文中提到的材料参数（折射率、$d_{eff}$、$d_{33}$ 等）为**量级参考**，用于工程估算与
  教学设计；**正式设计必须以实测/厂商最新数据手册为准**。

## 5. 图片与代码的可重复生成

```bash
# 生成 12 张示意图 + 3 个 GIF（输出到 _assets/）
py -3 _assets/make_figures.py          # 全部
py -3 _assets/make_figures.py --png    # 只出静态图
py -3 _assets/make_figures.py --gif    # 只出动图

# 逐个运行算法文件（每个都会自检并输出 code_*.png 到 _assets/）
py -3 code/gs_phase_retrieval.py
py -3 code/angular_spectrum.py
...
```

依赖仅 `numpy / scipy / matplotlib`（图片生成另需 Pillow，matplotlib 的 GIF writer 依赖它）。
所有脚本无网络依赖，结果可复现（固定随机种子）。中文标签会自动回退到英文（找不到中文字体时）。

## 6. 已知限制

* 公式以 LaTeX 源码写在 Markdown 中，渲染质量取决于客户端（支持 `$...$` / `$$...$$`）。
* 图片用相对路径 `../_assets/xxx.png` 引用；若客户端不能映射相对路径，图不会显示，
  但文件都在仓库里。
* 数量级数据是"典型值"，不同厂商/文献会有差异；关键设计请复核原始数据。
* 本语料不是教程的替代品：推导做了取舍，深入内容请看文末来源。
