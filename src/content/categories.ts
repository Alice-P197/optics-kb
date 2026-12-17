/**
 * 光学知识库分类配置
 * 职责：定义知识库的分类结构、元数据和导航信息
 */

import type { CategoryInfo } from '@/types';

export const CATEGORIES: CategoryInfo[] = [
  {
    key: 'doe',
    title: '衍射光学元件',
    description: '角谱传播、计算全息、相位恢复、SLM/DMD 编码',
    color: 'bg-indigo-500',
    icon: '🔆',
  },
  {
    key: 'metasurface',
    title: '超表面',
    description: '相位调控、单元库、超透镜、RCWA 仿真',
    color: 'bg-blue-500',
    icon: '🧿',
  },
  {
    key: 'vortex',
    title: '涡旋光场调控',
    description: 'OAM、结构光、时空涡旋、传播与测量',
    color: 'bg-cyan-500',
    icon: '🌀',
  },
  {
    key: 'nonlinear',
    title: '非线性光学',
    description: 'χ⁽²⁾/χ⁽³⁾ 效应、相位匹配、SHG、SPDC',
    color: 'bg-purple-500',
    icon: '⚡',
  },
  {
    key: 'quantum',
    title: '量子光学',
    description: '量子态、纠缠、压缩光、光子探测',
    color: 'bg-pink-500',
    icon: '⚛️',
  },
  {
    key: 'optical_design',
    title: '光学设计',
    description: '一阶光学、像差、MTF/PSF、公差分析',
    color: 'bg-emerald-500',
    icon: '🎯',
  },
  {
    key: 'lens_design',
    title: '镜头设计',
    description: '双胶合、镜头结构、玻璃选型、规格书',
    color: 'bg-amber-500',
    icon: '🔍',
  },
];

export function getCategoryByKey(key: string): CategoryInfo | undefined {
  return CATEGORIES.find((c) => c.key === key);
}
