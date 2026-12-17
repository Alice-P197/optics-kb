import type { CategoryInfo } from '@/types';
import { getArticlesByCategory } from '@/content/articles';

/**
 * 索引页
 * 职责：按分类列出全部文章，并提供说明/审计文档入口
 */
interface IndexPageProps {
  categories: CategoryInfo[];
  onArticleClick: (slug: string) => void;
}

const DOCS = [
  { slug: 'README', title: '说明与许可' },
  { slug: 'AUDIT', title: '审计报告' },
  { slug: 'local_pdfs', title: '本机文献' },
];

export function IndexPage({ categories, onArticleClick }: IndexPageProps) {
  return (
    <div className="px-4 sm:px-6 lg:px-8 py-8 max-w-4xl space-y-8">
      <h1 className="text-3xl font-bold text-gray-900">索引</h1>

      {categories.map((cat) => {
        const list = getArticlesByCategory(cat.key);
        return (
          <section key={cat.key} className="space-y-3">
            <h2 className="text-xl font-bold text-gray-900">
              {cat.title}
              <span className="ml-2 text-sm font-normal text-gray-400">{list.length} 篇</span>
            </h2>
            <div className="space-y-2">
              {list.map((a) => (
                <button
                  key={a.slug}
                  onClick={() => onArticleClick(a.slug)}
                  className="block w-full text-left px-4 py-3 bg-white border border-gray-200 rounded-lg hover:border-indigo-300 hover:bg-indigo-50/40 transition-colors"
                >
                  <div className="font-medium text-gray-900">{a.title}</div>
                  <div className="text-sm text-gray-500 mt-1 line-clamp-1">{a.excerpt}</div>
                </button>
              ))}
            </div>
          </section>
        );
      })}

      <section className="space-y-3">
        <h2 className="text-xl font-bold text-gray-900">文档</h2>
        <div className="flex flex-wrap gap-2">
          {DOCS.map((d) => (
            <button
              key={d.slug}
              onClick={() => onArticleClick(d.slug)}
              className="px-4 py-2 bg-white border border-gray-200 rounded-lg text-sm text-gray-700 hover:border-indigo-300 hover:text-indigo-600 transition-colors"
            >
              {d.title}
            </button>
          ))}
        </div>
      </section>
    </div>
  );
}

export default IndexPage;
