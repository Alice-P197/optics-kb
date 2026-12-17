---
title: 光学仿真：光线追踪与波前传播
subtitle: Zemax/Code V/OpticStudio 仿真方法与 Optiland 交叉验证
category: simulation
level: phd
tags: ["光学仿真", "光线追踪", "波前传播", "Zemax", "OpticStudio", "Optiland", "交叉验证"]
lastUpdated: 2026-12-17
references: ["Zemax OpticStudio User Manual", "Code V Reference Guide", "Optiland Documentation"]
---

# 光学仿真：光线追踪与波前传播

## 1. 顺序光线追踪（Sequential Ray Tracing）

### 1.1 基本原理

顺序光线追踪假设光线按已知表面序列传播，每个表面求解光线与表面的交点，根据斯涅尔定律计算折射/反射方向。

**光线参数化表示**：

$$\mathbf{r}(t) = \mathbf{r}_0 + t \cdot \mathbf{d}$$

其中 $\mathbf{r}_0$ 为起点，$\mathbf{d}$ 为单位方向向量，$t$ 为传播距离。

### 1.2 表面求交

球面表面方程：

$$(x - x_c)^2 + (y - y_c)^2 + (z - z_c)^2 = R^2$$

将光线参数代入球面方程，求解二次方程得到交点。

### 1.3 折射与反射

入射光线方向 $\mathbf{d}_i$，表面法线 $\mathbf{n}$，折射率 $n_1, n_2$：

**折射方向**（向量形式）：

$$\mathbf{d}_t = \frac{n_1}{n_2}\mathbf{d}_i + \left(\frac{n_1}{n_2}(\mathbf{d}_i \cdot \mathbf{n}) - \sqrt{1 - \left(\frac{n_1}{n_2}\right)^2(1 - (\mathbf{d}_i \cdot \mathbf{n})^2)}\right)\mathbf{n}$$

**全反射条件**：

$$\left(\frac{n_1}{n_2}\right)^2(1 - (\mathbf{d}_i \cdot \mathbf{n})^2) > 1$$

### 1.4 光路追迹流程

1. 从物点发出光线，设定初始位置和方向
2. 计算光线与下一个表面的交点
3. 计算表面法线
4. 根据斯涅尔定律计算折射方向
5. 更新光线位置和方向
6. 重复直到像面
7. 汇聚分析：光斑图、PSF、MTF

## 2. 非顺序光线追踪（Non-Sequential Ray Tracing）

非顺序追踪允许光线多次反射、散射、吸收，适用于：
- 杂散光分析（Stray Light）
- 照明系统设计
- 探测器响应模拟
- 双反射系统

## 3. 波前传播仿真

### 3.1 角谱法

光波在自由空间传播可用角谱法：

$$E(x, y, z) = \mathcal{F}^{-1}\left\{\mathcal{F}\{E(x, y, 0)\} \cdot H(f_x, f_y, z)\right\}$$

其中传递函数：

$$H(f_x, f_y, z) = e^{i2\pi z \sqrt{\frac{1}{\lambda^2} - f_x^2 - f_y^2}}$$

### 3.2 菲涅耳衍射积分法

近距离传播：

$$E(x, y, z) = \frac{e^{ikz}}{i\lambda z} \iint E(\xi, \eta, 0) e^{i\frac{k}{2z}[(x-\xi)^2 + (y-\eta)^2]} \, d\xi \, d\eta$$

### 3.3 传递函数法

适用于远场传播，计算效率高。

## 4. 主流仿真软件对比

| 软件 | 开发商 | 顺序追踪 | 非顺序追踪 | 波前传播 | 特点 |
|------|--------|---------|-----------|---------|------|
| Zemax OpticStudio | Ansys | ✅ | ✅ | ✅ | 行业标准，优化算法强大 |
| Code V | Synopsys | ✅ | ✅ | ⚠️ | 初级设计能力强，优化算法优秀 |
| Optiland | 开源 | ✅ | ❌ | ❌ | Python 实现，适合交叉验证 |
| RayOptics | 开源 | ✅ | ❌ | ❌ | Python 实现，光学设计 |
| TracePro | Lambda Research | ❌ | ✅ | ❌ | 非顺序追踪，照明系统 |
| FRED | Photon Engineering | ❌ | ✅ | ✅ | 偏振跟踪，激光系统 |
| VirtualLab Fusion | LightTrans | ❌ | ❌ | ✅ | 基于场的仿真，微纳米光学 |

## 5. 仿真流程（以 OpticStudio 为例）

### 5.1 建立镜头文件

输入表面数据：
- 曲率半径
- 表面间距
- 玻璃材料
- 光圈位置和直径

### 5.2 设置视场与波长

定义成像视场点和工作波长（如 F、d、C 线）。

### 5.3 光线追迹

计算光线路径，生成光束图。

### 5.4 像质评估

- 点扩散函数 (PSF)
- 调制传递函数 (MTF)
- 光斑图 (Spot Diagram)
- 歪曲失真

### 5.5 优化

使用自动优化工具调整曲率、间距等，最小化像差代价函数。

### 5.6 容差分析

模拟加工误差，评估产良率。

## 6. 交叉验证：Zemax 与 Optiland

### 6.1 验证指标

| 指标 | 说明 |
|------|------|
| EFL | 等效焦距 |
| F 数 | 相对孔径 |
| 工作 F 数 | 实际成像时的相对孔径 |
| 后焦距 | 最后表面到像面距离 |

### 6.2 验证步骤

1. 在 Zemax 中建立相同的顺序处方（ZMX 文件）
2. 导出处方数据：曲面、光圈、视场、波长、玻璃目录
3. 在 Optiland 中构建相同模型
4. 比较 EFL、F 数、工作 F 数
5. 审计表面参数、玻璃折射率、索引

### 6.3 关键检查点

- 玻璃目录一致性（同一玻璃在不同软件中的索引可能略有差异）
- 空气间距定义
- 光圈位置和直径
- 视场定义方式（角度 vs 对象高度）

### 6.4 可接受误差范围

| 指标 | 可接受差异 |
|------|-----------|
| EFL | < 0.1% |
| F 数 | < 0.5% |
| 后焦距 | < 0.1% |

## 7. 优化算法

### 7.1 阻尼最小二乘法（Damped Least Squares, DLS）

最小化代价函数：

$$\chi^2 = \sum_i w_i (y_i - y_i^*)^2$$

其中 $w_i$ 为权重，$y_i$ 为当前值，$y_i^*$ 为目标值。

### 7.2 遗传算法

适用于全局优化，避免局部最小值。

### 7.3 人工蜂群算法

适用于多参数优化，收敛速度快。

## 8. 仿真最佳实践

1. **从简单结构开始**：先建立基础结构，再逐步复杂化
2. **逐步优化**：先优化少数参数，再逐步增加优化变量
3. **检查收敛性**：确保优化结果稳定
4. **容差分析**：在最终设计前进行容差分析
5. **多波长分析**：确保在整个工作波长范围内性能一致
6. **交叉验证**：使用至少两款软件验证关键结果

---

*参考文献：Zemax OpticStudio Manual, Code V Reference, Optiland Documentation*