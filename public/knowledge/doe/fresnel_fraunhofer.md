---
title: 菲涅尔与夫琅禾费衍射：近似条件、实现与判据
category: doe
tags: [菲涅尔衍射, 夫琅禾费衍射, 菲涅尔数, 远场条件, 圆孔衍射, Airy斑, 衍射计算]
summary: 给出菲涅尔/夫琅禾费近似的适用判据与 FFT 实现，说明近场环状过渡到远场 Airy 斑的定量规律，并列出常见误用场景。
credibility: high
sources:
  - title: Fresnel diffraction (Wikipedia)
    url: https://en.wikipedia.org/wiki/Fresnel_diffraction
  - title: Fraunhofer diffraction (Wikipedia)
    url: https://en.wikipedia.org/wiki/Fraunhofer_diffraction
  - title: Airy disk (Wikipedia)
    url: https://en.wikipedia.org/wiki/Airy_disk
---

## 原理

标量衍射的菲涅尔（傍轴、二次相位）近似：

$$
U(x',y';z)=\frac{e^{ikz}}{i\lambda z}e^{i\frac{k}{2z}(x'^2+y'^2)}
\iint U(x,y;0)\,e^{i\frac{k}{2z}(x^2+y^2)}\,e^{-i\frac{2\pi}{\lambda z}(xx'+yy')}\,\mathrm{d}x\,\mathrm{d}y
$$

其传递函数形式（"双 FFT 菲涅尔"）：

$$
H_F(f_x,f_y)=e^{ikz}\exp\!\left[-i\pi\lambda z\,(f_x^2+f_y^2)\right]
$$

当 $z$ 足够大、二次相位项可忽略时退化为**夫琅禾费**（远场）近似：

$$
U(x',y')\propto \mathrm{FFT}\{U_0\}\Big|_{f_x=x'/(\lambda z),\,f_y=y'/(\lambda z)}
$$

采样关系：远场每像素对应 $\Delta x' = \lambda z/(N\Delta x)$。

**判据**用菲涅尔数

$$
N_F=\frac{a^2}{\lambda z}
$$

$a$ 为孔径特征半径。$N_F\gg1$ 近场（可见同心环），$N_F\ll1$ 远场（Airy 斑），工程上常用
$z>10a^2/\lambda$（即 $N_F<0.1$）作为远场条件。圆孔远场第一暗环半径

$$
r_{\text{Airy}}=1.22\,\frac{\lambda z}{D}=1.22\,\lambda F_\#\quad(D=2a)
$$

## 设计方法/流程

1. 计算 $N_F$，判断该用菲涅尔、夫琅禾费还是角谱（$N_F\approx1$ 的过渡区最易出错，
   建议直接用角谱）。
2. 菲涅尔 TF 实现：`FFT → 乘 H_F → IFFT`，注意 $z$ 不宜过大（否则 $H_F$ 出现相位混叠，
   判据与角谱同：$z\lesssim Nd^2/\lambda$）。
3. 夫琅禾费实现：单次 FFT 即可；若同时需要绝对相位，补 $e^{ik(x'^2+y'^2)/(2z)}$ 因子。
4. 校验：与角谱在小 $N_F$ 情况下比较相关系数（应 >0.99）；检查 Airy 半径误差 <10%。

## 关键参数与量级

| 场景 | $a$ | $\lambda$ | $z$ | $N_F$ | 现象 |
|---|---|---|---|---|---|
| 激光腔镜近场 | 0.5 mm | 633 nm | 5 mm | 79 | 强菲涅尔环 |
| 过渡区 | 0.5 mm | 633 nm | 0.4 m | 1 | 环→斑过渡 |
| 远场 | 0.5 mm | 633 nm | 7.9 m | 0.05 | Airy 斑 |
| 圆孔 Airy 半径（上例远场） | — | — | — | — | 6.1 mm |

代码参考：`code/fresnel_propagation.py`（菲涅尔 TF、夫琅禾费、$N_F$ 判据与自检：Airy
半径 6.25 mm vs 理论 6.10 mm，与角谱相关系数 0.99999）。

![圆孔衍射：z=0.05 m → 0.5 m → 5 m 的近场环到远场斑（由 code/fresnel_propagation.py 生成）](../_assets/code_fresnel.png)

**工程算例**：激光雷达用 1 mm 光斑、905 nm 激光，$a=0.5$ mm。$z=10$ m 处
$N_F=a^2/(\lambda z)=27.6\gg1$，必须用菲涅尔（近场）计算；若探测器放在 3 m 处
$N_F=0.092<0.1$，可直接用夫琅禾费公式，远场采样 $\Delta x'=\lambda z/(N\Delta x)$：
$N$=1024、$\Delta x$=2 µm 时每像素 1.33 mm，Airy 半径 6.6 mm 只占 5 个像素 ——
这时要把 $N$ 加大或用更密采样，否则 Airy 斑会被算成"几个亮点"。

## 常见问题

* **把菲涅尔近似用到高 NA**：傍轴条件要求 $\mathrm{NA}\lesssim0.3$，否则焦斑与旁瓣失真。
* **夫琅禾费公式里忘了采样标定**，导致算出的衍射角与实测差一倍：务必用
  $\Delta x'=\lambda z/(N\Delta x)$ 换算。
* **远场图样出现"十字"或方框**：窗口截断造成的衍射，加大窗口或加吸收窗。
* **$z$ 太小仍用夫琅禾费**：会得到"没有衍射"的假象。
* **相位不连续/条纹**：$z$ 超过无混叠距离，$H_F$ 相位卷绕。

**适用边界**：菲涅尔近似的两个前提是傍轴（$\mathrm{NA}\lesssim0.3$）与二次相位近似
（$z^3\gg\pi a^4/(4\lambda)$）。前者不满足时焦斑形状与旁瓣都会算错，应改用角谱或
矢量衍射；后者不满足（极近距离、大孔径）时二次相位展开误差大，同样回到角谱。
夫琅禾费近似还额外要求"观察面在无穷远"，实际用透镜做傅里叶变换时要注意**透镜孔径**
会截断高频，得到的是"透镜后的傅里叶谱"而不是理想的无限大孔径远场。

**实践清单**：

1. 先算菲涅尔数判断近场还是远场，过渡区一律用角谱避免踩坑；
2. 远场图样一定要按波长乘距离除以采样窗口换算坐标，否则衍射角会算错一倍；
3. 窗口要留足边距，截断会产生十字形衍射伪影；
4. 用透镜做傅里叶变换时记住透镜口径就是新的孔径限制；
5. 与角谱结果交叉验证相关系数，低于零点九九就说明近似已失效。

还有一个常见困惑：为什么用透镜观察到的衍射图样与按距离算的远场图样尺寸不一致。
原因是透镜把"无穷远处的远场"搬到了焦面，尺寸由焦距决定而不是由传播距离决定，
换算关系变成像面坐标等于波长乘焦距乘空间频率。若在透镜后继续传播，则图样会按
新的距离再次放大或缩小。分清这三种几何关系，才能把测量结果与仿真对上。

## 参考来源

1. Wikipedia, *Fresnel diffraction* — https://en.wikipedia.org/wiki/Fresnel_diffraction
2. Wikipedia, *Fraunhofer diffraction* — https://en.wikipedia.org/wiki/Fraunhofer_diffraction
3. Wikipedia, *Airy disk* — https://en.wikipedia.org/wiki/Airy_disk
4. Wikipedia, *Diffraction* — https://en.wikipedia.org/wiki/Diffraction
