import { AlertTriangle } from 'lucide-react';

/**
 * 404 页面组件
 * 职责：处理路由不匹配的情况，提供返回首页的入口
 */
export function NotFound() {
  return (
    <div className="flex flex-col items-center justify-center h-[60vh] text-center">
      <div className="bg-gray-100 rounded-full p-4 mb-6 inline-block">
        <AlertTriangle className="w-12 h-12 text-gray-400" />
      </div>
      <h1 className="text-4xl font-bold text-gray-900 mb-2">404</h1>
      <p className="text-gray-600 mb-8">页面未找到</p>
      <button
        onClick={() => window.location.reload()}
        className="px-6 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700 transition"
      >
        返回首页
      </button>
    </div>
  );
}
