import { useEffect, useRef } from 'react';
import renderMathInElement from 'katex/contrib/auto-render';
import 'katex/dist/katex.min.css';

/**
 * KaTeX 数学公式渲染组件
 * 职责：将 Markdown 中的 LaTeX 公式渲染为高质量数学排版
 * 支持 $$ 块级公式和 $ 行内公式
 */
interface MathBlockProps {
  children: string;
}

export function MathBlock({ children }: MathBlockProps) {
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!ref.current) return;
    renderMathInElement(ref.current, {
      delimiters: [
        { left: '$$', right: '$$', display: true },
        { left: '$', right: '$', display: false },
        { left: '\\(', right: '\\)', display: false },
        { left: '\\[', right: '\\]', display: true },
      ],
      throwOnError: false,
    });
  }, [children]);

  return (
    <div className="article-content math-block" ref={ref} dangerouslySetInnerHTML={{ __html: children }} />
  );
}

export default MathBlock;
