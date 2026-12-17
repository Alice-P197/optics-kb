/**
 * 数学工具函数
 * 职责：提供数学计算，支持光学理论推导验证
 */

const PI = Math.PI;

/**
 * 计算 Zernike 多项式值 (径向部分)
 * @param n 径向阶数
 * @param m 方位频率
 * @param r 归一化半径 [0,1]
 * @returns Zernike 径向多项式值 R_n^m(r)
 */
export function zernikeRadial(n: number, m: number, r: number): number {
  if ((n - m) % 2 !== 0 || m > n || m < 0) return 0;
  let sum = 0;
  for (let k = 0; k <= (n - m) / 2; k++) {
    const numerator = factorial(n - k);
    const denominator =
      factorial(k) *
      factorial((n + m) / 2 - k) *
      factorial((n - m) / 2 - k);
    sum += ((-1) ** k * numerator) / denominator * r ** (n - 2 * k);
  }
  return sum;
}

/**
 * 计算 Zernike 多项式完整值 (包含角部分)
 * @param n 径向阶数
 * @param m 方位频率 (可为负)
 * @param r 归一化半径 [0,1]
 * @param theta 方位角 (弧度)
 * @returns Zernike 多项式值 Z_n^m(r, theta)
 */
export function zernike(
  n: number,
  m: number,
  r: number,
  theta: number
): number {
  const radial = zernikeRadial(n, Math.abs(m), r);
  if (m > 0) return radial * Math.cos(m * theta);
  if (m < 0) return radial * Math.sin(Math.abs(m) * theta);
  return radial;
}

/**
 * 计算阶乘
 */
function factorial(n: number): number {
  if (n <= 1) return 1;
  let result = 1;
  for (let i = 2; i <= n; i++) result *= i;
  return result;
}

/**
 * 计算斯涅尔定律折射角
 * @param n1 介质1折射率
 * @param n2 介质2折射率
 * @param theta1 入射角 (弧度)
 * @returns 折射角 (弧度)，若发生全反射返回 null
 */
export function snellLaw(
  n1: number,
  n2: number,
  theta1: number
): number | null {
  const sinTheta2 = (n1 * Math.sin(theta1)) / n2;
  if (Math.abs(sinTheta2) > 1) return null; // 全反射
  return Math.asin(sinTheta2);
}

/**
 * 计算全反射临界角
 * @param n1 密介质折射率
 * @param n2 疏介质折射率
 * @returns 临界角 (弧度)，若 n1 <= n2 返回 null
 */
export function criticalAngle(n1: number, n2: number): number | null {
  if (n1 <= n2) return null;
  return Math.asin(n2 / n1);
}

/**
 * 计算菲涅耳反射系数 (s偏振和p偏振)
 * @param n1 介质1折射率
 * @param n2 介质2折射率
 * @param theta1 入射角 (弧度)
 * @returns { Rs, Rp } 反射率
 */
export function fresnelCoefficients(
  n1: number,
  n2: number,
  theta1: number
): { Rs: number; Rp: number } {
  const theta2 = snellLaw(n1, n2, theta1);
  if (theta2 === null) return { Rs: 1, Rp: 1 }; // 全反射

  const cos1 = Math.cos(theta1);
  const cos2 = Math.cos(theta2);

  const Rs = Math.abs(((n1 * cos1 - n2 * cos2) / (n1 * cos1 + n2 * cos2)) ** 2);
  const Rp = Math.abs(((n2 * cos1 - n1 * cos2) / (n2 * cos1 + n1 * cos2)) ** 2);

  return { Rs, Rp };
}

/**
 * 计算光程差 (OPD)
 * @param n 折射率
 * @param d 介质厚度
 * @param theta 传播角度 (弧度)
 * @returns 光程差
 */
export function opticalPathDifference(n: number, d: number, theta: number): number {
  return n * d * Math.cos(theta);
}

export { PI };
