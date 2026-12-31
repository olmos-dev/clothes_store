import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import ProtectedRoute from "../components/ProtectedRoute";
import LoginPage from "../pages/LoginPage";
import RoleRedirect from "../components/RolRedirect";
import RoleRoute from "../components/RoleRoute";
import AdminLayout from "../layouts/AdminLayout";
import DashboardPage from "../pages/dashboard/DashboardPage";
import CategoryPage from "../pages/dashboard/categories/CategoryPage";
import CreateCategoryPage from "../pages/dashboard/categories/CreateCategoryPage";
import EditCategoryPage from "../pages/dashboard/categories/EditCategoryPage";
import TrademarkPage from "../pages/dashboard/trademarks/TrademarkPage";
import CreateTrademarkPage from "../pages/dashboard/trademarks/CreateTrademarkPage";
import EditTrademarkPage from "../pages/dashboard/trademarks/EditTrademarkPage";


export default function AppRouter() {
  return (
    <BrowserRouter>
      <Routes>
        {/** Public routes */}
        <Route path="/login" element={<LoginPage />} />
        
        {/** Authenticated routes */}
        <Route element={<ProtectedRoute />}>

          {/* Redirect according to role */}
          <Route path="/" element={<RoleRedirect />} />

          {/** OWNER */}
          <Route element={<RoleRoute allowedRoles={["owner"]} />}>
          
            <Route path="/dashboard" element={<AdminLayout />}>
              <Route index element={<DashboardPage/>}></Route>
              <Route path="categorias" element={<CategoryPage/>}></Route>
              <Route path="categorias/agregar" element={<CreateCategoryPage/>}></Route>
              <Route path="categorias/:id" element={<EditCategoryPage/>}></Route>

              <Route path="marcas" element={<TrademarkPage/>}></Route>
              <Route path="marcas/agregar" element={<CreateTrademarkPage/>}></Route>
              <Route path="marcas/:id" element={<EditTrademarkPage/>}></Route>
            </Route>
          
          </Route>

        </Route>

        <Route path="*" element={<Navigate to="/" replace />} />
      
      </Routes>
    </BrowserRouter>
  );
}