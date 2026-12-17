---
title: 光学设计：MTF、Zernike 像差与容差分析
subtitle: 成像质量定量评估、光学系统优化与制造容差
category: design
level: phd
tags: ["光学设计", "MTF", "OTF", "PSF", "Zernike", "像差", "容差分析", "Strehl 比"]
lastUpdated: 2026-12-17
references: ["Smith, Modern Optical Engineering", "Welford, Aberrations of Optical Systems", "Mahajan, Optical Imaging and Aberrations"]
---

# 光学设计：MTF、Zernike 像差与容差分析

## 1. 成像质量评估指标

### 1.1 点扩散函数 (PSF)

点光源通过光学系统后在像面上的强度分布称为点扩散函数。衍射极限下，圆瞳孔的 PSF 为 Airy 斑：

$$I(\rho) = I_0 \left[\frac{2J_1(k a \rho / f)}{k a \rho / f}\right]^2$$

其中 $J_1$ 为第一类第一种贝塞尔函数，$a$ 为瞳孔半径，$f$ 为焦距，$k = 2\pi/\lambda$。

Airy 斑第一暗环半径：

$$r_{Airy} = 1.22 \frac{\lambda f}{D} = 1.22 \lambda (f\text{-number})$$

### 1.2 调制传递函数 (MTF)

MTF 描述光学系统对不同空间频率的对比度传递能力：

$$MTF(f) = \frac{C_{image}(f)}{C_{object}(f)}$$

其中 $f$ 为空间频率（lp/mm），$C$ 为对比度。

衍射极限圆瞳孔的 MTF：

$$MTF(f) = \frac{2}{\pi}\left[\arccos\left(\frac{f}{f_c}\right) - \frac{f}{f_c}\sqrt{1 - \left(\frac{f}{f_c}\right)^2}\right]$$

其中截止频率 $f_c = \frac{1}{\lambda \cdot \text{f-number}}$。

### 1.3 光学传递函数 (OTF)

$$OTF(f_x, f_y) = \mathcal{F}\{PSF(x, y)\}$$

OTF 一般为复数，模长为 MTF，相位为相位传递函数 (PTF)。

### 1.4 Strehl 比

$$S = \frac{I_{actual}(0,0)}{I_{ideal}(0,0)} \approx e^{-(2\pi \sigma_W / \lambda)^2}$$

其中 $\sigma_W$ 为波前畸变 RMS 值。马雷准则：$S > 0.8$ 时系统接近衍射极限。

## 2. Zernike 像差多项式

### 2.1 定义

波前畸变 $W(r, \theta)$ 可展开为 Zernike 多项式级数：

$$W(r, \theta) = \sum_{n,m} a_{nm} Z_n^m(r, \theta)$$

Zernike 多项式 $Z_n^m(r, \theta) = R_n^m(r) \cdot \Theta_m(\theta)$，其中径向部分：

$$R_n^m(r) = \sum_{k=0}^{(n-m)/2} \frac{(-1)^k (n-k)!}{k! \left(\frac{n+m}{2}-k\right)! \left(\frac{n-m}{2}-k\right)!} r^{n-2k}$$

方位部分：

$$\Theta_m(\theta) = \begin{cases} \cos(m\theta), & m > 0 \\ \sin(|m|\theta), & m < 0 \\ 1, & m = 0 \end{cases}$$

### 2.2 常见低阶 Zernike 项

| 索引 | 符号 | 名称 | 物理意义 |
|------|------|------|---------|
| $Z_0^0$ | 均匀相位 | 活塞项 | 整体相位偏移，不影响成像 |
| $Z_1^{-1}, Z_1^1$ | 倾斜 | 像平移 | 光轴倾斜 |
| $Z_2^0$ | 定焦 | 折射度不匹配 | 焦面位置偏移 |
| $Z_2^{-2}, Z_2^2$ | 散光 | 切面/弯面焦差 | 点成像为线 |
| $Z_3^{-1}, Z_3^1$ | 彗差 | 离轴像拖尾 | 视场依赖的像差 |
| $Z_3^0$ | 三阶球差 | 轴上焦点漂移 | 大光圈下像质下降 |
| $Z_4^0$ | 四阶球差 | 高阶球像差 | 宽视场系统关注 |

### 2.3 正交性

Zernike 多项式在单位圆上正交：

$$\int_0^1 \int_0^{2\pi} Z_n^m(r,\theta) Z_{n'}^{m'}(r,\theta) \, r \, dr \, d\theta = \frac{\pi}{n+1} \delta_{nn'} \delta_{mm'}$$

这使得像差系数可独立提取，便于波前重建和补偿。

## 3. 像差分析与校正

### 3.1 Seidel 五像差

第三阶（Seidel）像差包括球像差、彗差、散光、场曲、畸变。各像差对波前的贡献：

- **球像差**：$W \propto \rho^4$，与视场无关
- **彗差**：$W \propto H \rho^3 \cos\theta$，随视场线性增加
- **散光**：$W \propto H^2 \rho^2 \cos^2\theta$，随视场平方增加
- **场曲**：$W \propto H^2 \rho^2$，像面弯曲
- **畸变**：$W \propto H^3 \rho \cos\theta$，几何畸变，不影响像质

### 3.2 像差校正策略

| 像差 | 校正方法 |
|------|---------|
| 球像差 | 非球面透镜、组合透镜、孔径限制 |
| 彗差 | 对称结构、彗差校正透镜 |
| 散光 | 柱面透镜、对称结构 |
| 场曲 | 平场透镜、场面场镜 |
| 畸变 | 对称结构、软件数字校正 |
| 色差 | 消色差透镜、超低色散玻璃 |

## 4. 光学系统容差分析

### 4.1 容差分析目的

制造和装配中不可避免存在误差：
- 曲率半径误差 $\Delta R$
- 中心厚度误差 $\Delta d$
- 折射率误差 $\Delta n$
- 镜片偏心 $\Delta e$
- 镜片倾斜 $\Delta \alpha$
- 像面位置误差 $\Delta z$

容差分析评估这些误差对 MTF、Strehl 比、光斑径的影响，指导制造精度要求。

### 4.2 灵敏度分析

灵敏度定义为性能指标对制造参数的偏导数：

$$S_i = \frac{\partial \text{Performance}}{\partial p_i}$$

灵敏度高的参数需要更严格的制造公差。

### 4.3 统计容差分析

假设各制造误差服从正态分布，采用 RSS（Root Sum Square）法：

$$\sigma_{\text{total}} = \sqrt{\sum_{i} \left(\frac{\partial \text{Performance}}{\partial p_i} \sigma_i\right)^2}$$

或采用蒙特卡洛模拟，生成大量误差组合，统计产良率。

### 4.4 装配补偿

通过调整镜片间距、倾角、像面位置等自由度，补偿制造误差带来的性能退化。常用补偿自由度：
- 镜片轴向位移
- 镜片倾斜
- 像面倾斜/位移

## 5. 光学设计流程

1. **需求分析**：视场、焦距、F 数、波长范围、像面尺寸、成像质量指标
2. **初始结构**：选用基础类型（双光差、三色差、高斯、反射等）
3. **初级优化**：调整曲率半径、间距，使首像质达标
4. **自动优化**：使用 damped least squares 等算法，最小化像差代价函数
5. **容差分析**：评估制造误差影响，确定公差要求
6. **输出文档**：加工图纸、装配指南、性能报告

## 6. 常用光学系统类型

| 系统 | 特征 | 应用 |
|------|------|------|
| 双光差透镜 | 校正球差和彗差，结构简单 | 相机镜头、投影镜头 |
| 三色差透镜 | 校正球差、彗差、色差 | 显微镜物镜、高端摄影 |
| 高斯透镜 | 对称结构，畸变小 | 照相镜头、扫描镜头 |
| 反射系统 | 无色差，适合红外/紫外 | 天文望远镜、激光腔 |
| 折反射系统 | 结构紧凑，消色差好 | 施密特-卡塞格林望远镜 |
| 共轭系统 | 物像共轭，对称设计 | 1:1 成像、光刻 |

---

*参考文献：Smith (2008), Welford (1986), Mahajan (2013)*