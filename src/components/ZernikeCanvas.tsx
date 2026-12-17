import { useEffect, useRef } from 'react';

/**
 * Zernike 像差 Canvas 组件
 * 职责：可视化 Zernike 多项式波前畸变，展示不同阶数像差对波前和点扩散函数的影响
 */
interface ZernikeCanvasProps {
  n: number; // 径向阶数
  m: number; // 方位频率
  coefficient: number; // 像差系数 (波长单位)
  wavelength: number; // 波长 (nm)
}

export function ZernikeCanvas({
  n,
  m,
  coefficient,
  wavelength,
}: ZernikeCanvasProps) {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const width = canvas.width;
    const height = canvas.height;
    const cx = width / 2;
    const cy = height / 2;
    const radius = Math.min(width, height) * 0.35;

    ctx.clearRect(0, 0, width, height);

    // 绘制圆形瞳孔边界
    ctx.strokeStyle = '#4f46e5';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.arc(cx, cy, radius, 0, Math.PI * 2);
    ctx.stroke();

    // 计算 Zernike 波前
    // W(r, θ) = coefficient * Z_n^m(r, θ)
    // 将波前映射为颜色（正负畸变）

    const imageData = ctx.createImageData(
      Math.floor(radius * 2),
      Math.floor(radius * 2)
    );
    const maxWavefront = Math.abs(coefficient) * 1.5;

    for (let y = 0; y < radius * 2; y++) {
      for (let x = 0; x < radius * 2; x++) {
        const dx = x - radius;
        const dy = y - radius;
        const r = Math.sqrt(dx * dx + dy * dy) / radius;
        const theta = Math.atan2(dy, dx);

        if (r <= 1) {
          // 计算 Zernike 值
          const zVal = zernike(n, Math.abs(m), r, theta);
          const wavefront = coefficient * zVal;

          // 映射颜色：蓝色（负）-> 白色（0）-> 红色（正）
          const t = (wavefront + maxWavefront) / (2 * maxWavefront);
          const clampedT = Math.max(0, Math.min(1, t));

          let rColor: number, gColor: number, bColor: number;
          if (clampedT < 0.5) {
            // 蓝色到白色
            const factor = clampedT * 2;
            rColor = Math.floor(255 * factor);
            gColor = Math.floor(255 * factor);
            bColor = 255;
          } else {
            // 白色到红色
            const factor = (clampedT - 0.5) * 2;
            rColor = 255;
            gColor = Math.floor(255 * (1 - factor));
            bColor = Math.floor(255 * (1 - factor));
          }

          const idx = (y * (radius * 2) + x) * 4;
          imageData.data[idx] = rColor;
          imageData.data[idx + 1] = gColor;
          imageData.data[idx + 2] = bColor;
          imageData.data[idx + 3] = 255;
        } else {
          const idx = (y * (radius * 2) + x) * 4;
          imageData.data[idx] = 240;
          imageData.data[idx + 1] = 240;
          imageData.data[idx + 2] = 240;
          imageData.data[idx + 3] = 255;
        }
      }
    }

    ctx.putImageData(imageData, cx - radius, cy - radius);

    // 标注
    ctx.fillStyle = '#4f46e5';
    ctx.font = 'bold 14px system-ui';
    ctx.textAlign = 'center';
    ctx.fillText(`Z_${n}^{${m}}`, cx, cy - radius - 10);

    ctx.fillStyle = '#6b7280';
    ctx.font = '12px system-ui';
    ctx.fillText(`系数: ${coefficient.toFixed(3)} λ`, cx, cy + radius + 20);
  }, [n, m, coefficient, wavelength]);

  // Zernike 径向多项式
  function zernikeRadial(n: number, m: number, r: number): number {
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

  function zernike(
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

  function factorial(num: number): number {
    if (num <= 1) return 1;
    let result = 1;
    for (let i = 2; i <= num; i++) result *= i;
    return result;
  }

  return (
    <div className="w-full h-[320px] bg-gray-50 border border-gray-200 rounded-lg overflow-hidden relative flex items-center justify-center">
      <canvas
        ref={canvasRef}
        width={400}
        height={320}
        className="block"
      />
      <div className="absolute bottom-2 left-2 text-xs text-gray-500 bg-white/80 px-2 py-1 rounded">
        Zernike 波前畸变：红色为正畸变，蓝色为负畸变
      </div>
    </div>
  );
}

export default ZernikeCanvas;
