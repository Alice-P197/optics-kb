import { useEffect, useRef } from 'react';

/**
 * 光线追踪 Canvas 组件
 * 职责：在 Canvas 2D 上实时演示光线通过薄透镜的折射过程
 * 所有光学计算基于薄透镜公式 1/u + 1/v = 1/f 和斯涅尔定律
 */
interface RayTracingCanvasProps {
  objectDistance: number; // 物距 u (mm)
  focalLength: number; // 焦距 f (mm)
  lensDiameter: number; // 透镜直径 (mm)
}

export function RayTracingCanvas({
  objectDistance,
  focalLength,
  lensDiameter,
}: RayTracingCanvasProps) {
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

    // 比例：1 mm = 2 px
    const scale = 2;

    // 清空画布
    ctx.clearRect(0, 0, width, height);

    // 绘制光轴
    ctx.strokeStyle = '#e5e7eb';
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(0, cy);
    ctx.lineTo(width, cy);
    ctx.stroke();

    // 绘制透镜（简化为一条垂直线）
    const lensX = cx;
    ctx.strokeStyle = '#4f46e5';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(lensX, cy - (lensDiameter / 2) * scale);
    ctx.lineTo(lensX, cy + (lensDiameter / 2) * scale);
    ctx.stroke();

    // 标记焦点
    const fLeft = lensX - focalLength * scale;
    const fRight = lensX + focalLength * scale;
    const twoFLeft = lensX - 2 * focalLength * scale;
    const twoFRight = lensX + 2 * focalLength * scale;

    ctx.fillStyle = '#4f46e5';
    ctx.font = '12px system-ui';
    ctx.textAlign = 'center';
    ctx.fillText('F', fLeft, cy - 10);
    ctx.fillText('F', fRight, cy - 10);
    ctx.fillText('2F', twoFLeft, cy - 10);
    ctx.fillText('2F', twoFRight, cy - 10);

    // 绘制焦点小点
    [fLeft, fRight, twoFLeft, twoFRight].forEach((x) => {
      ctx.beginPath();
      ctx.arc(x, cy, 3, 0, Math.PI * 2);
      ctx.fill();
    });

    // 绘制物体（箭头）
    const objX = lensX - objectDistance * scale;
    const objHeight = 60;
    ctx.strokeStyle = '#10b981';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(objX, cy);
    ctx.lineTo(objX, cy - objHeight);
    ctx.stroke();

    // 箭头
    ctx.beginPath();
    ctx.moveTo(objX, cy - objHeight);
    ctx.lineTo(objX - 5, cy - objHeight + 10);
    ctx.lineTo(objX + 5, cy - objHeight + 10);
    ctx.closePath();
    ctx.fillStyle = '#10b981';
    ctx.fill();

    // 标记物距
    ctx.strokeStyle = '#6b7280';
    ctx.lineWidth = 1;
    ctx.setLineDash([5, 5]);
    ctx.beginPath();
    ctx.moveTo(objX, cy + 40);
    ctx.lineTo(lensX, cy + 40);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = '#6b7280';
    ctx.fillText(`u = ${objectDistance} mm`, (objX + lensX) / 2, cy + 55);

    // 绘制光线
    // 光线1：平行光轴入射，经过后焦点
    ctx.strokeStyle = '#ef4444';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(objX, cy - objHeight);
    ctx.lineTo(lensX, cy - objHeight);
    ctx.lineTo(lensX + focalLength * scale, cy);
    ctx.lineTo(width, cy);
    ctx.stroke();

    // 光线2：经过光心，直线传播
    ctx.beginPath();
    ctx.moveTo(objX, cy - objHeight);
    ctx.lineTo(lensX, cy);
    ctx.lineTo(width, cy + (objHeight / (objectDistance * scale)) * (width - lensX));
    ctx.stroke();

    // 光线3：经过前焦点，出射平行光轴
    ctx.beginPath();
    ctx.moveTo(objX, cy - objHeight);
    ctx.lineTo(fLeft, cy);
    ctx.lineTo(lensX, cy - objHeight);
    ctx.lineTo(lensX, cy - objHeight);
    ctx.lineTo(width, cy - objHeight);
    ctx.stroke();

    // 绘制像
    // 根据薄透镜公式计算像距
    if (Math.abs(objectDistance - focalLength) > 0.1) {
      const imageDistance = (objectDistance * focalLength) / (objectDistance - focalLength);
      const magnification = -imageDistance / objectDistance;
      const imgHeight = objHeight * Math.abs(magnification);
      const imgX = lensX + imageDistance * scale;

      if (imageDistance > 0 && imgX < width) {
        // 实像
        ctx.strokeStyle = '#dc2626';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(imgX, cy);
        ctx.lineTo(imgX, cy + imgHeight);
        ctx.stroke();

        ctx.beginPath();
        ctx.moveTo(imgX, cy + imgHeight);
        ctx.lineTo(imgX - 5, cy + imgHeight - 10);
        ctx.lineTo(imgX + 5, cy + imgHeight - 10);
        ctx.closePath();
        ctx.fillStyle = '#dc2626';
        ctx.fill();

        ctx.fillStyle = '#6b7280';
        ctx.fillText(`v = ${imageDistance.toFixed(1)} mm`, imgX - 30, cy + imgHeight + 20);
      } else if (imageDistance < 0) {
        // 虚像
        const virtualImgX = lensX + imageDistance * scale;
        const virtualImgHeight = objHeight * Math.abs(magnification);
        ctx.strokeStyle = '#94a3b8';
        ctx.lineWidth = 1;
        ctx.setLineDash([5, 5]);
        ctx.beginPath();
        ctx.moveTo(virtualImgX, cy);
        ctx.lineTo(virtualImgX, cy - virtualImgHeight);
        ctx.stroke();
        ctx.setLineDash([]);

        ctx.fillStyle = '#6b7280';
        ctx.fillText(`v = ${imageDistance.toFixed(1)} mm (虚像)`, virtualImgX - 40, cy - virtualImgHeight - 10);
      }
    }
  }, [objectDistance, focalLength, lensDiameter]);

  return (
    <div className="w-full h-[400px] bg-gray-50 border border-gray-200 rounded-lg overflow-hidden relative">
      <canvas
        ref={canvasRef}
        width={800}
        height={400}
        className="w-full h-full block"
      />
      <div className="absolute bottom-2 left-2 text-xs text-gray-500 bg-white/80 px-2 py-1 rounded">
        光线追踪演示：红色实线，虚线为虚像延伸线
      </div>
    </div>
  );
}

export default RayTracingCanvas;
