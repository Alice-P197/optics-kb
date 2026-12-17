import { useState, useEffect } from 'react';
import { ArrowLeft, BookOpen } from 'lucide-react';
import { MathBlock } from '@/components/MathBlock';
import { renderMarkdown } from '@/utils/markdown';
import { getCategoryByKey } from '@/content/categories';

/**
 * 文章前置元数据接口
 */
interface ArticleFrontMatter {
  title: string;
  subtitle?: string;
  category: string;
  level: 'undergraduate' | 'graduate' | 'phd';
  tags: string[];
  lastUpdated: string;
  references?: string[];
}

/**
 * 文章数据接口
 */
interface ArticleData {
  frontMatter: ArticleFrontMatter;
  content: string;
}

/**
 * 解析 Markdown 前置元数据 (YAML front matter)
 * 格式：---\nkey: value\n---\n内容
 */
function parseFrontMatter(markdown: string): {
  frontMatter: ArticleFrontMatter;
  content: string;
} {
  const frontMatterRegex = /^---\n([\s\S]*?)\n---\n([\s\S]*)$/;
  const match = markdown.match(frontMatterRegex);

  if (!match) {
    return {
      frontMatter: {
        title: '未命名',
        category: 'geometry',
        level: 'undergraduate',
        tags: [],
        lastUpdated: new Date().toISOString().split('T')[0],
      },
      content: markdown,
    };
  }

  const [, yaml, content] = match;
  const frontMatter: Partial<ArticleFrontMatter> = {};

  yaml.split('\n').forEach((line) => {
    const colonIndex = line.indexOf(':');
    if (colonIndex > 0) {
      const key = line.slice(0, colonIndex).trim();
      const value = line.slice(colonIndex + 1).trim();
      if (key === 'tags') {
        frontMatter.tags = value
          .replace(/^\[|\]$/g, '')
          .split(',')
          .map((t) => t.trim().replace(/^["']|["']$/g, ''))
          .filter(Boolean);
      } else if (key === 'level') {
        frontMatter.level = value as ArticleFrontMatter['level'];
      } else if (key === 'category') {
        frontMatter.category = value;
      } else {
        (frontMatter as Record<string, unknown>)[key] = value;
      }
    }
  });

  return {
    frontMatter: {
      title: frontMatter.title || '未命名',
      subtitle: frontMatter.subtitle,
      category: frontMatter.category || 'geometry',
      level: frontMatter.level || 'undergraduate',
      tags: frontMatter.tags || [],
      lastUpdated:
        frontMatter.lastUpdated || new Date().toISOString().split('T')[0],
      references: frontMatter.references
        ? String(frontMatter.references).split(',').map((r) => r.trim())
        : undefined,
    },
    content,
  };
}

/**
 * 文章详情页组件
 * 职责：从 /docs/{slug}.md 动态加载 Markdown，解析前置元数据，渲染文章内容
 * 支持 KaTeX 数学公式渲染
 */
interface ArticlePageProps {
  slug: string;
  onBack: () => void;
}

export function ArticlePage({ slug, onBack }: ArticlePageProps) {
  const [article, setArticle] = useState<ArticleData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string>('');

  useEffect(() => {
    let cancelled = false;

    async function fetchArticle() {
      try {
        setLoading(true);
        setError('');
        const response = await fetch(`${import.meta.env.BASE_URL}docs/${slug}.md`);
        if (!response.ok) {
          throw new Error(`文章未找到: ${slug}`);
        }
        const markdown = await response.text();
        const parsed = parseFrontMatter(markdown);
        if (!cancelled) {
          setArticle(parsed);
          setLoading(false);
        }
      } catch (err) {
        if (!cancelled) {
          setError(err instanceof Error ? err.message : '加载失败');
          setLoading(false);
        }
      }
    }

    fetchArticle();

    return () => {
      cancelled = true;
    };
  }, [slug]);

  const levelLabel = (level: string): string => {
    if (level === 'phd') return 'PhD 级';
    if (level === 'graduate') return '研究生级';
    return '本科级';
  };

  const levelColor = (level: string): string => {
    if (level === 'phd') return 'bg-red-50 text-red-600';
    if (level === 'graduate') return 'bg-indigo-50 text-indigo-600';
    return 'bg-gray-50 text-gray-600';
  };

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center h-96">
        <p className="text-gray-500">加载中...</p>
      </div>
    );
  }

  if (error || !article) {
    return (
      <div className="flex flex-col items-center justify-center h-96 text-center">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">
          {error || '文章未找到'}
        </h2>
        <button
          onClick={onBack}
          className="mt-4 px-4 py-2 bg-indigo-600 text-white rounded-md text-sm font-medium hover:bg-indigo-700"
        >
          返回分类页
        </button>
      </div>
    );
  }

  const { frontMatter, content } = article;

  return (
    <div className="max-w-3xl mx-auto space-y-8">
      <div className="flex items-center gap-3 mb-6">
        <button
          onClick={onBack}
          className="flex items-center gap-1 text-sm text-gray-600 hover:text-indigo-600"
        >
          <ArrowLeft className="w-4 h-4" /> 返回
        </button>
        <span
          className={`text-xs font-bold px-2 py-1 rounded ${levelColor(frontMatter.level)}`}
        >
          {levelLabel(frontMatter.level)}
        </span>
      </div>

      <h1 className="text-3xl font-bold text-gray-900 mb-2">
        {frontMatter.title}
      </h1>
      <p className="text-gray-600 mb-6 flex items-center gap-4 text-sm">
        <span>{getCategoryByKey(frontMatter.category)?.title ?? frontMatter.category}</span>
        <span>{frontMatter.lastUpdated}</span>
        <span>光学知识库 · 博士级专题内容</span>
      </p>

      <div className="bg-white border border-gray-200 rounded-lg p-8 shadow-sm prose prose-lg max-w-none">
        <MathBlock children={renderMarkdown(content)} />
      </div>

      {frontMatter.tags.length > 0 && (
        <div className="flex flex-wrap gap-2">
          {frontMatter.tags.map((tag) => (
            <span
              key={tag}
              className="px-2.5 py-1 rounded-full bg-gray-100 text-gray-600 text-xs font-medium"
            >
              #{tag}
            </span>
          ))}
        </div>
      )}

      <div className="border-t border-gray-200 pt-6">
        <p className="text-sm text-gray-500">
          本文内容基于标准光学教材与论文，所有公式均可独立验证。如有疑问，欢迎通过 GitHub Issue 提出。
        </p>
      </div>
    </div>
  );
}

export default ArticlePage;
