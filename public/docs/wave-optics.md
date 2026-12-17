---
title: 波动光学：麦克斯韦方程组与傅里叶光学
subtitle: 从电磁场理论到光波传播，含相干理论与全息术基础
category: wave
level: phd
tags: ["波动光学", "麦克斯韦方程组", "亥姆霍兹方程", "傅里叶光学", "相干理论", "全息术"]
lastUpdated: 2026-12-17
references: ["Goodman, Introduction to Fourier Optics", "Jackson, Classical Electrodynamics", "Goodman, Statistical Optics"]
---

# 波动光学：麦克斯韦方程组与傅里叶光学

## 1. 麦克斯韦方程组与光波

在无源、无电荷的均匀各向同性介质中，麦克斯韦方程组为：

$$\begin{aligned}
\nabla \cdot \mathbf{E} &= 0 \\
\nabla \cdot \mathbf{B} &= 0 \\
\nabla \times \mathbf{E} &= -\frac{\partial \mathbf{B}}{\partial t} \\
\nabla \times \mathbf{H} &= \frac{\partial \mathbf{D}}{\partial t}
\end{aligned}$$

其中 $\mathbf{D} = \varepsilon \mathbf{E}$，$\mathbf{B} = \mu \mathbf{H}$。

对法拉第定律两边取旋度，利用向量恒等式 $\nabla \times (\nabla \times \mathbf{E}) = \nabla(\nabla \cdot \mathbf{E}) - \nabla^2 \mathbf{E}$，得电场的波动方程：

$$\nabla^2 \mathbf{E} - \varepsilon\mu \frac{\partial^2 \mathbf{E}}{\partial t^2} = 0$$

对于单色光波 $\mathbf{E}(\mathbf{r}, t) = \mathbf{E}(\mathbf{r}) e^{-i\omega t}$，得亥姆霍兹方程：

$$\nabla^2 \mathbf{E} + k^2 \mathbf{E} = 0, \quad k = \frac{\omega}{c} = \frac{2\pi n}{\lambda}$$

## 2. 平面波与球面波

### 2.1 平面波

$$\mathbf{E}(\mathbf{r}, t) = \mathbf{E}_0 e^{i(\mathbf{k} \cdot \mathbf{r} - \omega t)}$$

其中 $\mathbf{k}$ 为波矢，$|\mathbf{k}| = k = 2\pi n / \lambda$。平面波的相位面为平面，能量沿 $\mathbf{k}$ 方向传播。

### 2.2 球面波

点光源产生的球面波：

$$E(r, t) = \frac{E_0}{r} e^{i(kr - \omega t)}$$

振幅随距离 $r$ 反比衰减，符合能量守恒。

## 3. 菲涅耳-基尔霍夫衍射积分

光波从孔口 $\Sigma$ 传播到观察点 $P$ 的场分布：

$$E(P) = \frac{1}{i\lambda} \iint_{\Sigma} E(Q) \frac{e^{ikr}}{r} \cos(\mathbf{n}, \mathbf{r}) \, dS$$

其中 $r = |P - Q|$，$\mathbf{n}$ 为孔口法线。

### 3.1 菲涅耳近似

当观察距离远大于孔口尺寸时，可将 $r$ 展开并保留二阶项：

$$r \approx z + \frac{(x - \xi)^2 + (y - \eta)^2}{2z}$$

菲涅耳衍射积分：

$$E(x, y) = \frac{e^{ikz}}{i\lambda z} \iint E(\xi, \eta) e^{i\frac{k}{2z}[(x-\xi)^2 + (y-\eta)^2]} \, d\xi \, d\eta$$

### 3.2 夫琅禾费近似（远场）

当 $z \to \infty$ 时，衍射图样是孔口场分布的傅里叶变换：

$$E(x_f, y_f) \propto \mathcal{F}\{E(\xi, \eta)\}\bigg|_{f_x = \frac{x_f}{\lambda z}, f_y = \frac{y_f}{\lambda z}}$$$

## 4. 透镜的傅里叶变换性质

透镜后焦面上的场分布是入射面场分布的傅里叶变换（忽略二次相位因子）：

$$E_f(x_f, y_f) = \frac{e^{ikf}}{i\lambda f} \iint E_i(x, y) e^{-i\frac{2\pi}{\lambda f}(x x_f + y y_f)} \, dx \, dy$$

这构成了空间滤波、光学信息处理、4f 系统的理论基础。

## 5. 相干理论

### 5.1 复互函数

光场在不同时刻的相关性由复互函数描述：

$$\Gamma(\tau) = \langle E^*(t) E(t + \tau) \rangle$$

相干度：

$$|\gamma(\tau)| = \frac{|\Gamma(\tau)|}{\Gamma(0)}$$

### 5.2 相干时间与相干长度

$$\tau_c = \frac{1}{\Delta\nu}, \quad L_c = c \tau_c = \frac{\lambda^2}{\Delta\lambda}$$

其中 $\Delta\nu$ 为光源频率线宽，$\Delta\lambda$ 为波长线宽。

### 5.3 范希特-泽尼克定理

光源的空间相干度与其强度分布的傅里叶变换成正比。这是干涉仪测量恒星角直径的理论基础。

## 6. 全息术基础

### 6.1 记录过程

物光波 $E_o$ 与参考光波 $E_r$ 在感光材料上干涉，记录强度：

$$I = |E_o + E_r|^2 = |E_o|^2 + |E_r|^2 + E_o E_r^* + E_o^* E_r$$

### 6.2 再现过程

用参考光 $E_r$ 照射全息片，透射场为：

$$E_t = t \cdot I \cdot E_r$$

其中 $t$ 为透过率。展开后包含原物光波 $E_o$ 的重现项，实现三维成像。

## 7. 空间频率与衍射极限

### 7.1 空间频率

物体的空间频率 $f_x, f_y$ 与衍射角 $\theta$ 关系：

$$f_x = \frac{\sin\theta_x}{\lambda}, \quad f_y = \frac{\sin\theta_y}{\lambda}$$

### 7.2 瑞利分辨标准

两个点光源可分辨的条件：

$$\theta_{\min} = 1.22 \frac{\lambda}{D}$$

其中 $D$ 为光学系统孔径直径。

---

*参考文献：Goodman (2005), Jackson (1998), Goodman (2000)*