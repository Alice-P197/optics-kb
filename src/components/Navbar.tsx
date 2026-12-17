import { useState } from 'react';
import { Menu, X, Search, BookOpen } from 'lucide-react';
import { ARTICLES } from '@/content/articles';

/**
 * 顶部导航组件
 * 职责：全局导航、搜索入口
 */
interface NavbarProps {
  onNavigateHome?: () => void;
  onNavigateCategory?: (key: string) => void;
  onNavigateTools?: () => void;
  onOpenArticle?: (slug: string) => void;
}

export function Navbar({
  onNavigateHome,
  onNavigateCategory,
  onNavigateTools,
  onOpenArticle,
}: NavbarProps) {
  const [menuOpen, setMenuOpen] = useState(false);
  const [searchOpen, setSearchOpen] = useState(false);
  const [query, setQuery] = useState('');

  const normalized = query.trim().toLowerCase();
  const results = normalized
    ? ARTICLES.filter(
        (a) =>
          a.title.toLowerCase().includes(normalized) ||
          a.excerpt.toLowerCase().includes(normalized) ||
          a.slug.includes(normalized)
      )
    : [];

  const handleOpenArticle = (slug: string) => {
    onOpenArticle?.(slug);
    setSearchOpen(false);
    setQuery('');
  };

  const handleSearchSubmit = () => {
    if (results.length > 0) handleOpenArticle(results[0].slug);
  };

  return (
    <header className="bg-white border-b border-gray-200 sticky top-0 z-50">
      <div className="flex items-center justify-between h-16 px-4 sm:px-6 lg:px-8">
        <button
          className="flex items-center gap-2"
          onClick={() => onNavigateHome?.()}
        >
          <div className="w-8 h-8 bg-indigo-600 rounded flex items-center justify-center text-white font-bold text-lg">
            <BookOpen className="w-5 h-5" />
          </div>
          <span className="font-bold text-xl tracking-tight text-gray-900">
            光学知识库
          </span>
        </button>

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
            onClick={(e) => {
              e.preventDefault();
              onNavigateCategory?.('formulas');
            }}
          >
            公式手册
          </a>
          <a
            href="#"
            className="px-3 py-2 text-sm font-medium text-gray-700 hover:bg-gray-100 rounded-md transition"
            onClick={(e) => {
              e.preventDefault();
              onNavigateTools?.();
            }}
          >
            交互工具
          </a>
        </div>

        <div className="flex items-center gap-3">
          <button
            className="p-2 text-gray-600 hover:text-gray-900 hover:bg-gray-100 rounded-md"
            onClick={() => setSearchOpen((v) => !v)}
            title="搜索"
            aria-label="搜索"
          >
            <Search className="w-5 h-5" />
          </button>
          <button
            className="md:hidden p-2 text-gray-600 hover:text-gray-900 hover:bg-gray-100 rounded-md"
            onClick={() => setMenuOpen((v) => !v)}
            title="菜单"
            aria-label="菜单"
          >
            <Menu className="w-5 h-5" />
          </button>
        </div>
      </div>

      {searchOpen && (
        <div className="bg-white border-t border-gray-200 px-4 py-3">
          <div className="max-w-7xl mx-auto relative">
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === 'Enter') handleSearchSubmit();
              }}
              placeholder="搜索"
              aria-label="搜索"
              className="w-full pl-10 pr-10 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition bg-gray-50"
              autoFocus
            />
            <Search className="w-4 h-4 text-gray-400 absolute left-3 top-2.5" />
            <button
              className="absolute right-3 top-2 text-gray-600 hover:text-gray-900"
              onClick={() => {
                setSearchOpen(false);
                setQuery('');
              }}
              aria-label="关闭搜索"
            >
              <X className="w-4 h-4" />
            </button>

            {normalized && (
              <div className="absolute top-full left-0 right-0 mt-1 bg-white border border-gray-200 rounded-lg shadow-lg z-40 max-h-80 overflow-y-auto">
                {results.length === 0 ? (
                  <div className="px-4 py-3 text-sm text-gray-500">无匹配结果</div>
                ) : (
                  results.map((a) => (
                    <button
                      key={a.slug}
                      onClick={() => handleOpenArticle(a.slug)}
                      className="block w-full text-left px-4 py-3 hover:bg-gray-50 border-b border-gray-100 last:border-0"
                    >
                      <div className="text-sm font-medium text-gray-900">{a.title}</div>
                      <div className="text-xs text-gray-500 mt-0.5">{a.excerpt}</div>
                    </button>
                  ))
                )}
              </div>
            )}
          </div>
        </div>
      )}

      {menuOpen && (
        <div className="md:hidden border-t border-gray-200 bg-white px-4 py-3 space-y-1">
          <button
            onClick={() => {
              setMenuOpen(false);
              onNavigateHome?.();
            }}
            className="block w-full text-left px-3 py-2 text-sm text-gray-700 hover:bg-gray-100 rounded"
          >
            首页
          </button>
          <button
            onClick={() => {
              setMenuOpen(false);
              onNavigateCategory?.('formulas');
            }}
            className="block w-full text-left px-3 py-2 text-sm text-gray-700 hover:bg-gray-100 rounded"
          >
            公式手册
          </button>
          <button
            onClick={() => {
              setMenuOpen(false);
              onNavigateTools?.();
            }}
            className="block w-full text-left px-3 py-2 text-sm text-gray-700 hover:bg-gray-100 rounded"
          >
            交互工具
          </button>
        </div>
      )}
    </header>
  );
}
