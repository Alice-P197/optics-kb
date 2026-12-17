import { Sparkles, Microscope, Layers, Target } from 'lucide-react';
import type { CategoryInfo } from '@/types';

/**
 * 首页组件
 * 职责：展示知识库概览、分类入口和精选内容
 */
interface HomeProps {
  categories: CategoryInfo[];
  onCategoryClick: (key: string) => void;
  onArticleClick: (slug: string) => void;
}

export function Home({ categories, onCategoryClick, onArticleClick }: HomeProps) {
  const featured = [
    {
      slug: 'doe/angular_spectrum',
      title: '角谱法传播',
      description: '传递函数、Nyquist 采样与相位混叠判据。',
      icon: <Sparkles className="w-5 h-5" />,
      color: 'bg-cyan-500',
    },
    {
      slug: 'metasurface/metalens_design',
      title: '超透镜设计',
      description: 'NA、效率与色差关系，单波长/消色差路线。',
      icon: <Target className="w-5 h-5" />,
      color: 'bg-purple-500',
    },
    {
      slug: 'optical_design/mtf_psf',
      title: 'PSF、OTF 与 MTF',
      description: 'OTF 与光瞳自相关，MTF 解析式与判读。',
      icon: <Microscope className="w-5 h-5" />,
      color: 'bg-pink-500',
    },
    {
      slug: 'vortex/oam_basics',
      title: 'OAM 与光学涡旋',
      description: '螺旋相位、相位奇点与拓扑荷测量。',
      icon: <Layers className="w-5 h-5" />,
      color: 'bg-blue-500',
    },
  ];

  return (
    <div className="space-y-10 px-4 sm:px-6 lg:px-8 py-8">
      {/* Hero 区域 */}
      <div className="bg-indigo-900/90 backdrop-blur-sm rounded-2xl p-8 sm:p-12 text-white">
        <div className="max-w-3xl">
          <h1 className="text-4xl sm:text-5xl font-bold mb-4 leading-tight">光学知识库</h1>
          <p className="text-indigo-200 text-lg mb-8">光学理论 · 仿真 · 计算</p>
          <div className="flex flex-wrap gap-4">
            <button
              onClick={() => onCategoryClick('doe')}
              className="px-6 py-3 bg-indigo-400 text-white rounded-xl font-medium hover:bg-indigo-300 transition"
            >
              开始阅读
            </button>
            <button
              onClick={() => onCategoryClick('optical_design')}
              className="px-6 py-3 bg-white/10 text-white rounded-xl font-medium hover:bg-white/20 transition border border-white/20"
            >
              光学设计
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
              key={item.slug}
              onClick={() => onArticleClick(item.slug)}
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
