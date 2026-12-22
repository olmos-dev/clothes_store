import { Navigate, Outlet } from "react-router-dom";
import { useSelector } from "react-redux";
import LoaderContent from "./partials/loaderContent";


export default function RoleRoute({ allowedRoles }) {
  const access = useSelector(
    (state) => state.auth.access
  );

  const role = useSelector(
    (state) => state.auth.user?.role
  );

  const loading = useSelector(
    (state) => state.auth.loading
  );

  if (!access) {
    return <Navigate to="/login" replace />;
  }

  if (loading || !role) {
    //return <div>Cargando...</div>;
    return(<LoaderContent></LoaderContent>)
  }

  if (!allowedRoles.includes(role)) {
    return <Navigate to="/" replace />;
  }

  return <Outlet />;
}