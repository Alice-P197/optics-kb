/**
 * 光学计算工具函数
 * 职责：提供可独立测试的光学物理计算，不依赖 DOM 或 React
 */

const SPEED_OF_LIGHT = 299792458; // m/s
const PI = Math.PI;

/**
 * 计算薄透镜成像
 * @param objectDistance 物距 u (mm)
 * @param focalLength 焦距 f (mm)
 * @returns 像距 v (mm), 放大率 m
 */
export function thinLensImaging(
  objectDistance: number,
  focalLength: number
): { imageDistance: number; magnification: number } {
  if (Math.abs(objectDistance - focalLength) < 1e-10) {
    throw new Error('物距等于焦距，像在无穷远处');
  }
  const imageDistance = (objectDistance * focalLength) / (objectDistance - focalLength);
  const magnification = -imageDistance / objectDistance;
  return { imageDistance, magnification };
}

/**
 * 计算数值孔径 NA
 * @param n 介质折射率
 * @param theta 半夹角 (弧度)
 * @returns NA
 */
export function numericalAperture(n: number, theta: number): number {
  return n * Math.sin(theta);
}

/**
 * 计算衍射极限分辨率 (Rayleigh 标准)
 * @param wavelength 波长 (nm)
 * @param diameter 孔径直径 (mm)
 * @returns 最小可分辨角 (弧度)
 */
export function rayleighCriterion(wavelength: number, diameter: number): number {
  // 将 nm 转换为 mm
  const lambdaMm = wavelength / 1e6;
  return 1.22 * (lambdaMm / diameter);
}

/**
 * 计算景深 (近似)
 * @param focalLength 焦距 (mm)
 * @param fNumber F 数
 * @param circleOfConfusion 允许混淆圆直径 (mm)
 * @param focusDistance 对焦距离 (mm)
 * @returns { near, far, total } 景深范围 (mm)
 */
export function depthOfField(
  focalLength: number,
  fNumber: number,
  circleOfConfusion: number,
  focusDistance: number
): { near: number; far: number; total: number } {
  const f = focalLength;
  const N = fNumber;
  const c = circleOfConfusion;
  const u = focusDistance;

  const hyperfocal = (f * f) / (N * c) + f;
  const near = (hyperfocal * (u - f)) / (hyperfocal + u - 2 * f);
  const far = (hyperfocal * (u - f)) / (hyperfocal - u + f);

  return {
    near: Math.max(0, near),
    far: far > hyperfocal ? Infinity : far,
    total: far > hyperfocal ? Infinity : far - near,
  };
}

/**
 * 计算色差 (轴向)
 * @param fD d线焦距 (mm)
 * @param fF F线焦距 (mm)
 * @param fC C线焦距 (mm)
 * @returns 轴向色差 (mm)
 */
export function axialChromaticAberration(
  fD: number,
  fF: number,
  fC: number
): number {
  return fF - fC;
}

/**
 * 计算倍率色差
 * @param mD d线放大率
 * @param mF F线放大率
 * @param mC C线放大率
 * @returns 倍率色差
 */
export function lateralChromaticAberration(
  mD: number,
  mF: number,
  mC: number
): number {
  return (mF - mC) / mD;
}

export { SPEED_OF_LIGHT, PI };
