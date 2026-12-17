/**
 * 文章索引（单一数据源）
 * 职责：集中维护 public/docs 下的文章元数据，供侧栏、分类页与路由共用
 * slug 即 public/docs/{slug}.md 的文件名（不含扩展名）
 */

import type { CategoryKey } from '@/types';

export interface ArticleMeta {
  slug: string;
  title: string;
  excerpt: string;
  category: CategoryKey;
  level: 'undergraduate' | 'graduate' | 'phd';
}

export const ARTICLES: ArticleMeta[] = [
  {
    slug: 'geometry-optics',
    title: '几何光学理论与光线追迹',
    excerpt: '费马原理、斯涅尔定律、薄透镜成像公式推导与 Seidel 第三阶像差理论。',
    category: 'geometry',
    level: 'phd',
  },
  {
    slug: 'physical-optics',
    title: '物理光学：干涉、衍射与偏振',
    excerpt: '相干条件、杨氏双缝与薄膜干涉、单缝/圆孔/光栅衍射、偏振与菲涅耳反射系数。',
    category: 'physical',
    level: 'phd',
  },
  {
    slug: 'wave-optics',
    title: '波动光学：麦克斯韦方程组与傅里叶光学',
    excerpt: '从麦克斯韦方程组到亥姆霍兹方程，菲涅耳-基尔霍夫积分、透镜傅里叶变换与全息术。',
    category: 'wave',
    level: 'phd',
  },
  {
    slug: 'optical-design',
    title: '光学设计：MTF、Zernike 像差与容差分析',
    excerpt: 'PSF/OTF/MTF 定量评估、Zernike 多项式分解、Strehl 比与制造容差分析。',
    category: 'design',
    level: 'phd',
  },
  {
    slug: 'optical-simulation',
    title: '光学仿真：光线追踪与波前传播',
    excerpt: '顺序与非顺序光线追迹、角谱传播、Zemax 与 Optiland 交叉验证要点。',
    category: 'simulation',
    level: 'phd',
  },
  {
    slug: 'components',
    title: '光学元器件数据库与选型指南',
    excerpt: '透镜、棱镜、滤光片、镜片、光栅分类速查与常用光学玻璃折射率数据。',
    category: 'components',
    level: 'graduate',
  },
  {
    slug: 'formulas',
    title: '光学核心公式手册',
    excerpt: '几何光学、物理光学、波动光学与光学设计核心公式速查与适用条件。',
    category: 'formulas',
    level: 'phd',
  },
];

export function getArticlesByCategory(category: CategoryKey): ArticleMeta[] {
  return ARTICLES.filter((a) => a.category === category);
}

export function getArticleBySlug(slug: string): ArticleMeta | undefined {
  return ARTICLES.find((a) => a.slug === slug);
}
