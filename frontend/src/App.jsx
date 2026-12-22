import { useEffect, useRef, useState } from "react";
import { useDispatch } from "react-redux";
import { getCurrentUser, refreshAccess } from "./features/auth/authSlice";
import AppRouter from "./router/AppRouter";
import { Toaster } from "react-hot-toast";



function App() {
  const dispatch = useDispatch();
  const [checkingSession, setCheckingSession] = useState(true);
  const sessionRestoreStarted = useRef(false);

  useEffect(() => {
    // Evita dos refresh simultáneos en el montaje extra de React StrictMode.
    if (sessionRestoreStarted.current) return;
    sessionRestoreStarted.current = true;

    async function restoreSession() {
      try {
        const { access } = await dispatch(refreshAccess()).unwrap();
        await dispatch(getCurrentUser(access)).unwrap();
      } catch {
        // No hay una sesión previa o ya expiró; el usuario verá el login.
      } finally {
        setCheckingSession(false);
      }
    }

    restoreSession();
  }, [dispatch]);

  if (checkingSession) return <p>Comprobando sesión…</p>;

  return (
    <>
      <AppRouter />
      <Toaster/>
    </>
  )
}

export default App;
