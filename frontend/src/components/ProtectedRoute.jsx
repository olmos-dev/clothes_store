import { Navigate, Outlet } from "react-router-dom";
import { useSelector } from "react-redux";

export default function ProtectedRoute() {
  const access = useSelector((state) => state.auth.access);
  
  return access ? <Outlet /> : <Navigate to="/login" replace />;
}
