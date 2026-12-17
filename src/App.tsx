import { useState } from 'react';
import { Layout } from '@/components/Layout';
import { Navbar } from '@/components/Navbar';
import { Sidebar } from '@/components/Sidebar';
import { Home } from '@/pages/Home';
import { CategoryPage } from '@/pages/CategoryPage';
import { ArticlePage } from '@/pages/ArticlePage';
import { IndexPage } from '@/pages/IndexPage';
import { CodePage } from '@/pages/CodePage';
import { CATEGORIES } from '@/content/categories';
import { getArticleBySlug } from '@/content/articles';
import type { CategoryKey } from '@/types';

type View = 'home' | 'category' | 'article' | 'index' | 'code';

/**
 * 主应用组件
 * 职责：路由分发和顶层布局，不包含具体业务逻辑
 */
export default function App() {
  const [view, setView] = useState<View>(() => {
    const p = new URLSearchParams(window.location.search);
    const v = p.get('view');
    if (v === 'index') return 'index';
    if (v === 'code') return 'code';
    if (v === 'article' && p.get('slug')) return 'article';
    if (v === 'category' && p.get('cat')) return 'category';
    return 'home';
  });
  const [categoryKey, setCategoryKey] = useState<CategoryKey>(() => {
    const cat = new URLSearchParams(window.location.search).get('cat');
    return CATEGORIES.some((c) => c.key === cat) ? (cat as CategoryKey) : 'doe';
  });
  const [articleSlug, setArticleSlug] = useState<string>(() => {
    const p = new URLSearchParams(window.location.search);
    return p.get('view') === 'article' ? p.get('slug') ?? '' : '';
  });

  const navigateToHome = () => {
    setView('home');
    setCategoryKey('doe');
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

  const navigateToIndex = () => {
    setView('index');
    setArticleSlug('');
  };

  const navigateToCode = () => {
    setView('code');
    setArticleSlug('');
  };

  const handleArticleBack = () => {
    const cat = getArticleBySlug(articleSlug)?.category;
    if (cat) {
      setView('category');
      setCategoryKey(cat);
      setArticleSlug('');
    } else {
      setView('index');
      setArticleSlug('');
    }
  };

  return (
    <Layout>
      <Navbar
        onNavigateHome={navigateToHome}
        onNavigateIndex={navigateToIndex}
        onNavigateCode={navigateToCode}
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
            <Home
              categories={CATEGORIES}
              onCategoryClick={navigateToCategory}
              onArticleClick={navigateToArticle}
            />
          )}
          {view === 'category' && (
            <CategoryPage
              categoryKey={categoryKey}
              categories={CATEGORIES}
              onArticleClick={navigateToArticle}
            />
          )}
          {view === 'article' && <ArticlePage slug={articleSlug} onBack={handleArticleBack} />}
          {view === 'index' && (
            <IndexPage categories={CATEGORIES} onArticleClick={navigateToArticle} />
          )}
          {view === 'code' && <CodePage />}
        </main>
      </div>
    </Layout>
  );
}
