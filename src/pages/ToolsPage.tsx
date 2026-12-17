import { useState } from 'react';
import { OpticalCalculator } from '@/components/OpticalCalculator';
import { RayTracingCanvas } from '@/components/RayTracingCanvas';
import { InterferenceCanvas } from '@/components/InterferenceCanvas';
import { DiffractionCanvas } from '@/components/DiffractionCanvas';
import { ZernikeCanvas } from '@/components/ZernikeCanvas';

type ToolKey = 'calc' | 'ray' | 'interference' | 'diffraction' | 'zernike';

const TOOLS: { key: ToolKey; label: string }[] = [
  { key: 'calc', label: '光学计算器' },
  { key: 'ray', label: '光线追踪' },
  { key: 'interference', label: '双缝干涉' },
  { key: 'diffraction', label: '单缝衍射' },
  { key: 'zernike', label: 'Zernike 像差' },
];

interface SliderProps {
  label: string;
  value: number;
  min: number;
  max: number;
  step: number;
  unit?: string;
  onChange: (v: number) => void;
}

function Slider({ label, value, min, max, step, unit, onChange }: SliderProps) {
  return (
    <label className="block">
      <span className="text-sm font-medium text-gray-700">
        {label}: {value}
        {unit ? ` ${unit}` : ''}
      </span>
      <input
        type="range"
        min={min}
        max={max}
        step={step}
        value={value}
        onChange={(e) => onChange(Number(e.target.value))}
        className="w-full mt-1 accent-indigo-600"
      />
    </label>
  );
}

/**
 * 交互工具页面
 * 职责：把光学计算器与各仿真画布接入界面，提供参数调节
 */
export function ToolsPage() {
  const [tool, setTool] = useState<ToolKey>('calc');

  // 光线追踪参数
  const [u, setU] = useState(100);
  const [f, setF] = useState(50);
  const [lensD, setLensD] = useState(60);

  // 双缝干涉参数
  const [wavelength, setWavelength] = useState(550);
  const [slitSep, setSlitSep] = useState(0.5);
  const [screenDist, setScreenDist] = useState(2);

  // 单缝衍射参数
  const [diffWavelength, setDiffWavelength] = useState(550);
  const [slitWidth, setSlitWidth] = useState(0.2);
  const [diffScreenDist, setDiffScreenDist] = useState(2);

  // Zernike 参数
  const [zn, setZn] = useState(4);
  const [zm, setZm] = useState(0);
  const [zCoeff, setZCoeff] = useState(0.5);

  return (
    <div className="space-y-6 px-4 sm:px-6 lg:px-8 py-8">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">交互工具</h1>
        <p className="text-gray-600 mt-1">
          光学参数计算与波前/干涉/衍射仿真，所有计算均可独立验证
        </p>
      </div>

      <div className="flex flex-wrap gap-2 border-b border-gray-200 pb-3">
        {TOOLS.map((t) => (
          <button
            key={t.key}
            onClick={() => setTool(t.key)}
            className={`px-4 py-2 text-sm rounded-md transition-colors ${
              tool === t.key
                ? 'bg-indigo-600 text-white font-medium'
                : 'text-gray-600 hover:bg-gray-200/70'
            }`}
          >
            {t.label}
          </button>
        ))}
      </div>

      {tool === 'calc' && <OpticalCalculator />}

      {tool === 'ray' && (
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div className="bg-white border border-gray-200 rounded-lg p-5 space-y-4">
            <h3 className="font-bold text-gray-900">薄透镜光线追踪</h3>
            <Slider label="物距 u" value={u} min={20} max={400} step={1} unit="mm" onChange={setU} />
            <Slider label="焦距 f" value={f} min={20} max={200} step={1} unit="mm" onChange={setF} />
            <Slider label="透镜口径" value={lensD} min={20} max={100} step={1} unit="mm" onChange={setLensD} />
            <p className="text-xs text-gray-500">
              公式：1/u + 1/v = 1/f，放大率 m = -v/u
            </p>
          </div>
          <div className="lg:col-span-2">
            <RayTracingCanvas objectDistance={u} focalLength={f} lensDiameter={lensD} />
          </div>
        </div>
      )}

      {tool === 'interference' && (
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div className="bg-white border border-gray-200 rounded-lg p-5 space-y-4">
            <h3 className="font-bold text-gray-900">杨氏双缝干涉</h3>
            <Slider label="波长 λ" value={wavelength} min={380} max={750} step={5} unit="nm" onChange={setWavelength} />
            <Slider label="缝间距 d" value={slitSep} min={0.1} max={2} step={0.05} unit="mm" onChange={setSlitSep} />
            <Slider label="屏距 L" value={screenDist} min={0.5} max={5} step={0.1} unit="m" onChange={setScreenDist} />
            <p className="text-xs text-gray-500">
              条纹间距：Δx = λL/d，强度：I = I₀cos²(β)
            </p>
          </div>
          <div className="lg:col-span-2">
            <InterferenceCanvas
              wavelength={wavelength}
              slitSeparation={slitSep}
              screenDistance={screenDist}
            />
          </div>
        </div>
      )}

      {tool === 'diffraction' && (
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div className="bg-white border border-gray-200 rounded-lg p-5 space-y-4">
            <h3 className="font-bold text-gray-900">单缝衍射</h3>
            <Slider label="波长 λ" value={diffWavelength} min={380} max={750} step={5} unit="nm" onChange={setDiffWavelength} />
            <Slider label="缝宽 a" value={slitWidth} min={0.05} max={1} step={0.05} unit="mm" onChange={setSlitWidth} />
            <Slider label="屏距 L" value={diffScreenDist} min={0.5} max={5} step={0.1} unit="m" onChange={setDiffScreenDist} />
            <p className="text-xs text-gray-500">
              强度：I = I₀(sinβ/β)²，β = πa sinθ/λ
            </p>
          </div>
          <div className="lg:col-span-2">
            <DiffractionCanvas
              wavelength={diffWavelength}
              slitWidth={slitWidth}
              screenDistance={diffScreenDist}
            />
          </div>
        </div>
      )}

      {tool === 'zernike' && (
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div className="bg-white border border-gray-200 rounded-lg p-5 space-y-4">
            <h3 className="font-bold text-gray-900">Zernike 波前畸变</h3>
            <Slider label="径向阶数 n" value={zn} min={2} max={6} step={1} onChange={setZn} />
            <Slider
              label="方位频率 m"
              value={zm}
              min={0}
              max={zn}
              step={1}
              onChange={(v) => setZm(Math.min(v, zn))}
            />
            <Slider label="像差系数" value={zCoeff} min={-1} max={1} step={0.05} unit="λ" onChange={setZCoeff} />
            <p className="text-xs text-gray-500">
              W(r,θ) = Σ a_nm Z_n^m(r,θ)，低阶项对应定焦、散光、彗差、球差等
            </p>
          </div>
          <div className="lg:col-span-2">
            <ZernikeCanvas n={zn} m={zm} coefficient={zCoeff} wavelength={wavelength} />
          </div>
        </div>
      )}
    </div>
  );
}

export default ToolsPage;
