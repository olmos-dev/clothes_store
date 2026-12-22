import { Navigate } from "react-router-dom";
import { useSelector } from "react-redux";
import LoaderContent from "./partials/loaderContent";


export default function RoleRedirect() {
  const role = useSelector(
    (state) => state.auth.user?.role
  );

  const loading = useSelector(
    (state) => state.auth.loading
  );

  if (loading || !role) {
    //return <div>Cargando...</div>;
    return(<LoaderContent></LoaderContent>)
  }

  switch (role) {

    case "owner":
      return <Navigate to="/dashboard" replace />;

    case "delivery":
      return <Navigate to="/delivery/orders" replace />;

    case "customer":
      return <Navigate to="/shop" replace />;

    default:
      return <Navigate to="/login" replace />;
  }
}