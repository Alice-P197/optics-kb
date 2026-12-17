import { useEffect, useRef } from 'react';

/**
 * 双缝干涉 Canvas 组件
 * 职责：模拟杨氏双缝干涉图样，可调节波长、缝间距、屏幕距离
 */
interface InterferenceCanvasProps {
  wavelength: number; // nm
  slitSeparation: number; // mm
  screenDistance: number; // m
}

export function InterferenceCanvas({
  wavelength,
  slitSeparation,
  screenDistance,
}: InterferenceCanvasProps) {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const width = canvas.width;
    const height = canvas.height;
    const cy = height / 2;

    // 清空
    ctx.clearRect(0, 0, width, height);

    // 绘制双缝
    const slitX = width * 0.2;
    const slitSepPx = slitSeparation * 10; // 放大显示
    ctx.strokeStyle = '#4f46e5';
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(slitX, cy - slitSepPx / 2);
    ctx.lineTo(slitX + 20, cy - slitSepPx / 2);
    ctx.moveTo(slitX, cy + slitSepPx / 2);
    ctx.lineTo(slitX + 20, cy + slitSepPx / 2);
    ctx.stroke();

    // 绘制屏幕
    const screenX = width * 0.8;
    ctx.strokeStyle = '#6b7280';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(screenX, 0);
    ctx.lineTo(screenX, height);
    ctx.stroke();

    // 计算干涉图样
    // 条纹间距 Δx = λL/d
    const lambdaM = wavelength / 1e9; // nm -> m
    const d = slitSeparation / 1000; // mm -> m
    const L = screenDistance; // m
    const fringeSpacingM = (lambdaM * L) / d;
    const fringeSpacingPx = (fringeSpacingM / (screenDistance * 2)) * (screenX - slitX); // 简化比例

    // 绘制强度分布
    const imageData = ctx.createImageData(screenX - slitX, height);
    const k = (2 * Math.PI) / lambdaM;
    const dM = slitSeparation / 1000;

    for (let y = 0; y < height; y++) {
      const theta = Math.atan((y - cy) / L);
      const beta = (Math.PI * dM * Math.sin(theta)) / lambdaM;
      const intensity = Math.cos(beta) ** 2;

      const gray = Math.floor(255 * intensity);
      for (let x = slitX; x < screenX; x++) {
        const idx = ((y - 0) * (screenX - slitX) + (x - slitX)) * 4;
        imageData.data[idx] = gray;
        imageData.data[idx + 1] = gray;
        imageData.data[idx + 2] = gray;
        imageData.data[idx + 3] = 255;
      }
    }

    ctx.putImageData(imageData, slitX, 0);

    // 绘制中心亮纹标记
    ctx.fillStyle = '#ef4444';
    ctx.font = '12px system-ui';
    ctx.fillText('中心亮纹', screenX, cy - 10);

    // 标记条纹间距
    ctx.strokeStyle = '#6b7280';
    ctx.lineWidth = 1;
    ctx.setLineDash([4, 4]);
    ctx.beginPath();
    ctx.moveTo(screenX, cy);
    ctx.lineTo(screenX, cy - fringeSpacingPx);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = '#6b7280';
    ctx.fillText(`Δx ≈ ${fringeSpacingPx.toFixed(1)} px`, screenX + 5, cy - fringeSpacingPx / 2);
  }, [wavelength, slitSeparation, screenDistance]);

  return (
    <div className="w-full h-[350px] bg-gray-50 border border-gray-200 rounded-lg overflow-hidden relative">
      <canvas
        ref={canvasRef}
        width={700}
        height={350}
        className="w-full h-full block"
      />
      <div className="absolute bottom-2 left-2 text-xs text-gray-500 bg-white/80 px-2 py-1 rounded">
        双缝干涉：Δx = λL/d，强度分布 I = I₀cos²(β)
      </div>
    </div>
  );
}

export default InterferenceCanvas;
