import { NavLink } from 'react-router-dom';
import {LayoutDashboard, Shirt, Tag, UserGroup, X, ShoppingBag, StarHalf} from 'lucide-react';

const menuItems = [
  { name: 'Dashboard',  to: '/dashboard',            icon: LayoutDashboard },
  { name: 'Productos',  to: '/dashboard/productos',  icon: Shirt },
  { name: 'Categorías', to: '/dashboard/categorias', icon: Tag },
  { name: 'Marcas',     to: '/dashboard/marcas',     icon: StarHalf },
  { name: 'Pedidos',    to: '/dashboard/pedidos',    icon: ShoppingBag },
  { name: 'Usuarios',   to: '/dashboard/usuarios',   icon: UserGroup },
];

export default function Sidebar({ isOpen, closeSidebar }) {
  return (
    <>
      {isOpen && (
        <div
          onClick={closeSidebar}
          className="fixed inset-0 bg-black/50 z-20 md:hidden"
        />
      )}

      <aside
        className={`
          fixed md:static inset-y-0 left-0 z-20
          w-64 bg-[#202C42] text-white flex flex-col
          transform transition-transform duration-300 ease-in-out
          ${isOpen ? 'translate-x-0' : '-translate-x-full md:translate-x-0'}
        `}
      >
        <div className="flex items-center justify-between p-4 md:hidden border-b border-white/10">
          <span className="text-sm font-semibold text-slate-300">MENÚ</span>
          <button onClick={closeSidebar} className="p-1 rounded-lg hover:bg-white/10">
            <X className="w-5 h-5" />
          </button>
        </div>

        <nav className="flex-1 p-4 space-y-1 overflow-y-auto">
          <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider px-3 mb-3 hidden md:block">
            Menú
          </p>

          {menuItems.map((item) => {
            const Icon = item.icon;
            return (
              <NavLink
                key={item.name}
                to={item.to}
                end={item.to === '/dashboard'} 
                onClick={closeSidebar}
                className={({ isActive }) =>
                  `flex items-center gap-3 px-4 py-2.5 rounded-lg text-sm font-medium transition ${
                    isActive
                      ? 'bg-blue-600 text-white shadow-md'
                      : 'text-slate-300 hover:bg-white/5 hover:text-white'
                  }`
                }
              >
                <Icon className="w-4 h-4" />
                {item.name}
              </NavLink>
            );
          })}
        </nav>
      </aside>
    </>
  );
}