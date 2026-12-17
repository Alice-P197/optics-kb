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
  const filteredArticles = articles.filter(
    (a) =>
      a.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
      a.excerpt.toLowerCase().includes(searchQuery.toLowerCase())
  );

  if (!category) {
    return (
      <div className="flex flex-col items-center justify-center h-96">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">分类不存在</h2>
        <p className="text-gray-500">请选择有效的知识分类</p>
      </div>
    );
  }

  return (
    <div className="space-y-8">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">{category.title}</h1>
          <p className="text-gray-600">{category.description}</p>
        </div>
        <div className="flex items-center gap-2 bg-white border border-gray-200 rounded-lg p-3">
          <Search className="w-4 h-4 text-gray-400" />
          <input
            type="text"
            placeholder="搜索本分类文章..."
            className="w-full px-3 py-1 text-sm border-none focus:ring-0 outline-none placeholder-gray-400"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
          />
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {filteredArticles.length === 0 ? (
          <div className="col-span-3 text-center py-20 text-gray-500">
            <BookOpen className="w-12 h-12 mx-auto mb-4 opacity-20" />
            <p className="text-lg">未找到匹配的文章</p>
          </div>
        ) : (
          filteredArticles.map((article) => (
            <div
              key={article.slug}
              className="bg-white border border-gray-200 rounded-xl p-6 hover:shadow-md transition-shadow group cursor-pointer"
              onClick={() => onArticleClick(article.slug)}
            >
              <div className="flex items-start justify-between mb-4">
                <div className="flex items-center gap-2">
                  <BookOpen className="w-4 h-4 text-gray-400" />
                  <span
                    className={`text-xs font-bold px-2 py-1 rounded ${
                      article.level === 'phd'
                        ? 'bg-red-50 text-red-600'
                        : article.level === 'graduate'
                          ? 'bg-indigo-50 text-indigo-600'
                          : 'bg-gray-50 text-gray-600'
                    }`}
                  >
                    {article.level === 'phd'
                      ? 'PhD'
                      : article.level === 'graduate'
                        ? '研究生'
                        : '本科'}
                  </span>
                </div>
              </div>
              <h3 className="text-lg font-bold text-gray-900 mb-2 group-hover:text-indigo-600 transition">
                {article.title}
              </h3>
              <p className="text-gray-600 text-sm leading-relaxed mb-4">{article.excerpt}</p>
              <div className="flex items-center justify-between">
                <span className="text-xs text-gray-400">点击阅读</span>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}
