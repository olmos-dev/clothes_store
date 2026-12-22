import { useEffect, useRef, useState } from "react";
import { useDispatch } from "react-redux";
import { getCurrentUser, refreshAccess } from "./features/auth/authSlice";
import AppRouter from "./router/AppRouter";
import { Toaster } from "react-hot-toast";
import LoaderContent from "./components/partials/loaderContent";

function App() {
  const dispatch = useDispatch();
  const [checkingSession, setCheckingSession] = useState(true);
  const sessionRestoreStarted = useRef(false);

  useEffect(() => {
    // Prevent two simultaneous refreshes during the extra mount in React StrictMode
    if (sessionRestoreStarted.current) return;
    sessionRestoreStarted.current = true;

    async function restoreSession() {
      try {
        const { access } = await dispatch(refreshAccess()).unwrap();
        await dispatch(getCurrentUser(access)).unwrap();
      } catch {
        // There is no prior session, or it has already expired; the user will see the login screen
      } finally {
        setCheckingSession(false);
      }
    }

    restoreSession();
  }, [dispatch]);

  if (checkingSession) return <LoaderContent/>;

  return (
    <>
      <AppRouter />
      <Toaster/>
    </>
  )
}

export default App;
