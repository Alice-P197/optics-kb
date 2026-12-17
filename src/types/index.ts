/**
 * 光学知识库 - TypeScript 类型定义
 * 职责单一：仅定义数据结构，不包含业务逻辑
 */

/** 知识库文章分类 */
export type CategoryKey =
  | 'doe'
  | 'metasurface'
  | 'vortex'
  | 'nonlinear'
  | 'quantum'
  | 'optical_design'
  | 'lens_design';

/** 文章前置元数据 */
export interface ArticleFrontMatter {
  title: string;
  subtitle?: string;
  category: string;
  level: 'undergraduate' | 'graduate' | 'phd';
  tags: string[];
  lastUpdated: string;
  references?: string[];
}

/** 文章数据结构 */
export interface Article {
  slug: string;
  frontMatter: ArticleFrontMatter;
  content: string; // 原始 Markdown
  html?: string; // 渲染后的 HTML
}

/** 分类信息 */
export interface CategoryInfo {
  key: CategoryKey;
  title: string;
  description: string;
  color: string;
  icon: string;
}

/** 光学计算输入参数基础类型 */
export interface OpticsCalcInput {
  [key: string]: number | string;
}

/** 光学计算输出结果 */
export interface OpticsCalcOutput {
  [key: string]: number | string | JSX.Element;
}

/** Zernike 多项式系数 */
export interface ZernikeCoefficients {
  [n: number]: { [m: number]: number };
}

/** 仿真画布配置 */
export interface CanvasConfig {
  width: number;
  height: number;
  pixelRatio: number;
}
