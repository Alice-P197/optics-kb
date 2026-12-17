/**
 * 算法库文件清单
 * 职责：列出 public/knowledge/code 下的可运行算法与其自检要点
 */

export interface CodeFile {
  file: string;
  desc: string;
  selftest: string;
}

export const CODE_FILES: CodeFile[] = [
  { file: 'angular_spectrum.py', desc: '角谱传播（含补零/采样条件检查）', selftest: '能量守恒 1e-6、往返 1e-10、w(z) 误差<5%' },
  { file: 'doe_grating.py', desc: '光栅/DOE 衍射效率（标量近似）', selftest: '二值 ±1 级 40.53%、0 级≈0、N 级单调' },
  { file: 'fourier_optics_4f.py', desc: '4f 系统空间滤波（低通/高通/方向）', selftest: '倒像误差 1e-10、能量守恒、谱峰位置' },
  { file: 'fresnel_propagation.py', desc: '菲涅尔/夫琅禾费传播 + 菲涅尔数判据', selftest: 'Airy 半径误差<10%、与角谱相关>0.99' },
  { file: 'gs_phase_retrieval.py', desc: 'Gerchberg–Saxton 相位恢复 + 收敛曲线 + 相位量化', selftest: '收敛单调、相位∈[0,2π)、重建相关性>0.7' },
  { file: 'lens_design_formulas.py', desc: '薄/厚透镜、NA/F#、景深、色散、消色差', selftest: 'F#↔NA 互推、Airy/DOF/超焦距、ν 校验' },
  { file: 'metasurface_unitcell.py', desc: '超表面单元相位/透射率扫描（等效介质）', selftest: 'n_eff 单调、相位覆盖>2π、查表<0.25 rad' },
  { file: 'mtf_from_psf.py', desc: '从 PSF 计算 MTF（光瞳→PSF→OTF）', selftest: 'MTF(0)=1、与解析式偏差<0.03、Strehl' },
  { file: 'nonlinear_shg.py', desc: 'SHG 效率（平面波/耗尽解）', selftest: 'L² 与 d² 标度、tanh 耗尽、sinc² 零点' },
  { file: 'seidel_aberrations.py', desc: '单透镜真实光线追迹 → Seidel 系数', selftest: '球差 ∝ 孔径⁴、彗差 ∝ 视场' },
  { file: 'spdc_phase_matching.py', desc: 'SPDC 相位匹配曲线（BBO/KDP）', selftest: '简并角≈28.8°、Δk≈0、FWHM∝1/L' },
  { file: 'vortex_beam.py', desc: 'LG 涡旋生成、传播与 OAM 谱分析', selftest: '中心奇点、绕数=l、OAM 纯度>0.98' },
  { file: 'zernike_wavefront.py', desc: 'Zernike 多项式、Noll 索引与波前拟合', selftest: '拟合残差 1e-10、正交性、Strehl' },
];
