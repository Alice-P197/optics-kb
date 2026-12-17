import { useState } from 'react';
import { Menu, X, Search, Globe, BookOpen } from 'lucide-react';

/**
 * 顶部导航组件
 * 职责：全局导航、搜索入口、主题切换
 */
export function Navbar({ onNavigateHome }: { onNavigateHome?: () => void }) {
  const [menuOpen, setMenuOpen] = useState(false);
  const [searchOpen, setSearchOpen] = useState(false);

  return (
    <header className="bg-white border-b border-gray-200 sticky top-0 z-50">
      <div className="flex items-center justify-between h-16 px-4 sm:px-6 lg:px-8">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 bg-indigo-600 rounded flex items-center justify-center text-white font-bold text-lg">
            <BookOpen className="w-5 h-5" />
          </div>
          <span className="font-bold text-xl tracking-tight text-gray-900">
            光学知识库
          </span>
        </div>

        <div className="hidden md:flex items-center gap-1">
          <a
            href="#"
            className="px-3 py-2 text-sm font-medium text-gray-700 hover:bg-gray-100 rounded-md transition"
            onClick={(e) => {
              e.preventDefault();
              onNavigateHome?.();
            }}
          >
            首页
          </a>
          <a
            href="#"
            className="px-3 py-2 text-sm font-medium text-gray-700 hover:bg-gray-100 rounded-md transition"
          >
            公式手册
          </a>
          <a
            href="#"
            className="px-3 py-2 text-sm font-medium text-gray-700 hover:bg-gray-100 rounded-md transition"
          >
            光学计算器
          </a>
        </div>

        <div className="flex items-center gap-3">
          <button
            className="p-2 text-gray-600 hover:text-gray-900 hover:bg-gray-100 rounded-md"
            onClick={() => setSearchOpen(true)}
            title="搜索"
          >
            <Search className="w-5 h-5" />
          </button>
          <button
            className="md:hidden p-2 text-gray-600 hover:text-gray-900 hover:bg-gray-100 rounded-md"
            onClick={() => setMenuOpen(true)}
            title="菜单"
          >
            <Menu className="w-5 h-5" />
          </button>
        </div>
      </div>

      {searchOpen && (
        <div className="bg-white border-b border-gray-200 px-4 py-3">
          <div className="max-w-7xl mx-auto relative">
            <input
              type="text"
              placeholder="搜索光学知识库..."
              className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition bg-gray-50"
              autoFocus
            />
            <Search className="w-4 h-4 text-gray-400 absolute left-3 top-2.5" />
            <button
              className="absolute right-3 top-2 text-gray-600 hover:text-gray-900"
              onClick={() => setSearchOpen(false)}
            >
              <X className="w-4 h-4" />
            </button>
          </div>
        </div>
      )}
    </header>
  );
}
