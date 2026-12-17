/**
 * Markdown 加载钩子
 * 职责：从 content 目录加载 Markdown 文章，解析前置元数据
 */

import type { Article, ArticleFrontMatter } from '@/types';

const CONTENT_BASE = new URL(
  '../content/',
  import.meta.url
).pathname;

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
          .split(',')
          .map((t) => t.trim())
          .filter(Boolean);
      } else if (key === 'level') {
        frontMatter.level = value as ArticleFrontMatter['level'];
      } else if (key === 'category') {
        frontMatter.category = value as CategoryKey;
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
      lastUpdated: frontMatter.lastUpdated || new Date().toISOString().split('T')[0],
      references: frontMatter.references
        ? String(frontMatter.references).split(',').map((r) => r.trim())
        : undefined,
    },
    content,
  };
}

/** 分类键类型 */
type CategoryKey =
  | 'geometry'
  | 'physical'
  | 'wave'
  | 'design'
  | 'simulation'
  | 'components'
  | 'formulas';

/**
 * 加载指定分类的文章
 * 注意：在 Vite 构建时，需要将 content 目录作为静态资源处理
 * 此函数返回文章的元数据和原始 Markdown 内容
 */
export async function loadArticle(slug: string): Promise<Article | null> {
  try {
    // 在浏览器环境中，通过 fetch 加载
    const response = await fetch(`${CONTENT_BASE}${slug}.md`);
    if (!response.ok) return null;
    const markdown = await response.text();
    const { frontMatter, content } = parseFrontMatter(markdown);
    return {
      slug,
      frontMatter,
      content,
    };
  } catch {
    return null;
  }
}

/**
 * 加载所有文章的元数据列表
 * 由于 Vite 的静态资源处理限制，此函数需要配合 glob 导入使用
 * 在构建时应替换为静态索引文件
 */
export async function loadArticleIndex(): Promise<ArticleFrontMatter[]> {
  // 返回空数组，实际索引由构建时生成的 JSON 提供
  // 这里保留接口定义，便于后续扩展
  return [];
}

/**
 * 将 Markdown 转换为 HTML（基础版本，不依赖外部库）
 * 用于降级场景，完整渲染使用 marked.js + KaTeX
 */
export function markdownToHtml(markdown: string): string {
  return markdown
    .replace(/^# (.*$)/gm, '<h1>$1</h1>')
    .replace(/^## (.*$)/gm, '<h2>$1</h2>')
    .replace(/^### (.*$)/gm, '<h3>$1</h3>')
    .replace(/^#### (.*$)/gm, '<h4>$1</h4>')
    .replace(/^\- (.*$)/gm, '<li>$1</li>')
    .replace(/^\* (.*$)/gm, '<li>$1</li>')
    .replace(/\n\n/g, '</p><p>')
    .replace(/\n/g, '<br>');
}
