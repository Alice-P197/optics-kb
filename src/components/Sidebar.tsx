import { ChevronRight } from 'lucide-react';
import type { CategoryInfo } from '@/types';
import { ARTICLES } from '@/content/articles';

/**
 * 左侧目录组件
 * 职责：显示分类导航和文章列表，支持折叠和高亮
 */
interface SidebarProps {
  categories: CategoryInfo[];
  activeCategory: string;
  onCategoryClick: (key: string) => void;
  onArticleClick: (slug: string) => void;
}

export function Sidebar({
  categories,
  activeCategory,
  onCategoryClick,
  onArticleClick,
}: SidebarProps) {
  const activeArticles = ARTICLES.filter((a) => a.category === activeCategory);

  return (
    <aside className="hidden lg:w-80 lg:flex flex-col border-r border-gray-200 bg-white">
      <div className="p-4 border-b border-gray-200">
        <h2 className="text-sm font-semibold text-gray-500 uppercase tracking-wider mb-4">
          知识分类
        </h2>
        <nav className="space-y-1">
          {categories.map((cat) => {
            const isActive = activeCategory === cat.key;
            const count = ARTICLES.filter((a) => a.category === cat.key).length;
            return (
              <button
                key={cat.key}
                onClick={() => onCategoryClick(cat.key)}
                className={`sidebar-link ${isActive ? 'active' : 'inactive'} w-full text-left`}
              >
                <span>{cat.icon}</span>
                <span className="flex-1">{cat.title}</span>
                <span className="text-xs text-gray-400">{count} 篇</span>
              </button>
            );
          })}
        </nav>
      </div>

      <div className="p-4 flex-1 overflow-y-auto">
        <h2 className="text-sm font-semibold text-gray-500 uppercase tracking-wider mb-4">
          本分类文章
        </h2>
        <nav className="space-y-1">
          {activeArticles.map((article) => (
            <button
              key={article.slug}
              onClick={() => onArticleClick(article.slug)}
              className="sidebar-link w-full text-left text-sm"
            >
              <ChevronRight className="w-3 h-3 text-gray-400" />
              <span className="text-gray-700">{article.title}</span>
            </button>
          ))}
        </nav>
      </div>
    </aside>
  );
}
