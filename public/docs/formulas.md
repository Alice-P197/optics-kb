---
title: 光学核心公式手册
subtitle: 几何光学、物理光学、波动光学核心公式速查与推导
category: formulas
level: phd
tags: ["公式", "斯涅尔定律", "衍射极限", "菲涅耳反射", "Zernike", "MTF"]
lastUpdated: 2026-12-17
references: []
---

# 光学核心公式手册

本文档收录光学设计与仿真中最常用的核心公式，含推导过程与适用条件，适用于研究生及以上读者。

---

## 一、几何光学公式

### 1.1 斯涅尔定律（折射定律）

$$n_1 \sin\theta_1 = n_2 \sin\theta_2$$

- $n_1, n_2$：两种介质折射率
- $\theta_1, \theta_2$：入射角、折射角（相对法线）

**适用条件**：各向同性介质，光线穿过平面或球面界面。

### 1.2 全反射临界角

$$\theta_c = \arcsin\left(\frac{n_2}{n_1}\right), \quad n_1 > n_2$$

当入射角 $\theta_1 > \theta_c$ 时，发生全反射，反射率为 100%。

### 1.3 薄透镜成像公式

$$\frac{1}{u} + \frac{1}{v} = \frac{1}{f}$$

- $u$：物距，符号规范：实物为正
- $v$：像距，实像为正，虚像为负
- $f$：焦距，凸透镜为正，凹透镜为负

### 1.4 横放大率

$$m = -\frac{v}{u} = \frac{h'}{h}$$

- $m < 0$：倒立像
- $m > 0$：正立像
- $|m| > 1$：放大像
- $|m| < 1$：缩小像

### 1.5 球面镜公式

$$\frac{1}{u} + \frac{1}{v} = \frac{2}{R} = \frac{1}{f}, \quad f = \frac{R}{2}$$

### 1.6 透镜制造公式（厚透镜）

$$\frac{1}{f} = (n-1)\left(\frac{1}{R_1} - \frac{1}{R_2} + \frac{(n-1)d}{n R_1 R_2}\right)$$

- $R_1, R_2$：两表面曲率半径（光心右侧为正）
- $d$：透镜中心厚度
- $n$：透镜材料折射率

### 1.7 数值孔径

$$NA = n \sin\theta$$

- $n$：物空间介质折射率
- $\theta$：半夹角

### 1.8 光程

$$L = \int_A^B n(\mathbf{r}) \, ds$$

---

## 二、物理光学公式

### 2.1 波动方程（单色光）

$$\nabla^2 \mathbf{E} + k^2 \mathbf{E} = 0, \quad k = \frac{2\pi n}{\lambda} = \frac{\omega}{c}$$

### 2.2 双缝干涉

**明纹条件**：

$$d \sin\theta = k\lambda, \quad k = 0, \pm 1, \pm 2, \dots$$

**条纹间距**：

$$\Delta x = \frac{\lambda L}{d}$$

- $d$：双缝间距
- $L$：屏至双缝距离

### 2.3 薄膜干涉（正入射）

**光强增强（亮纹）**：

$$2nt = \left(k + \frac{1}{2}\right)\lambda$$

**光强减弱（暗纹）**：

$$2nt = k\lambda$$

- $n$：薄膜折射率
- $t$：薄膜厚度

### 2.4 单缝衍射

**强度分布**：

$$I(\theta) = I_0 \left(\frac{\sin\beta}{\beta}\right)^2, \quad \beta = \frac{\pi a \sin\theta}{\lambda}$$

**第一暗纹位置**：

$$a \sin\theta = \lambda$$

- $a$：缝宽

### 2.5 光栅方程

$$d(\sin\theta_i + \sin\theta_d) = k\lambda$$

**分辨率**：

$$R = \frac{\lambda}{\Delta\lambda} = kN$$

- $d$：栅常
- $N$：缝数
- $k$：衍射级数

### 2.6 布儒斯特定律

$$\tan\theta_B = \frac{n_2}{n_1}$$

在布儒斯特角入射时，反射光完全偏振，振动方向垂直于入射面。

### 2.7 马吕斯定律

$$I = I_0 \cos^2\theta$$

线偏振光通过偏振片后透射强度，$\theta$ 为偏振方向与透射轴夹角。

### 2.8 相干长度

$$L_c = c \tau_c = \frac{\lambda^2}{\Delta\lambda}$$

---

## 三、波动光学公式

### 3.1 菲涅耳-基尔霍夫积分

$$E(P) = \frac{1}{i\lambda} \iint_{\Sigma} E(Q) \frac{e^{ikr}}{r} \cos(\mathbf{n}, \mathbf{r}) \, dS$$

### 3.2 菲涅耳近似衍射

$$E(x, y) = \frac{e^{ikz}}{i\lambda z} \iint E(\xi, \eta) e^{i\frac{k}{2z}[(x-\xi)^2 + (y-\eta)^2]} \, d\xi \, d\eta$$

### 3.3 透镜傅里叶变换

$$E_f(x_f, y_f) \propto \mathcal{F}\{E_i(x, y)\}\bigg|_{f_x = \frac{x_f}{\lambda f}, f_y = \frac{y_f}{\lambda f}}$$

### 3.4 空间频率

$$f_x = \frac{\sin\theta_x}{\lambda}, \quad f_y = \frac{\sin\theta_y}{\lambda}$$

### 3.5 复互函数与相干度

$$\Gamma(\tau) = \langle E^*(t) E(t+\tau) \rangle$$

$$|\gamma(\tau)| = \frac{|\Gamma(\tau)|}{\Gamma(0)}$$

---

## 四、光学设计公式

### 4.1 点扩散函数 (PSF)

衍射极限下的圆孔 Airy 斑：

$$I(\rho) = I_0 \left[\frac{2J_1(k a \rho / f)}{k a \rho / f}\right]^2$$

- $J_1$：第一类第一种贝塞尔函数
- $a$：瞳孔半径
- $f$：焦距

### 4.2 调制传递函数 (MTF)

$$MTF(f) = \frac{C_{image}(f)}{C_{object}(f)}$$

衍射极限圆瞳孔 MTF：

$$MTF(f) = \frac{2}{\pi}\left[\arccos\left(\frac{f}{f_c}\right) - \frac{f}{f_c}\sqrt{1 - \left(\frac{f}{f_c}\right)^2}\right]$$

其中 $f_c = \frac{1}{\lambda (f\text{-number})}$ 为截止频率。

### 4.3 光学传递函数 (OTF)

$$OTF(f) = \mathcal{F}\{PSF\}$$

OTF 一般为复数，模长为 MTF，相位为相位传递函数 (PTF)。

### 4.4 Strehl 比

$$S = \frac{I_{actual}(0,0)}{I_{diffraction-limited}(0,0)} \approx e^{-(2\pi \sigma_W / \lambda)^2}$$

- $\sigma_W$：波前畸变 RMS 值

当 $S > 0.8$ 时，系统接近衍射极限（马雷准则）。

### 4.5 波前畸变 RMS

$$\sigma_W = \sqrt{\langle W^2 \rangle - \langle W \rangle^2}$$

### 4.6 Zernike 多项式

波前畸变展开：

$$W(r, \theta) = \sum_{n,m} a_{nm} Z_n^m(r, \theta)$$

其中 $Z_n^m$ 为 Zernike 多项式，$a_{nm}$ 为像差系数。

常见低阶项：
- $Z_2^0$：定焦（球像差相关）
- $Z_3^{-1}, Z_3^1$：彗差
- $Z_2^{-2}, Z_2^2$：散光
- $Z_4^0$：球像差

---

## 五、光探测与辐射量学

### 5.1 光通量

$$\Phi = \int_A E \, dA$$

### 5.2 光照度

$$E = \frac{d\Phi}{dA}$$

### 5.3 光度

$$L = \frac{d^2\Phi}{dA \, d\Omega \cos\theta}$$

### 5.4 反平方定律

$$E = \frac{I}{r^2}$$

### 5.5 拉姆伯特定律

$$E = \frac{I \cos\theta}{r^2}$$

---

## 六、常用光学常数

| 常数 | 符号 | 数值 | 单位 |
|------|------|------|------|
| 光速 | $c$ | $2.99792458 \times 10^8$ | m/s |
| 真空介电常数 | $\varepsilon_0$ | $8.854 \times 10^{-12}$ | F/m |
| 真空磁导率 | $\mu_0$ | $4\pi \times 10^{-7}$ | H/m |
| 真空阻抗 | $Z_0$ | $376.73$ | $\Omega$ |

### 可见光波长范围

- 红光：620–750 nm
- 黄光：570–590 nm
- 绿光：495–570 nm
- 蓝光：450–495 nm
- 紫光：380–450 nm

---

*注：本公式手册持续更新，所有公式均来自标准光学教材（Born & Wolf, Hecht, Goodman 等）*