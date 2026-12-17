/**
 * 布局组件
 * 职责：提供页面最外层容器，不重复渲染导航（由 App 统一管理）
 */
export function Layout({ children }: { children: React.ReactNode }) {
  return <div className="min-h-screen bg-gray-50 text-gray-900">{children}</div>;
}

export default Layout;
