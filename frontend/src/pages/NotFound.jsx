import { Link } from "react-router-dom";

export default function NotFound() {
  return (
    <main className="min-h-screen flex items-center justify-center bg-gray-50 px-6">
      <div className="max-w-xl text-center">

        <h1 className="text-8xl md:text-9xl font-extrabold text-indigo-600">
          404
        </h1>

        <h2 className="mt-6 text-3xl md:text-5xl font-bold text-gray-900">
          Página no encontrada
        </h2>

        <p className="mt-5 text-base md:text-lg text-gray-500">
          Lo sentimos, la página que estás buscando no existe
        </p>
        
        <Link
          to="/"
          className="mt-8 inline-flex items-center justify-center
          rounded-lg bg-indigo-600 px-8 py-3
          text-base font-semibold text-white
          transition-colors duration-200
          hover:bg-indigo-700"
        >
          Volver al inicio
        </Link>

      </div>
    </main>
  );
}