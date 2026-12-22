import { Navigate, Outlet } from "react-router-dom";
import { useSelector } from "react-redux";
import LoaderContent from "./partials/loaderContent";

export default function ProtectedRoute() {
  const access = useSelector(
    (state) => state.auth.access
  );

  const loading = useSelector(
    (state) => state.auth.loading
  );

  if (loading) {
    //return <div>Cargando...</div>;
    return(<LoaderContent></LoaderContent>)
  }

  return access
    ? <Outlet />
    : <Navigate to="/login" replace />;
}