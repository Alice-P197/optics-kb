/**
 * 光学知识库分类配置
 * 职责：定义知识库的分类结构、元数据和导航信息
 */

import type { CategoryInfo } from '@/types';

export const CATEGORIES: CategoryInfo[] = [
  {
    key: 'geometry',
    title: '几何光学',
    description: '光线追迹、反射折射、透镜成像、像差理论',
    color: 'bg-indigo-500',
    icon: '🔦',
  },
  {
    key: 'physical',
    title: '物理光学',
    description: '干涉、衍射、偏振、薄膜光学、相干理论',
    color: 'bg-blue-500',
    icon: '🌊',
  },
  {
    key: 'wave',
    title: '波动光学',
    description: '麦克斯韦方程组、亥姆霍兹方程、傅里叶光学、全息术',
    color: 'bg-cyan-500',
    icon: '📡',
  },
  {
    key: 'design',
    title: '光学设计',
    description: '透镜系统设计、MTF/OTF、容差分析、光学软件交叉验证',
    color: 'bg-purple-500',
    icon: '🎯',
  },
  {
    key: 'simulation',
    title: '光学仿真',
    description: '光线追踪仿真、波前传播、Zemax/Code V/OpticStudio 对比',
    color: 'bg-pink-500',
    icon: '🖥️',
  },
  {
    key: 'components',
    title: '光学元器件',
    description: '透镜、棱镜、滤光片、镜片、光栅、玻璃材料数据库',
    color: 'bg-emerald-500',
    icon: '🔍',
  },
  {
    key: 'formulas',
    title: '公式手册',
    description: '光学核心公式速查，含推导过程与计算示例',
    color: 'bg-amber-500',
    icon: '📐',
  },
];

export function getCategoryByKey(key: string): CategoryInfo | undefined {
  return CATEGORIES.find((c) => c.key === key);
}
