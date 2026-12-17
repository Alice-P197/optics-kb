import { useEffect, useRef } from 'react';

/**
 * 单缝衍射 Canvas 组件
 * 职责：模拟单缝衍射图样，展示衍射极限和光斑分布
 */
interface DiffractionCanvasProps {
  wavelength: number; // nm
  slitWidth: number; // mm
  screenDistance: number; // m
}

export function DiffractionCanvas({
  wavelength,
  slitWidth,
  screenDistance,
}: DiffractionCanvasProps) {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const width = canvas.width;
    const height = canvas.height;
    const cy = height / 2;

    ctx.clearRect(0, 0, width, height);

    // 绘制缝隙
    const slitX = width * 0.15;
    ctx.strokeStyle = '#4f46e5';
    ctx.lineWidth = 6;
    ctx.beginPath();
    ctx.moveTo(slitX, cy - slitWidth * 20);
    ctx.lineTo(slitX, cy + slitWidth * 20);
    ctx.stroke();

    // 绘制屏幕
    const screenX = width * 0.85;
    ctx.strokeStyle = '#6b7280';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(screenX, 0);
    ctx.lineTo(screenX, height);
    ctx.stroke();

    // 计算衍射图样 I = I₀(sin β / β)²
    const lambdaM = wavelength / 1e9;
    const a = slitWidth / 1000;
    const L = screenDistance;

    const imageData = ctx.createImageData(screenX - slitX, height);
    const k = (2 * Math.PI) / lambdaM;

    for (let y = 0; y < height; y++) {
      const theta = Math.atan((y - cy) / L);
      const beta = (Math.PI * a * Math.sin(theta)) / lambdaM;
      let intensity = 1;
      if (Math.abs(beta) > 1e-10) {
        intensity = (Math.sin(beta) / beta) ** 2;
      }

      const gray = Math.floor(255 * intensity);
      for (let x = slitX; x < screenX; x++) {
        const idx = (y * (screenX - slitX) + (x - slitX)) * 4;
        imageData.data[idx] = gray;
        imageData.data[idx + 1] = gray;
        imageData.data[idx + 2] = gray;
        imageData.data[idx + 3] = 255;
      }
    }

    ctx.putImageData(imageData, slitX, 0);

    // 标记第一暗纹
    const firstMinY = cy - (lambdaM * L) / a * 100; // 简化比例
    ctx.fillStyle = '#dc2626';
    ctx.font = '12px system-ui';
    ctx.fillText('第一暗纹', screenX, firstMinY);
  }, [wavelength, slitWidth, screenDistance]);

  return (
    <div className="w-full h-[350px] bg-gray-50 border border-gray-200 rounded-lg overflow-hidden relative">
      <canvas
        ref={canvasRef}
        width={700}
        height={350}
        className="w-full h-full block"
      />
      <div className="absolute bottom-2 left-2 text-xs text-gray-500 bg-white/80 px-2 py-1 rounded">
        单缝衍射：I = I₀(sin β/β)²，β = πa sinθ / λ
      </div>
    </div>
  );
}

export default DiffractionCanvas;
