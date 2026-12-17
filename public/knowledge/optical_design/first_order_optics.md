---
title: 一阶光学与光线矩阵：近轴成像的代数框架
category: optical_design
tags: [一阶光学, 近轴近似, 光线矩阵, ABCD, 主平面, 光焦度, 望远镜, 成像公式]
summary: 用 2×2 光线矩阵统一描述透镜、传播与系统组合，给出主平面、光焦度与常见系统的 ABCD 矩阵，以及矩阵法的适用边界。
credibility: high
sources:
  - title: Ray transfer matrix analysis (Wikipedia)
    url: https://en.wikipedia.org/wiki/Ray_transfer_matrix_analysis
  - title: Cardinal point (optics)（编入 Lens 条目）
    url: https://en.wikipedia.org/wiki/Lens
  - title: Paraxial approximation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Paraxial_approximation
  - title: Focal length (Wikipedia)
    url: https://en.wikipedia.org/wiki/Focal_length
---

## 原理

近轴（paraxial）近似下，光线状态用高度 $y$ 与角度 $u$ 表示，传播与折射都是线性变换：

$$
\begin{pmatrix}y_2\\u_2\end{pmatrix}=
\mathbf M\begin{pmatrix}y_1\\u_1\end{pmatrix},\qquad
\mathbf M=\begin{pmatrix}A&B\\C&D\end{pmatrix},\quad \det\mathbf M=\frac{n_1}{n_2}
$$

常用矩阵：

* **自由传播 $d$**：$\begin{pmatrix}1&d\\0&1\end{pmatrix}$
* **薄透镜/球面折射（光焦度 $\phi$）**：$\begin{pmatrix}1&0\\-\phi&1\end{pmatrix}$，
  球面折射 $\phi=(n_2-n_1)/R$
* **镜子**：等效于 $\phi=-2/R$ 的薄透镜（并反向传播）

**系统组合**：$\mathbf M_{total}=\mathbf M_N\cdots\mathbf M_2\mathbf M_1$（右乘顺序）。

**主平面与焦距**由总矩阵读出：

$$
f=-\frac{1}{C},\qquad
\text{后主面距末面}=\frac{1-A}{C},\qquad
\text{前主面距首面}=\frac{D-1}{C}
$$

**成像条件**：物在 $z$、像在 $z'$ 时要求 $B=0$，此时放大率 $m=A$。

**光焦度（thin lens 组合）**：

$$
\phi=\phi_1+\phi_2-d\,\phi_1\phi_2
\;\Longleftrightarrow\;
\frac{1}{f}=\frac{1}{f_1}+\frac{1}{f_2}-\frac{d}{f_1f_2}
$$

**望远镜**：$\mathbf M=\begin{pmatrix}-f_2/f_1&0\\0&-f_1/f_2\end{pmatrix}$（角放大 $f_1/f_2$）。

## 设计方法/流程

1. **建立系统矩阵**：按光路顺序写各元件矩阵，连乘。
2. **求一阶量**：$f$、主平面、后焦距（BFL）、像距。
3. **找光阑与光瞳**：把光阑通过其前后系统成像到物/像空间（见光阑条目）。
4. **算视场与像高**：$y'=f\tan\theta$（或有限共轭下 $m=y'/y$）。
5. **校核**：用真实光线追迹验证近轴结果（小孔径下应一致）。
6. **进入像差设计**：一阶量确定后再优化像差（见 Seidel 条目）。

## 关键参数与量级

| 系统 | 矩阵/一阶量 | 说明 |
|---|---|---|
| 薄透镜 | $C=-\phi$ | $\phi=1/f$ |
| 两薄透镜间距 $d$ | $\phi=\phi_1+\phi_2-d\phi_1\phi_2$ | $d=f_1+f_2$ 时为望远镜 |
| 厚透镜 | 需用面-by-面矩阵 | 主平面可落在透镜外 |
| 球面折射 | $\phi=(n_2-n_1)/R$ | 符号约定决定正负 |
| 近轴适用 | $\mathrm{NA}<0.3$ | 高 NA 需真实/矢量追迹 |

**工程算例**：两片 $f_1$=100 mm、$f_2$=50 mm 的薄透镜相距 30 mm，等效焦距
$f=f_1f_2/(f_1+f_2-d)=5000/120=41.7$ mm；后主面距 L2 为
$-f d/f_1=-12.5$ mm（在 L2 前方 12.5 mm 处）。若直接把两片当成"100 和 50 串联"，
会误算成 33 mm —— 差 25%。这个例子说明：**间隔不可忽略时，必须用矩阵而不是焦距
倒数相加**。

## 常见问题

* **符号约定不统一**：不同教材对 $R$、$u$ 的正负定义不同，混用会得到错误结果；
  本条目采用"光沿 +z 传播、$R>0$ 表示曲率中心在右侧"。
* **把薄透镜公式用于厚透镜**：主平面可能远离顶点，BFL ≠ f。
* **忘记镜子反向传播**：反射系统矩阵需处理坐标翻转。
* **近轴结果用于高 NA**：球差与正弦条件破坏，误差可达数十 %。
* **主平面顺序错误**：矩阵必须按光路顺序右乘。

关于符号约定再补充一句：不同教材对光线角度正负的定义不同，有的把向上发散定义为
正，有的相反，混用会导致光焦度符号出错、系统变成发散。工程上最稳妥的做法是选定
一套约定后，用两三个已知答案的简单系统做自检，例如平行光入射薄透镜后必然汇聚于
后焦点、望远镜的角放大率等于两焦距之比，通过这些恒等式迅速发现符号错误。

最后给一个自检清单：一阶设计完成后，至少验证四件事。其一，平行光入射后是否汇聚在
后焦点上；其二，物像共轭关系是否满足牛顿式；其三，系统总矩阵的行列式是否等于两侧
折射率之比；其四，把孔径缩小到极小后，真实光线追迹结果是否收敛到近轴结果。四条都
通过，才能认为一阶模型可用，进而交给像差优化。

另外，光线矩阵只描述近轴行为，不能用来判断像差大小；它的作用是给优化器一个正确的起点与合理的变量范围，避免在错误的一阶结构上浪费优化时间。

## 参考来源

1. Wikipedia, *Ray transfer matrix analysis* — https://en.wikipedia.org/wiki/Ray_transfer_matrix_analysis
2. Wikipedia, *Lens*（含主平面/基点） — https://en.wikipedia.org/wiki/Lens
3. Wikipedia, *Paraxial approximation* — https://en.wikipedia.org/wiki/Paraxial_approximation
4. Wikipedia, *Focal length* — https://en.wikipedia.org/wiki/Focal_length
