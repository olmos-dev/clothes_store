import { useDispatch, useSelector } from "react-redux";
import { Navigate, useNavigate } from "react-router-dom";
import toast from 'react-hot-toast';
import { getCurrentUser, loginUser } from "../features/auth/authSlice";
import LoginForm from "../components/auth/LoginForm";


export default function LoginPage() {
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const { access } = useSelector((state) => state.auth);

  async function handleLogin(data) {
    try {
      const { access: token } = await dispatch(
        loginUser({ 
          email:data.email, 
          password:data.password
        })).unwrap();
      
        await dispatch(
          getCurrentUser(token)
        ).unwrap();
      
        navigate("/", { replace: true });

    } catch(error){
      toast.error(error?.message || "Usuario y/o contraseñas incorrectas", { duration: 3000 });
    }
  }

  if (access) return <Navigate to="/" replace />;

  return (
    <LoginForm onSubmitLogin={handleLogin} />
  )
}
