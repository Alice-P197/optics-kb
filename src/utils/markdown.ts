import { marked } from 'marked';

const MATH_PLACEHOLDER = /@@MATH(\d+)@@/g;

/**
 * Markdown → HTML 渲染
 * 职责：先将 LaTeX 公式替换为占位符，避免下划线/星号被 Markdown 解析破坏，
 * 渲染完成后再恢复公式原文，交给 KaTeX 处理。
 */
export function renderMarkdown(markdown: string): string {
  const formulas: string[] = [];

  const protect = (match: string): string => {
    formulas.push(match);
    return `@@MATH${formulas.length - 1}@@`;
  };

  const protectedMarkdown = markdown
    .replace(/\$\$[\s\S]*?\$\$/g, protect)
    .replace(/\$[^$\n]+\$/g, protect);

  const html = marked.parse(protectedMarkdown, {
    gfm: true,
    breaks: false,
  }) as string;

  return html.replace(MATH_PLACEHOLDER, (_, index: string) => formulas[Number(index)]);
}
