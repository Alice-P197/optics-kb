import { BookOpen, Sparkles, Microscope, Layers, Target } from 'lucide-react';
import type { CategoryInfo } from '@/types';

/**
 * 首页组件
 * 职责：展示知识库概览、分类入口和精选内容
 */
interface HomeProps {
  categories: CategoryInfo[];
  onCategoryClick: (key: string) => void;
}

export function Home({ categories, onCategoryClick }: HomeProps) {
  const featured = [
    {
      title: '麦克斯韦方程组与光波传播',
      category: 'wave',
      description: '从电磁场理论出发，推导光的波动方程，理解光与物质的相互作用本质。',
      icon: <Sparkles className="w-5 h-5" />,
      color: 'bg-cyan-500',
    },
    {
      title: 'Zernike 像差多项式与波前畸变',
      category: 'design',
      description: '博士级像差理论，Zernike 多项式分解，Strehl 比与 MTF 定量分析。',
      icon: <Target className="w-5 h-5" />,
      color: 'bg-purple-500',
    },
    {
      title: '光线追踪与非顺序仿真',
      category: 'simulation',
      description: '光线追踪算法原理、非顺序光路、Zemax 与 Optiland 交叉验证要点。',
      icon: <Microscope className="w-5 h-5" />,
      color: 'bg-pink-500',
    },
    {
      title: '菲涅耳衍射与傅里叶光学',
      category: 'physical',
      description: '菲涅耳-基尔霍夫积分、衍射极限、空间滤波与光学信息处理。',
      icon: <Layers className="w-5 h-5" />,
      color: 'bg-blue-500',
    },
  ];

  return (
    <div className="space-y-12 px-4 sm:px-6 lg:px-8 py-8">
      {/* Hero 区域 */}
      <div className="bg-indigo-900/90 backdrop-blur-sm rounded-2xl p-8 sm:p-12 text-white relative overflow-hidden">
        <div className="relative z-10 max-w-3xl">
          <div className="flex items-center gap-2 mb-4">
            <BookOpen className="w-6 h-6 text-indigo-200" />
            <span className="text-indigo-200 text-sm font-medium uppercase tracking-wider">
              光学知识库 v2.0
            </span>
          </div>
          <h1 className="text-4xl sm:text-5xl font-bold mb-4 leading-tight">
            博士级光学理论与交互仿真
          </h1>
          <p className="text-indigo-100 text-lg mb-8 max-w-xl">
            从麦克斯韦方程组到 Zernike 像差，从薄透镜成像到 MTF/OTF
            定量分析。所有公式均可交互验证，所有计算均有可追溯的物理依据。
          </p>
          <div className="flex flex-wrap gap-4">
            <button
              onClick={() => onCategoryClick('geometry')}
              className="px-6 py-3 bg-indigo-400 text-white rounded-xl font-medium hover:bg-indigo-300 transition"
            >
              开始学习
            </button>
            <button
              onClick={() => onCategoryClick('formulas')}
              className="px-6 py-3 bg-white/10 text-white rounded-xl font-medium hover:bg-white/20 transition border border-white/20"
            >
              公式手册
            </button>
          </div>
        </div>
      </div>

      {/* 精选内容 */}
      <div>
        <h2 className="text-2xl font-bold text-gray-900 mb-6">精选主题</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {featured.map((item) => (
            <button
              key={item.title}
              onClick={() => onCategoryClick(item.category)}
              className="text-left bg-white border border-gray-200 rounded-xl p-6 hover:shadow-lg transition-shadow group"
            >
              <div
                className={`w-12 h-12 rounded-lg ${item.color} text-white flex items-center justify-center mb-4`}
              >
                {item.icon}
              </div>
              <h3 className="text-lg font-bold text-gray-900 mb-2 group-hover:text-indigo-600 transition">
                {item.title}
              </h3>
              <p className="text-gray-600 text-sm leading-relaxed">{item.description}</p>
              <div className="mt-4 flex items-center text-xs text-gray-400 uppercase tracking-wider">
                {item.category}
              </div>
            </button>
          ))}
        </div>
      </div>

      {/* 分类导航 */}
      <div>
        <h2 className="text-2xl font-bold text-gray-900 mb-6">知识分类</h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {categories.map((cat) => (
            <button
              key={cat.key}
              onClick={() => onCategoryClick(cat.key)}
              className="group flex items-center gap-3 px-5 py-4 bg-white border border-gray-200 rounded-xl hover:bg-indigo-50 hover:border-indigo-200 transition-colors text-left"
            >
              <span>{cat.icon}</span>
              <div>
                <h3 className="font-bold text-gray-900 group-hover:text-indigo-600">
                  {cat.title}
                </h3>
                <p className="text-xs text-gray-500">{cat.description}</p>
              </div>
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
