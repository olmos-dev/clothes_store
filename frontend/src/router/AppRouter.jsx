import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import ProtectedRoute from "../components/ProtectedRoute";
import LoginPage from "../pages/LoginPage";
import RoleRedirect from "../components/RolRedirect";
import RoleRoute from "../components/RoleRoute";
import AdminLayout from "../layouts/AdminLayout";
import DashboardPage from "../pages/dashboard/DashboardPage";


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
            <Route element={<AdminLayout />}>
              <Route path="/dashboard" element={<DashboardPage/>}></Route>
            </Route>
          </Route>

        </Route>

        <Route path="*" element={<Navigate to="/" replace />} />
      
      </Routes>
    </BrowserRouter>
  );
}