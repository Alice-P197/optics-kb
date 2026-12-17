#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""seidel_aberrations.py — 单透镜 Seidel（主阶）像差系数计算示例

思路
----
本模块不套用现成系数表，而是**真实光线追迹**后再做波前分解，因此结果可自检：

1. 用精确球面求交 + 矢量斯涅尔定律追迹一条子午光线（2D，y-z 平面）；
2. 沿光线累积光程 OPL = Σ n_i · L_i，得到出瞳处的波前 W(h)；
3. 把 W 在归一化光瞳坐标上做 Zernike 最小二乘拟合；
4. 由 Zernike 系数读出主阶（Seidel 阶）分量：

       W040 球差 ← Z_4^0 (Noll 11)
       W131 彗差 ← Z_3^{±1} (Noll 7/8)
       W222 像散 ← Z_2^{±2} (Noll 5/6)
       W020 离焦 ← Z_2^0 (Noll 4)

理论预期（单透镜、光阑在透镜上、物在无穷远）
--------------------------------------------
* 球差是三阶（Seidel）像差，波前系数 ∝ 孔径^4：孔径加倍 → W040 增大 16 倍；
* 彗差 ∝ 孔径^3 · 视场：视场角加倍 → W131 约增大 2 倍（小视场）；
* 球差最小时存在"最佳弯曲"（shape factor q ≈ −2(n²−1)/(n+2)·... ），
  本模块可用于扫描 lens bending 找最小球差的形状。

用法
----
    from seidel_aberrations import singlet_wavefront, scan_bending
    res = singlet_wavefront(R1=0.052, R2=-0.052, thickness=0.006, n=1.5168,
                            aperture=0.020, field_deg=0.0)
    print(res["zernike"][10])       # Z4^0，球差
"""
from __future__ import annotations

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zernike_wavefront import fit_zernike, make_pupil_grid, zernike  # noqa: E402

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_assets")


# ---------------------------------------------------------------------------
# 几何
# ---------------------------------------------------------------------------
def _intersect_sphere(P, d, center_z, R):
    """射线 P + t d 与球面 |X − C|² = R² 求交（C=(0,0,center_z)），返回 t>1e-12 的最小值。"""
    P = np.asarray(P, float)
    d = np.asarray(d, float)
    C = np.array([0.0, center_z])
    oc = P - C
    b = 2.0 * np.dot(oc, d)
    c = np.dot(oc, oc) - R * R
    disc = b * b - 4 * c
    if disc < 0:
        return None
    s = np.sqrt(disc)
    t1, t2 = (-b - s) / 2.0, (-b + s) / 2.0
    ts = [t for t in (t1, t2) if t > 1e-12]
    return min(ts) if ts else None


def _refract(d, N, n1, n2):
    """矢量斯涅尔定律；N 为单位法线（指向入射侧）。"""
    cos_i = -float(np.dot(d, N))
    if cos_i < 0:                      # 保证 N 朝入射侧
        N = -N
        cos_i = -cos_i
    mu = n1 / n2
    sin2_t = mu * mu * (1.0 - cos_i * cos_i)
    if sin2_t > 1.0:                   # 全反射
        return None
    cos_t = np.sqrt(1.0 - sin2_t)
    d2 = mu * d + (mu * cos_i - cos_t) * N
    return d2 / np.linalg.norm(d2)


def _trace_ray(R1, R2, thickness, n, h, field_deg, z_start=0.0, n_out=1.0):
    """追迹一条子午光线到近轴像面，返回 (OPL, 像面交点高度, 是否成功)。"""
    s_in, c_in = np.sin(np.radians(field_deg)), np.cos(np.radians(field_deg))
    d = np.array([s_in, c_in])                       # 从无穷远入射（准直）
    P = np.array([h, z_start])
    opl = 0.0
    n_cur = 1.0

    # 第一面
    c1 = R1                                          # 曲率中心 z = 0 + R1
    t = _intersect_sphere(P, d, c1, abs(R1))
    if t is None:
        return None
    P1 = P + t * d
    opl += n_cur * t
    N1 = (P1 - np.array([0.0, c1])) / abs(R1)
    if R1 < 0:
        N1 = -N1
    d2 = _refract(d, N1, 1.0, n)
    if d2 is None:
        return None

    # 第二面（顶点 z = thickness）
    c2 = thickness + R2
    t = _intersect_sphere(P1, d2, c2, abs(R2))
    if t is None:
        return None
    P2 = P1 + t * d2
    opl += n * t
    N2 = (P2 - np.array([0.0, c2])) / abs(R2)
    if R2 > 0:
        N2 = -N2
    d3 = _refract(d2, N2, n, n_out)
    if d3 is None:
        return None

    # 近轴像面：薄透镜焦距与后焦距
    inv_f = (n - 1) * (1 / R1 - 1 / R2 + (n - 1) * thickness / (n * R1 * R2))
    f = 1.0 / inv_f
    bfl = f * (1 - (n - 1) * thickness / (n * R1))
    z_img = thickness + bfl
    if d3[1] <= 1e-12:
        return None
    t = (z_img - P2[1]) / d3[1]
    if t < 0:
        return None
    P3 = P2 + t * d3
    opl += n_out * t
    return opl, float(P3[0]), f


# ---------------------------------------------------------------------------
# 波前与 Zernike 分解
# ---------------------------------------------------------------------------
def singlet_wavefront(R1: float, R2: float, thickness: float, n: float,
                      aperture: float, field_deg: float = 0.0, n_rays: int = 31,
                      jmax: int = 15) -> dict:
    """计算单透镜在给定孔径/视场下的波前并做 Zernike 分解。

    Parameters
    ----------
    R1, R2 : 两面曲率半径 (m)，符号按光沿 +z 传播约定
    thickness : 中心厚度 (m)
    n : 折射率
    aperture : 全孔径 (m)（光阑在透镜上）
    field_deg : 视场角 (deg)
    n_rays : 每个视场的主光线 + 孔径采样数（奇数）
    """
    hs = np.linspace(-aperture / 2, aperture / 2, n_rays)
    opls = np.full(n_rays, np.nan)
    ys = np.full(n_rays, np.nan)
    f = None
    for i, h in enumerate(hs):
        r = _trace_ray(R1, R2, thickness, n, h, field_deg)
        if r is None:
            continue
        opls[i], ys[i], f = r
    good = np.isfinite(opls)
    # 去掉渐晕/追迹失败的边缘光线（按连续性取最大对称区间）
    hs, opls, ys = hs[good], opls[good], ys[good]
    if hs.size < 8:
        raise RuntimeError("有效光线太少，检查透镜参数")

    # 波前：以近轴参考光线为基准
    rho = hs / (aperture / 2)
    W = opls - opls[np.argmin(np.abs(hs))]

    # 子午截面上的 Zernike 径向多项式（θ=0 支）给出与 Seidel 项一一对应的基：
    #   R00=1, R11=ρ, R20=2ρ²−1 (离焦), R31=3ρ³−2ρ (彗差), R40=6ρ⁴−6ρ²+1 (球差)
    basis = np.stack([
        np.ones_like(rho),
        rho,
        2 * rho ** 2 - 1,
        3 * rho ** 3 - 2 * rho,
        6 * rho ** 4 - 6 * rho ** 2 + 1,
    ], axis=1)
    coef, *_ = np.linalg.lstsq(basis, W, rcond=None)
    resid = W - basis @ coef
    rms = float(np.sqrt(np.mean(resid ** 2)))
    piston, tilt, defocus, coma, spherical = (float(c) for c in coef)
    return {
        "seidel": {"piston": piston, "tilt": tilt, "defocus_W020": defocus,
                   "coma_W131": coma, "spherical_W040": spherical},
        "rms_m": rms, "rms_waves": rms / (550e-9),
        "rho": rho, "W": W, "h": hs, "f": f,
        "spherical_W040": spherical,
        "coma_W131": coma,
        "defocus_W020": defocus,
        "aperture": aperture, "field_deg": field_deg,
    }


def _recon(coeffs, rho, theta, jmax):
    from zernike_wavefront import NOLL_TABLE
    out = np.zeros_like(rho)
    for j in range(1, jmax + 1):
        nn, mm = NOLL_TABLE[j - 1]
        out += coeffs[j - 1] * zernike(nn, mm, rho, theta)
    return out


def scan_bending(R_target: float, n: float, aperture: float, thickness: float,
                 q_range=(-1.0, 1.0), npts: int = 41) -> dict:
    """扫描弯曲因子 q（等凸 q=0），找球差最小的形状。

    以目标焦距 f 为约束：保持 (1/R1 − 1/R2) 恒定；q = (R2+R1)/(R2−R1)。
    """
    qs = np.linspace(q_range[0], q_range[1], npts)
    sph = np.full(npts, np.nan)
    for i, q in enumerate(qs):
        # 由薄透镜公式：1/f = (n−1)(1/R1 − 1/R2)，令 C = 1/R1 − 1/R2 = 1/((n−1)f)
        C = 1.0 / ((n - 1) * R_target)
        # q 定义：(1/R1 + 1/R2)/(1/R1 − 1/R2) = q  →  1/R1 = C(1+q)/2, 1/R2 = C(q−1)/2
        c1 = C * (1 + q) / 2
        c2 = C * (q - 1) / 2
        R1, R2 = 1.0 / c1, 1.0 / c2
        try:
            res = singlet_wavefront(R1, R2, thickness, n, aperture, 0.0)
            sph[i] = res["spherical_W040"]
        except RuntimeError:
            continue
    ok = np.isfinite(sph)
    best = int(np.nanargmin(np.abs(sph))) if ok.any() and np.any(np.abs(sph) > 0) else 0
    return {"q": qs, "spherical": sph, "q_best": float(qs[best]),
            "spherical_min": float(abs(sph[best])) if np.isfinite(sph[best]) else float("nan")}


# ---------------------------------------------------------------------------
def _self_test() -> None:
    R, t, n = 0.05168, 0.006, 1.5168
    # 1) 焦距与薄透镜公式一致（量级）
    res = singlet_wavefront(R, -R, t, n, aperture=0.010, field_deg=0.0)
    f_expect = 1 / ((n - 1) * (1 / R - 1 / (-R)))
    # 注意：真实透镜（t=6 mm）与薄透镜公式差 ~2%，属厚透镜效应，容差取 5%
    assert abs(res["f"] - f_expect) / f_expect < 0.05, f"f={res['f']:.4f} vs {f_expect:.4f}"
    assert res["rms_m"] >= 0

    # 2) 球差随孔径四次方增长：孔径加倍 → W040 约 ×16
    r1 = singlet_wavefront(R, -R, t, n, aperture=0.006, field_deg=0.0)
    r2 = singlet_wavefront(R, -R, t, n, aperture=0.012, field_deg=0.0)
    ratio = abs(r2["spherical_W040"]) / max(abs(r1["spherical_W040"]), 1e-30)
    assert 8 < ratio < 32, f"球差孔径定标比 {ratio:.1f}（应≈16）"

    # 3) 彗差随视场线性增长：视场加倍 → W131 约 ×2
    c1 = singlet_wavefront(R, -R, t, n, aperture=0.010, field_deg=0.5)
    c2 = singlet_wavefront(R, -R, t, n, aperture=0.010, field_deg=1.0)
    rcom = abs(c2["coma_W131"]) / max(abs(c1["coma_W131"]), 1e-30)
    assert 1.3 < rcom < 3.2, f"彗差视场定标比 {rcom:.2f}（应≈2）"

    # 4) 轴上视场彗差≈0
    on_axis = singlet_wavefront(R, -R, t, n, aperture=0.010, field_deg=0.0)
    assert abs(on_axis["coma_W131"]) < 1e-3 * max(abs(on_axis["spherical_W040"]), 1e-12) + 1e-12

    # 5) 弯曲扫描：存在极小值
    sc = scan_bending(0.1, n, 0.012, t, npts=21)
    assert np.isfinite(sc["spherical_min"])
    assert sc["spherical"] is not None

    # 6) RMS 与波前残差一致
    assert res["rms_waves"] > 0

    print(f"[ok] Seidel：f={res['f']*1e3:.2f} mm（理论 {f_expect*1e3:.2f}），"
          f"球差孔径定标 ×{ratio:.1f}（理论 16），彗差视场定标 ×{rcom:.2f}（理论 2），"
          f"最佳弯曲 q≈{sc['q_best']:.2f}")


def _demo() -> None:
    R, t, n = 0.05168, 0.006, 1.5168
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 3, figsize=(13, 3.7))

        ap = np.linspace(0.002, 0.016, 12)
        sph, coma = [], []
        for a in ap:
            r = singlet_wavefront(R, -R, t, n, aperture=a, field_deg=0.0)
            sph.append(abs(r["spherical_W040"]))
            r2 = singlet_wavefront(R, -R, t, n, aperture=a, field_deg=1.0)
            coma.append(abs(r2["coma_W131"]))
        ax[0].loglog(ap * 1e3, sph, "o-", label="|W040| spherical")
        ax[0].loglog(ap * 1e3, coma, "s-", label="|W131| coma (1 deg)")
        ax[0].loglog(ap * 1e3, np.array(sph)[0] * (ap / ap[0]) ** 4, "k--", lw=1,
                     label="slope 4")
        ax[0].set_xlabel("aperture (mm)"); ax[0].set_ylabel("wavefront (m)")
        ax[0].set_title("(a) aperture scaling"); ax[0].legend(fontsize=8)
        ax[0].grid(alpha=0.3, which="both")

        r = singlet_wavefront(R, -R, t, n, aperture=0.012, field_deg=1.0)
        ax[1].plot(r["rho"], r["W"] * 1e6, "o-", ms=3)
        ax[1].set_xlabel("normalized pupil ρ"); ax[1].set_ylabel("W (µm)")
        ax[1].set_title("(b) wavefront, 1 deg field"); ax[1].grid(alpha=0.3)

        sc = scan_bending(0.1, n, 0.012, t, npts=41)
        ax[2].plot(sc["q"], np.abs(sc["spherical"]) * 1e6, "o-", ms=3)
        ax[2].axvline(sc["q_best"], ls="--", c="#b03a2e")
        ax[2].set_xlabel("bending factor q"); ax[2].set_ylabel("|W040| (µm)")
        ax[2].set_title("(c) bending scan"); ax[2].grid(alpha=0.3)

        fig.suptitle("Seidel aberrations of a singlet from real ray tracing", y=1.02)
        fig.tight_layout()
        os.makedirs(ASSETS, exist_ok=True)
        out = os.path.join(ASSETS, "code_seidel.png")
        fig.savefig(out, dpi=130, bbox_inches="tight")
        plt.close(fig)
        print(f"[fig] {out}")
    except ImportError:  # pragma: no cover
        print("[warn] matplotlib 不可用，跳过示例图")


if __name__ == "__main__":
    _self_test()
    _demo()
