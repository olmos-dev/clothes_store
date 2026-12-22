import { useDispatch, useSelector } from "react-redux";
import { useNavigate } from "react-router-dom";
import { logoutUser } from "../features/auth/authSlice";

export default function HomePage() {
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const user = useSelector((state) => state.auth.user);

  async function handleLogout() {
    await dispatch(logoutUser());
    navigate("/login", { replace: true });
  }

  return (
    <main>
      <h1>Clothes Store</h1>
      <p>Sesión iniciada{user?.email ? ` como ${user.email}` : ""}.</p>
      <button type="button" onClick={handleLogout}>Cerrar sesión</button>
    </main>
  );
}
