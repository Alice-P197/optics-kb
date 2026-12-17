/**
 * 导入光学知识库语料到站点 public/knowledge 并生成文章索引。
 *
 * 用法：node scripts/import-knowledge.mjs [源语料目录]
 * 默认源：C:\Users\Fischer\Desktop\BlueSpirit\knowledge\corpus
 *
 * 处理内容：
 * 1. 复制 7 个分类的 Markdown、_assets 配图、code 算法文件；
 * 2. 清洗文本：去掉内部产品名，本机绝对路径只保留文件名；
 * 3. 生成 src/content/articles.ts（48 篇索引）。
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PROJECT = path.resolve(__dirname, '..');
const SRC = process.argv[2] || 'C:\\Users\\Fischer\\Desktop\\BlueSpirit\\knowledge\\corpus';
const OUT = path.join(PROJECT, 'public', 'knowledge');
const TS_OUT = path.join(PROJECT, 'src', 'content', 'articles.ts');

const CATS = [
  { key: 'doe', title: '衍射光学元件' },
  { key: 'metasurface', title: '超表面' },
  { key: 'vortex', title: '涡旋光场调控' },
  { key: 'nonlinear', title: '非线性光学' },
  { key: 'quantum', title: '量子光学' },
  { key: 'optical_design', title: '光学设计' },
  { key: 'lens_design', title: '镜头设计' },
];

function sanitize(text) {
  return (
    text
      // 内部产品名不出现
      .replace(/蓝灵\s*BlueSpirit\s*光学知识库/g, '光学知识库')
      .replace(/蓝灵\s*BlueSpirit/g, '光学知识库')
      .replace(/BlueSpirit/g, '')
      .replace(/蓝灵/g, '')
      // frontmatter 中的本机路径行去掉
      .replace(/^local_path:.*$/gm, '')
      // 正文中的本机绝对路径只保留文件名
      .replace(/[A-Za-z]:\\Users\\[^`\s"'）)\]]+/g, (m) => m.split(/[\\/]/).pop() || '')
      .replace(/C:\/Users\/[^`\s"'）)\]]+/g, (m) => m.split(/[\\/]/).pop() || '')
    );
}

function parseFrontMatter(md) {
  const m = md.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/);
  if (!m) return { data: {}, body: md };
  const data = {};
  for (const line of m[1].split(/\r?\n/)) {
    const i = line.indexOf(':');
    if (i <= 0) continue;
    const k = line.slice(0, i).trim();
    const v = line.slice(i + 1).trim();
    if (k && v) data[k] = v;
  }
  return { data, body: m[2] };
}

function rmrf(p) {
  fs.rmSync(p, { recursive: true, force: true });
}

// 1. 准备输出目录
rmrf(OUT);
fs.mkdirSync(OUT, { recursive: true });

// 2. 复制配图与算法
for (const sub of ['_assets', 'code']) {
  const from = path.join(SRC, sub);
  if (fs.existsSync(from)) fs.cpSync(from, path.join(OUT, sub), { recursive: true });
}

// 3. 复制顶层说明文档（清洗）
for (const f of ['README.md', 'INDEX.md', 'AUDIT.md', 'local_pdfs.md']) {
  const from = path.join(SRC, f);
  if (fs.existsSync(from)) {
    fs.writeFileSync(path.join(OUT, f), sanitize(fs.readFileSync(from, 'utf8')), 'utf8');
  }
}

// 4. 复制分类文档并收集索引
const articles = [];
for (const cat of CATS) {
  const dir = path.join(SRC, cat.key);
  if (!fs.existsSync(dir)) continue;
  fs.mkdirSync(path.join(OUT, cat.key), { recursive: true });
  const files = fs
    .readdirSync(dir)
    .filter((f) => f.endsWith('.md'))
    .sort();
  for (const file of files) {
    const raw = fs.readFileSync(path.join(dir, file), 'utf8');
    const clean = sanitize(raw);
    fs.writeFileSync(path.join(OUT, cat.key, file), clean, 'utf8');
    const { data } = parseFrontMatter(clean);
    const base = file.replace(/\.md$/, '');
    articles.push({
      slug: `${cat.key}/${base}`,
      title: data.title || base,
      excerpt: data.summary || '',
      category: cat.key,
    });
  }
}

// 5. 生成 TypeScript 索引
const lines = [];
lines.push('/**');
lines.push(' * 文章索引（由 scripts/import-knowledge.mjs 生成，请勿手改）');
lines.push(' * 职责：集中维护 public/knowledge 下的文章元数据，供侧栏、分类页与搜索共用');
lines.push(' */');
lines.push('');
lines.push("import type { CategoryKey } from '@/types';");
lines.push('');
lines.push('export interface ArticleMeta {');
lines.push('  slug: string;');
lines.push('  title: string;');
lines.push('  excerpt: string;');
lines.push('  category: CategoryKey;');
lines.push('}');
lines.push('');
lines.push('export const ARTICLES: ArticleMeta[] = [');
for (const a of articles) {
  lines.push('  {');
  lines.push(`    slug: ${JSON.stringify(a.slug)},`);
  lines.push(`    title: ${JSON.stringify(a.title)},`);
  lines.push(`    excerpt: ${JSON.stringify(a.excerpt)},`);
  lines.push(`    category: ${JSON.stringify(a.category)},`);
  lines.push('  },');
}
lines.push('];');
lines.push('');
lines.push('export function getArticlesByCategory(category: CategoryKey): ArticleMeta[] {');
lines.push('  return ARTICLES.filter((a) => a.category === category);');
lines.push('}');
lines.push('');
lines.push('export function getArticleBySlug(slug: string): ArticleMeta | undefined {');
lines.push('  return ARTICLES.find((a) => a.slug === slug);');
lines.push('}');
lines.push('');
fs.writeFileSync(TS_OUT, lines.join('\n'), 'utf8');

console.log(`copied ${articles.length} articles -> ${OUT}`);
console.log(`generated ${TS_OUT}`);
