import { useState, useRef, useEffect } from 'react';
import { ChevronDown, Bell, User, Settings, LogOut, Menu } from 'lucide-react';
import { useDispatch, useSelector } from "react-redux";
import { useNavigate } from "react-router-dom";
import { logoutUser } from "../../features/auth/authSlice"

export default function Navbar({toggleSidebar}) {
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const user = useSelector((state) => state.auth.user);

  const [dropdownOpen, setDropdownOpen] = useState(false);
  const dropdownRef = useRef(null);

  /** Logout */
  async function handleLogout() {
    await dispatch(logoutUser());
    navigate("/login", { replace: true });
  }

  /** Close dropdown when clicking outside */
  useEffect(() => {
    const handleClickOutside = (e) => {
      if (dropdownRef.current && !dropdownRef.current.contains(e.target)) {
        setDropdownOpen(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  return (
    <header className="bg-slate-900 text-white h-16 px-4 md:px-6 flex items-center justify-between sticky top-0 z-30">
      {/* Left: Floating button + Title */}
      
      <div className="flex items-center gap-3">
         <button
          onClick={toggleSidebar}
          className="md:hidden p-2 rounded-lg hover:bg-white/10 transition"
          aria-label="Abrir menú"
        >
          <Menu className="w-6 h-6" />
        </button>
        <h1 className="text-lg md:text-xl font-bold tracking-wide uppercase">
          Clothes Store
        </h1>
      </div>

      {/* Right: Notifications + Profile Dropdown */}
      <div className="flex items-center gap-4">
        <button className="p-2 rounded-full hover:bg-white/10 transition relative">
          <Bell className="w-5 h-5" />
          <span className="absolute top-1.5 right-1.5 w-2 h-2 bg-blue-500 rounded-full"></span>
        </button>

        {/* Drop-down Menu */}
        <div className="relative" ref={dropdownRef}>
          <button
            onClick={() => setDropdownOpen(!dropdownOpen)}
            className="flex items-center gap-2 hover:bg-white/10 px-2 py-1.5 rounded-lg transition"
          >
            <div className="w-8 h-8 rounded-full bg-blue-600 flex items-center justify-center">
              <User className="w-4 h-4 text-white" />
            </div>
            <span className="hidden sm:inline text-sm font-medium">{user.first_name}</span>
            <ChevronDown
              className={`w-4 h-4 transition-transform duration-200 ${
                dropdownOpen ? 'rotate-180' : ''
              }`}
            />
          </button>

          {/* Dropdown Menu */}
          {dropdownOpen && (
            <div className="absolute right-0 mt-2 w-56 bg-white text-slate-700 rounded-xl shadow-lg border border-slate-200 py-2 z-50">
              {/* Info Usuario */}
              <div className="px-4 py-3 border-b border-slate-100">
                <p className="text-sm font-semibold text-slate-900">{user.first_name} {user.last_name}</p>
                <p className="text-xs text-slate-500 mt-1 uppercase">
                  {user.role === 'owner' 
                    ? <span>Dueño ({user.role})</span>
                    : user.role === 'customer'
                        ? <span>Cliente ({user.role})</span>
                        : <span>Repartidor ({user.role})</span>
                  }
                </p>
              </div>

              {/* Links */}
              <div className="py-1">
                <a
                  href="#perfil"
                  className="flex items-center gap-2 px-4 py-2 text-sm hover:bg-slate-100 transition"
                >
                  <User className="w-4 h-4 text-slate-500" />
                  Ver perfil
                </a>
                <a
                  href="#configuracion"
                  className="flex items-center gap-2 px-4 py-2 text-sm hover:bg-slate-100 transition"
                >
                  <Settings className="w-4 h-4 text-slate-500" />
                  Configuración
                </a>
              </div>

              {/* Logout */}
              <div className="border-t border-slate-100 pt-1">
                <button
                  onClick={handleLogout}
                  className="w-full flex items-center gap-2 px-4 py-2 text-sm text-red-600 hover:bg-red-50 transition"
                >
                  <LogOut className="w-4 h-4" />
                  Cerrar sesión
                </button>
              </div>

            </div>
          )}
        </div>
      </div>
    </header>
  );
}