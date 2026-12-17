---
title: PSF、OTF 与 MTF：成像质量的频域描述
category: optical_design
tags: [PSF, OTF, MTF, 传递函数, 成像质量, 对比度, 截止频率, Strehl]
summary: 从点扩散函数到光学传递函数，给出 OTF 与光瞳自相关的关系、MTF 的解析式与判读方法，以及 MTF 与像差/衍射极限的联系。
credibility: high
sources:
  - title: Optical transfer function (Wikipedia)
    url: https://en.wikipedia.org/wiki/Optical_transfer_function
  - title: Point spread function (Wikipedia)
    url: https://en.wikipedia.org/wiki/Point_spread_function
  - title: Strehl ratio (Wikipedia)
    url: https://en.wikipedia.org/wiki/Strehl_ratio
  - title: Airy disk (Wikipedia)
    url: https://en.wikipedia.org/wiki/Airy_disk
---

## 原理

**PSF（点扩散函数）**是点物经过系统后的强度分布；**OTF** 是 PSF 的归一化傅里叶变换：

$$
\mathrm{OTF}(f_x,f_y)=\frac{\displaystyle\iint \mathrm{PSF}(x,y)e^{-i2\pi(f_xx+f_yy)}\,\mathrm{d}x\,\mathrm{d}y}{\displaystyle\iint \mathrm{PSF}(x,y)\,\mathrm{d}x\,\mathrm{d}y}
$$

$$
\mathrm{MTF}=|\mathrm{OTF}|,\qquad \mathrm{PTF}=\arg(\mathrm{OTF})
$$

**OTF 与光瞳自相关**（非相干成像）：

$$
\mathrm{OTF}(\nu)=\frac{1}{S}\iint P(\mathbf u+\boldsymbol\nu/2)\,P^*(\mathbf u-\boldsymbol\nu/2)\,\mathrm{d}\mathbf u
$$

因此光瞳越大，OTF 支持域越大（截止频率越高）。**衍射受限圆孔 MTF 解析式**：

$$
\mathrm{MTF}(\nu)=\frac{2}{\pi}\left[\arccos\nu-\nu\sqrt{1-\nu^2}\right],\qquad
\nu=\frac{f}{f_c},\quad f_c=\frac{1}{\lambda F_\#}
$$

**MTF 的判读**：MTF(0)=1（直流守恒）；MTF 随频率下降；20% 对比度常作为"可分辨"判据；
MTF 曲线下面积与 Strehl 相关（面积比 ≈ Strehl）。

**与像差的关系**：波前像差使 OTF 下降（高频更快），因此 MTF 是像差最直观的工程指标。

![MTF：衍射极限 vs 像差、不同 F 数（由 code/mtf_from_psf.py 生成）](../_assets/fig_mtf.png)

## 设计方法/流程

1. **定截止频率**：$f_c=1/(\lambda F_\#)$，与探测器像素 Nyquist 比较（镜头应"匹配"像素）。
2. **算衍射极限 MTF**：作为上限参考。
3. **算实际 MTF**：由光瞳波前（含像差）→ PSF → OTF；或用设计软件的多视场 MTF。
4. **多视场/多波长**：至少给轴上、0.7 视场、边缘视场的子午/弧矢 MTF。
5. **判据**：如"在 100 lp/mm 处中心 MTF>0.3、边缘>0.15"（按应用定）。
6. **与公差联动**：MTF 下降量作为公差分配的验收指标。

## 关键参数与量级

| 量 | 典型值 | 说明 |
|---|---|---|
| 截止频率 | $1/(\lambda F_\#)$：F/2、550 nm → 909 lp/mm | 理论极限 |
| 衍射极限 MTF@Nyquist | 0.4–0.7 | 与 F/# 相关 |
| 对比度判据 | MTF=0.2（常用） | 主观可分辨 |
| 像素 Nyquist | $1/(2p)$，$p$=3 µm → 167 lp/mm | 与镜头匹配 |
| Strehl | >0.8 为"衍射极限" | 对应 RMS<λ/14 |
| 采样 | PSF 补零 ≥2× | 避免 FFT 回绕 |

代码参考：`code/mtf_from_psf.py`（光瞳→PSF→MTF，自检：与解析 MTF 偏差 0.0011、
MTF(0)=1.000000、0.25λ 球差 Strehl 0.601 vs Maréchal 0.610）。

**工程算例**：$F$/2、λ=550 nm 时截止频率 $f_c=909$ lp/mm；在 100 lp/mm 处衍射极限
MTF 约 0.62。若系统有 0.25λ 球差，同一频率的 MTF 降到约 0.45，对应 Strehl 从 1 降到
0.60 —— 这就是"MTF 比 Strehl 更贴近成像感受"的原因：它直接给出了各频率的对比度损失。

## 常见问题

* **MTF 中高频出现虚假起伏**：PSF 未补零，FFT 循环卷积；补零 2× 以上。
* **只看轴上 MTF**：边缘视场/弧矢方向可能先崩，必须多视场评估。
* **把 MTF 当唯一指标**：畸变、色差、杂光、相对照度都会影响成像。
* **MTF 高但图像"不锐"**：可能是 PTF 非线性（相位传递）或后期锐化差异。
* **仿真 MTF 与实测差很多**：公差、装配偏心、镀膜、探测器 MTF（像素积分）未计入。

还有一点必须澄清：调制传递函数描述的是正弦光栅的对比度传递，而实际图像包含大量
非正弦细节与随机纹理。因此两条系统即使中心频率的传递函数相同，观感也可能不同，
因为相位传递函数不同会让边缘出现不同的过冲或拖影。工程验收时除了看传递函数曲线，
还应看点列图、能量集中度与实拍样张，三者结合才不至于被单一指标误导。

补充一点测量层面的注意事项：实测传递函数时常用的倾斜边缘法本身会引入窗口与微分
误差，得到的是边缘扩散函数再求导，高频段噪声会被放大。因此对比仿真与实测时，应当
在相同的空间频率与相同的归一化方式下比较，并说明测试孔径与视场，否则"仿真零点七、
实测零点五"的差异可能只是口径不同造成的错觉。

还有一点：采样不足时仿真的传递函数会在高频出现虚假回升，见到曲线末端翘起应先怀疑采样与补零，而不是急着修改设计。

## 参考来源

1. Wikipedia, *Optical transfer function* — https://en.wikipedia.org/wiki/Optical_transfer_function
2. Wikipedia, *Point spread function* — https://en.wikipedia.org/wiki/Point_spread_function
3. Wikipedia, *Strehl ratio* — https://en.wikipedia.org/wiki/Strehl_ratio
4. Wikipedia, *Airy disk* — https://en.wikipedia.org/wiki/Airy_disk
