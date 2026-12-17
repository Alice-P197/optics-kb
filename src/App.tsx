import { useState } from 'react';
import { Layout } from '@/components/Layout';
import { Navbar } from '@/components/Navbar';
import { Sidebar } from '@/components/Sidebar';
import { Home } from '@/pages/Home';
import { CategoryPage } from '@/pages/CategoryPage';
import { ArticlePage } from '@/pages/ArticlePage';
import { ToolsPage } from '@/pages/ToolsPage';
import { CATEGORIES } from '@/content/categories';
import type { CategoryKey } from '@/types';

/**
 * 主应用组件
 * 职责：路由分发和顶层布局，不包含具体业务逻辑
 */
export default function App() {
  const [view, setView] = useState<'home' | 'category' | 'article' | 'tools'>(() => {
    const p = new URLSearchParams(window.location.search);
    const v = p.get('view');
    if (v === 'tools') return 'tools';
    if (v === 'article' && p.get('slug')) return 'article';
    if (v === 'category' && p.get('cat')) return 'category';
    return 'home';
  });
  const [categoryKey, setCategoryKey] = useState<CategoryKey>(() => {
    const cat = new URLSearchParams(window.location.search).get('cat');
    return CATEGORIES.some((c) => c.key === cat) ? (cat as CategoryKey) : 'geometry';
  });
  const [articleSlug, setArticleSlug] = useState<string>(() => {
    const p = new URLSearchParams(window.location.search);
    return p.get('view') === 'article' ? p.get('slug') ?? '' : '';
  });

  const navigateToHome = () => {
    setView('home');
    setCategoryKey('geometry');
    setArticleSlug('');
  };

  const navigateToCategory = (key: string) => {
    setView('category');
    setCategoryKey(key as CategoryKey);
    setArticleSlug('');
  };

  const navigateToArticle = (slug: string) => {
    setView('article');
    setArticleSlug(slug);
  };

  const navigateToTools = () => {
    setView('tools');
    setArticleSlug('');
  };

  return (
    <Layout>
      <Navbar
        onNavigateHome={navigateToHome}
        onNavigateCategory={navigateToCategory}
        onNavigateTools={navigateToTools}
        onOpenArticle={navigateToArticle}
      />
      <div className="flex flex-col lg:flex-row h-[calc(100vh-4rem)] overflow-hidden">
        <Sidebar
          categories={CATEGORIES}
          activeCategory={categoryKey}
          onCategoryClick={navigateToCategory}
          onArticleClick={navigateToArticle}
        />
        <main className="flex-1 overflow-y-auto bg-gray-50">
          {view === 'home' && (
            <Home categories={CATEGORIES} onCategoryClick={navigateToCategory} />
          )}
          {view === 'category' && (
            <CategoryPage
              categoryKey={categoryKey}
              categories={CATEGORIES}
              onArticleClick={navigateToArticle}
            />
          )}
          {view === 'article' && (
            <ArticlePage
              slug={articleSlug}
              onBack={() => navigateToCategory(categoryKey)}
            />
          )}
          {view === 'tools' && <ToolsPage />}
        </main>
      </div>
    </Layout>
  );
}
