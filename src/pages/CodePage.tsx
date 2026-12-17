import { useEffect, useState } from 'react';
import { CODE_FILES } from '@/content/code';

/**
 * 算法库页
 * 职责：列出可运行算法，并展示选中算法的源码
 */
export function CodePage() {
  const [selected, setSelected] = useState<string>(CODE_FILES[0]?.file ?? '');
  const [code, setCode] = useState('');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!selected) return;
    let cancelled = false;
    setLoading(true);
    fetch(`${import.meta.env.BASE_URL}knowledge/code/${selected}`)
      .then((res) => (res.ok ? res.text() : Promise.reject(new Error(`HTTP ${res.status}`))))
      .then((text) => {
        if (!cancelled) {
          setCode(text);
          setLoading(false);
        }
      })
      .catch(() => {
        if (!cancelled) {
          setCode('无法加载该文件');
          setLoading(false);
        }
      });
    return () => {
      cancelled = true;
    };
  }, [selected]);

  const base = import.meta.env.BASE_URL;

  return (
    <div className="px-4 sm:px-6 lg:px-8 py-8 space-y-6">
      <h1 className="text-3xl font-bold text-gray-900">算法库</h1>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
        <nav className="space-y-1 lg:max-h-[70vh] overflow-y-auto pr-1">
          {CODE_FILES.map((f) => (
            <button
              key={f.file}
              onClick={() => setSelected(f.file)}
              className={`block w-full text-left px-3 py-2 rounded-lg text-sm transition-colors ${
                selected === f.file
                  ? 'bg-indigo-600 text-white'
                  : 'text-gray-700 hover:bg-gray-200/70'
              }`}
            >
              <div className="font-mono text-xs">{f.file}</div>
              <div
                className={`text-xs mt-0.5 ${
                  selected === f.file ? 'text-indigo-100' : 'text-gray-400'
                }`}
              >
                {f.desc}
              </div>
            </button>
          ))}
        </nav>

        <div className="lg:col-span-3 min-w-0">
          <div className="flex items-center justify-between mb-2">
            <div className="font-mono text-sm text-gray-700">{selected}</div>
            <a
              href={`${base}knowledge/code/${selected}`}
              download={selected}
              className="px-3 py-1.5 text-xs bg-white border border-gray-200 rounded-md text-gray-700 hover:border-indigo-300 hover:text-indigo-600 transition-colors"
            >
              下载
            </a>
          </div>
          {loading ? (
            <div className="text-gray-400 text-sm py-8">加载中...</div>
          ) : (
            <pre className="bg-gray-900 text-gray-100 rounded-lg p-4 text-xs leading-relaxed overflow-auto max-h-[70vh] font-mono">
              {code}
            </pre>
          )}
          {CODE_FILES.find((f) => f.file === selected) && (
            <p className="text-xs text-gray-500 mt-2">
              自检：{CODE_FILES.find((f) => f.file === selected)?.selftest}
            </p>
          )}
        </div>
      </div>
    </div>
  );
}

export default CodePage;
