import { useState } from 'react';
import { Play, RefreshCw, Calculator } from 'lucide-react';
import {
  thinLensImaging,
  numericalAperture,
  rayleighCriterion,
  depthOfField,
  axialChromaticAberration,
  lateralChromaticAberration,
} from '@/utils/optics';

/**
 * 光学计算器组件
 * 职责：提供可独立验证的光学参数计算，适用于博士级教学与设计参考
 * 所有计算逻辑位于 src/utils/optics.ts，此组件仅负责 UI 交互
 */
export function OpticalCalculator() {
  const [tab, setTab] = useState<'thinLens' | 'na' | 'rayleigh' | 'dof' | 'chromatic'>('thinLens');

  // 薄透镜成像
  const [u, setU] = useState('100');
  const [f, setF] = useState('50');
  const [lensResult, setLensResult] = useState<{ v: number; m: number } | null>(null);
  const [lensError, setLensError] = useState<string>('');

  // 数值孔径
  const [n, setN] = useState('1.5');
  const [theta, setTheta] = useState('30');
  const [naResult, setNaResult] = useState<number | null>(null);

  // 衍射极限
  const [lambda, setLambda] = useState('550');
  const [diameter, setDiameter] = useState('25');
  const [rayleighResult, setRayleighResult] = useState<number | null>(null);

  // 景深
  const [focalLen, setFocalLen] = useState('50');
  const [fNumber, setFNumber] = useState('2.8');
  const [coc, setCoc] = useState('0.03');
  const [focusDist, setFocusDist] = useState('1000');
  const [dofResult, setDofResult] = useState<{ near: number; far: number; total: number } | null>(null);

  // 色差
  const [fD, setFD] = useState('100');
  const [fF, setFF] = useState('100.5');
  const [fC, setFC] = useState('99.5');
  const [chromaticResult, setChromaticResult] = useState<number | null>(null);

  const calculateThinLens = () => {
    const uVal = parseFloat(u);
    const fVal = parseFloat(f);
    if (!uVal || !fVal) {
      setLensError('请输入有效数值');
      return;
    }
    try {
      setLensError('');
      const result = thinLensImaging(uVal, fVal);
      setLensResult({ v: result.imageDistance, m: result.magnification });
    } catch (e) {
      setLensError(e instanceof Error ? e.message : '计算错误');
      setLensResult(null);
    }
  };

  const calculateNA = () => {
    const nVal = parseFloat(n);
    const thetaVal = parseFloat(theta);
    if (!nVal || !thetaVal) return;
    setNaResult(numericalAperture(nVal, (thetaVal * Math.PI) / 180));
  };

  const calculateRayleigh = () => {
    const lambdaVal = parseFloat(lambda);
    const dVal = parseFloat(diameter);
    if (!lambdaVal || !dVal) return;
    setRayleighResult(rayleighCriterion(lambdaVal, dVal));
  };

  const calculateDoF = () => {
    const fVal = parseFloat(focalLen);
    const NVal = parseFloat(fNumber);
    const cVal = parseFloat(coc);
    const uVal = parseFloat(focusDist);
    if (!fVal || !NVal || !cVal || !uVal) return;
    setDofResult(depthOfField(fVal, NVal, cVal, uVal));
  };

  const calculateChromatic = () => {
    const fDVal = parseFloat(fD);
    const fFVal = parseFloat(fF);
    const fCVal = parseFloat(fC);
    if (!fDVal || !fFVal || !fCVal) return;
    setChromaticResult(axialChromaticAberration(fDVal, fFVal, fCVal));
  };

  const tabs = [
    { key: 'thinLens', label: '薄透镜成像', icon: <Calculator className="w-4 h-4" /> },
    { key: 'na', label: '数值孔径 NA', icon: <Play className="w-4 h-4" /> },
    { key: 'rayleigh', label: '衍射极限 (Rayleigh)', icon: <RefreshCw className="w-4 h-4" /> },
    { key: 'dof', label: '景深计算', icon: <Calculator className="w-4 h-4" /> },
    { key: 'chromatic', label: '轴向色差', icon: <RefreshCw className="w-4 h-4" /> },
  ];

  return (
    <div className="space-y-6">
      <div className="calc-card">
        <div className="flex items-center gap-2 mb-4">
          <Calculator className="w-5 h-5 text-indigo-600" />
          <h3 className="text-lg font-bold text-gray-900">光学参数计算器</h3>
          <p className="text-sm text-gray-500 ml-2">基于标准光学公式，所有计算均可独立验证</p>
        </div>

        <div className="flex gap-4 mb-6 border-b border-gray-100 pb-2">
          {tabs.map((t) => (
            <button
              key={t.key}
              onClick={() => setTab(t.key as 'thinLens' | 'na' | 'rayleigh' | 'dof' | 'chromatic')}
              className={`flex items-center gap-2 px-3 py-2 text-sm rounded-md transition-colors ${
                tab === t.key
                  ? 'bg-indigo-50 text-indigo-700 font-medium'
                  : 'text-gray-500 hover:text-gray-900 hover:bg-gray-50'
              }`}
            >
              {t.icon} {t.label}
            </button>
          ))}
        </div>

        {tab === 'thinLens' && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="space-y-3">
              <label className="text-sm font-medium text-gray-700">物距 u (mm)</label>
              <input
                className="calc-input"
                value={u}
                onChange={(e) => setU(e.target.value)}
                placeholder="例如 100"
              />
              <label className="text-sm font-medium text-gray-700">焦距 f (mm)</label>
              <input
                className="calc-input"
                value={f}
                onChange={(e) => setF(e.target.value)}
                placeholder="例如 50"
              />
              <button
                onClick={calculateThinLens}
                className="w-full py-2 bg-indigo-600 text-white rounded-md text-sm font-medium hover:bg-indigo-700 disabled:opacity-50"
              >
                计算成像
              </button>
              {lensError && <p className="text-sm text-red-600">{lensError}</p>}
            </div>
            <div className="space-y-3">
              {lensResult ? (
                <div className="calc-result">
                  <p className="text-sm text-gray-600">计算结果</p>
                  <p className="text-lg font-bold">像距 v：{lensResult.v.toFixed(2)} mm</p>
                  <p className="text-lg font-bold">放大率 m：{lensResult.m.toFixed(3)}</p>
                  <p className="text-xs text-gray-500 mt-2">
                    {lensResult.v > 0 ? '实像' : '虚像'} ·
                    {lensResult.m < 0 ? '倒立' : '正立'} ·
                    {Math.abs(lensResult.m) > 1 ? '放大' : Math.abs(lensResult.m) < 1 ? '缩小' : '等大'}
                  </p>
                </div>
              ) : (
                <div className="text-gray-400 text-sm italic">请输入参数并点击计算</div>
              )}
            </div>
          </div>
        )}

        {tab === 'na' && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="space-y-3">
              <label className="text-sm font-medium text-gray-700">介质折射率 n</label>
              <input
                className="calc-input"
                value={n}
                onChange={(e) => setN(e.target.value)}
                placeholder="例如 1.5"
              />
              <label className="text-sm font-medium text-gray-700">半夹角 θ (度)</label>
              <input
                className="calc-input"
                value={theta}
                onChange={(e) => setTheta(e.target.value)}
                placeholder="例如 30"
              />
              <button
                onClick={calculateNA}
                className="w-full py-2 bg-indigo-600 text-white rounded-md text-sm font-medium hover:bg-indigo-700"
              >
                计算 NA
              </button>
            </div>
            <div className="space-y-3">
              {naResult !== null ? (
                <div className="calc-result">
                  <p className="text-sm text-gray-600">计算结果</p>
                  <p className="text-3xl font-bold text-indigo-600">{naResult.toFixed(4)}</p>
                  <p className="text-xs text-gray-500 mt-2">数值孔径 NA = n × sin(θ)</p>
                </div>
              ) : (
                <div className="text-gray-400 text-sm italic">请输入参数并点击计算</div>
              )}
            </div>
          </div>
        )}

        {tab === 'rayleigh' && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="space-y-3">
              <label className="text-sm font-medium text-gray-700">波长 λ (nm)</label>
              <input
                className="calc-input"
                value={lambda}
                onChange={(e) => setLambda(e.target.value)}
                placeholder="例如 550"
              />
              <label className="text-sm font-medium text-gray-700">孔径直径 D (mm)</label>
              <input
                className="calc-input"
                value={diameter}
                onChange={(e) => setDiameter(e.target.value)}
                placeholder="例如 25"
              />
              <button
                onClick={calculateRayleigh}
                className="w-full py-2 bg-indigo-600 text-white rounded-md text-sm font-medium hover:bg-indigo-700"
              >
                计算衍射极限
              </button>
            </div>
            <div className="space-y-3">
              {rayleighResult !== null ? (
                <div className="calc-result">
                  <p className="text-sm text-gray-600">计算结果</p>
                  <p className="text-3xl font-bold text-indigo-600">{rayleighResult.toExponential(4)} rad</p>
                  <p className="text-xs text-gray-500 mt-2">θ_min = 1.22 × λ / D (Rayleigh 标准)</p>
                </div>
              ) : (
                <div className="text-gray-400 text-sm italic">请输入参数并点击计算</div>
              )}
            </div>
          </div>
        )}

        {tab === 'dof' && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="space-y-3">
              <label className="text-sm font-medium text-gray-700">焦距 f (mm)</label>
              <input className="calc-input" value={focalLen} onChange={(e) => setFocalLen(e.target.value)} />
              <label className="text-sm font-medium text-gray-700">F 数</label>
              <input className="calc-input" value={fNumber} onChange={(e) => setFNumber(e.target.value)} />
              <label className="text-sm font-medium text-gray-700">允许混淆圆 c (mm)</label>
              <input className="calc-input" value={coc} onChange={(e) => setCoc(e.target.value)} />
              <label className="text-sm font-medium text-gray-700">对焦距离 u (mm)</label>
              <input className="calc-input" value={focusDist} onChange={(e) => setFocusDist(e.target.value)} />
              <button
                onClick={calculateDoF}
                className="w-full py-2 bg-indigo-600 text-white rounded-md text-sm font-medium hover:bg-indigo-700"
              >
                计算景深
              </button>
            </div>
            <div className="space-y-3">
              {dofResult ? (
                <div className="calc-result">
                  <p className="text-sm text-gray-600">计算结果</p>
                  <p className="text-lg font-bold">最近可接受距离：{dofResult.near.toFixed(1)} mm</p>
                  <p className="text-lg font-bold">
                    最远可接受距离：{dofResult.far === Infinity ? '∞' : dofResult.far.toFixed(1)} mm
                  </p>
                  <p className="text-lg font-bold">景深总量：{dofResult.total === Infinity ? '∞' : dofResult.total.toFixed(1)} mm</p>
                </div>
              ) : (
                <div className="text-gray-400 text-sm italic">请输入参数并点击计算</div>
              )}
            </div>
          </div>
        )}

        {tab === 'chromatic' && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="space-y-3">
              <label className="text-sm font-medium text-gray-700">d 线焦距 f_D (mm)</label>
              <input className="calc-input" value={fD} onChange={(e) => setFD(e.target.value)} />
              <label className="text-sm font-medium text-gray-700">F 线焦距 f_F (mm)</label>
              <input className="calc-input" value={fF} onChange={(e) => setFF(e.target.value)} />
              <label className="text-sm font-medium text-gray-700">C 线焦距 f_C (mm)</label>
              <input className="calc-input" value={fC} onChange={(e) => setFC(e.target.value)} />
              <button
                onClick={calculateChromatic}
                className="w-full py-2 bg-indigo-600 text-white rounded-md text-sm font-medium hover:bg-indigo-700"
              >
                计算色差
              </button>
            </div>
            <div className="space-y-3">
              {chromaticResult !== null ? (
                <div className="calc-result">
                  <p className="text-sm text-gray-600">计算结果</p>
                  <p className="text-3xl font-bold text-indigo-600">{chromaticResult.toFixed(3)} mm</p>
                  <p className="text-xs text-gray-500 mt-2">轴向色差 = f_F - f_C</p>
                </div>
              ) : (
                <div className="text-gray-400 text-sm italic">请输入参数并点击计算</div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
