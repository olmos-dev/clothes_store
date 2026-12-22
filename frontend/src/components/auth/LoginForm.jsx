import { useForm } from "react-hook-form";
import { yupResolver } from "@hookform/resolvers/yup";
import { loginSchema } from "../../validations/auth/loginSchem";
import { BeatLoader } from "react-spinners";
import LoginCover from "./LoginCover"


export default function LoginForm({onSubmitLogin}) {

  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm({
    resolver: yupResolver(loginSchema),
    mode: "onBlur",
    defaultValues: {
      email: "",
      password: "",
    },
  });
  
  return (
    <>
    <div className="min-h-screen grid grid-cols-1 lg:grid-cols-2">
      {/* left column: form */}
      <div className="flex items-center justify-center px-6 py-12 lg:px-12">
        <div className="w-full max-w-md">
          {/* Header */}
          <div className="mb-8">
            <h1 className="text-3xl font-bold text-gray-900">Iniciar sesión</h1>
            <p className="mt-2 text-gray-500">Bienvenido elije tu estilo y realiza tus compras ahora</p>
          </div>

          <form onSubmit={handleSubmit(onSubmitLogin)} className="space-y-5" noValidate>

            {/* Email */}
            <div>
              <label htmlFor="email" className="block text-sm font-medium text-gray-700 mb-2">
                Correo electrónico
              </label>
              <input
                id="email"
                type="email"
                placeholder="ejemplo@correo.com"
                autoComplete="email"
                aria-invalid={!!errors.email}
                aria-describedby={errors.email ? "email-error" : undefined}
                {...register("email")}
                className={`w-full rounded-lg border px-4 py-3
                  outline-none transition
                  focus:ring-2 focus:ring-indigo-500
                  ${errors.email ? "border-red-500" : "border-gray-300"}`}
              />
              {errors.email && (
                <p id="email-error" role="alert" className="mt-1 text-sm text-red-500">
                  {errors.email.message}
                </p>
              )}
            </div>

            {/* Password */}
            <div>
              <label htmlFor="password" className="block text-sm font-medium text-gray-700 mb-2">
                Contraseña
              </label>
              <input
                id="password"
                type="password"
                placeholder="Ingresa tu contraseña"
                autoComplete="current-password"
                aria-invalid={!!errors.password}
                aria-describedby={errors.password ? "password-error" : undefined}
                {...register("password")}
                className={`w-full rounded-lg border px-4 py-3
                  outline-none transition
                  focus:ring-2 focus:ring-indigo-500
                  ${errors.password ? "border-red-500" : "border-gray-300"}`}
              />
              {errors.password && (
                <p id="password-error" role="alert" className="mt-1 text-sm text-red-500">
                  {errors.password.message}
                </p>
              )}
            </div>

            {/* Reset password */}
            <div className="flex justify-end">
              <a href="/forgot-password" className="text-sm font-medium text-indigo-600 hover:underline">
                ¿Olvidaste tu contraseña?
              </a>
            </div>

            {/* Send login */}
            <button
              type="submit"
              disabled={isSubmitting}
              className="w-full rounded-lg bg-indigo-600
                px-4 py-3 font-semibold text-white
                transition hover:bg-indigo-700
                disabled:cursor-not-allowed
                disabled:opacity-60"
            >
              {isSubmitting ?(<BeatLoader color="#FFFFFF" size={12} />) : "Iniciar sesión"}
            </button>
          </form>

          {/* Create a new account */}
          <p className="mt-8 text-center text-sm text-gray-500">
            ¿No tienes una cuenta?{" "}
            <a href="/register" className="font-semibold text-indigo-600 hover:underline">
              Regístrate
            </a>
          </p>
        </div>
      </div>

      {/* right column: cover */}
      <LoginCover></LoginCover>

      </div>

       
    </>
  );
}
