import { useState } from 'react';
import { Search, BookOpen } from 'lucide-react';
import type { CategoryInfo, CategoryKey } from '@/types';
import { getArticlesByCategory } from '@/content/articles';

/**
 * 分类页面组件
 * 职责：展示指定分类下的文章列表，支持搜索过滤
 */
interface CategoryPageProps {
  categoryKey: CategoryKey;
  categories: CategoryInfo[];
  onArticleClick: (slug: string) => void;
}

export function CategoryPage({
  categoryKey,
  categories,
  onArticleClick,
}: CategoryPageProps) {
  const category = categories.find((c) => c.key === categoryKey);
  const [searchQuery, setSearchQuery] = useState('');

  const articles = getArticlesByCategory(categoryKey);
  const normalized = searchQuery.trim().toLowerCase();
  const filteredArticles = normalized
    ? articles.filter(
        (a) =>
          a.title.toLowerCase().includes(normalized) ||
          a.excerpt.toLowerCase().includes(normalized)
      )
    : articles;

  if (!category) {
    return (
      <div className="flex flex-col items-center justify-center h-96">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">分类不存在</h2>
        <p className="text-gray-500">请选择有效的知识分类</p>
      </div>
    );
  }

  return (
    <div className="space-y-8 px-4 sm:px-6 lg:px-8 py-8">
      <div className="flex items-center justify-between gap-4">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">{category.title}</h1>
          <p className="text-gray-600 mt-1">{category.description}</p>
        </div>
        <div className="flex items-center gap-2 bg-white border border-gray-200 rounded-lg p-2 px-3">
          <Search className="w-4 h-4 text-gray-400" />
          <input
            type="text"
            placeholder="搜索本分类"
            aria-label="搜索本分类"
            className="w-36 px-2 py-1 text-sm border-none focus:ring-0 outline-none placeholder-gray-400 bg-transparent"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
          />
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {filteredArticles.length === 0 ? (
          <div className="col-span-3 flex flex-col items-center justify-center py-20 text-gray-500">
            <BookOpen className="w-10 h-10 mb-3 opacity-30" />
            <p>无匹配文章</p>
            <button
              onClick={() => setSearchQuery('')}
              className="mt-4 px-4 py-2 bg-indigo-600 text-white rounded-md text-sm font-medium hover:bg-indigo-700"
            >
              清除搜索
            </button>
          </div>
        ) : (
          filteredArticles.map((article) => (
            <button
              key={article.slug}
              className="text-left bg-white border border-gray-200 rounded-xl p-6 hover:shadow-md transition-shadow group"
              onClick={() => onArticleClick(article.slug)}
            >
              <h3 className="text-lg font-bold text-gray-900 mb-2 group-hover:text-indigo-600 transition">
                {article.title}
              </h3>
              <p className="text-gray-600 text-sm leading-relaxed">{article.excerpt}</p>
            </button>
          ))
        )}
      </div>
    </div>
  );
}
