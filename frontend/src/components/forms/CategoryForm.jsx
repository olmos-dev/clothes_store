import { useEffect } from "react";
import { useForm } from "react-hook-form";
import { yupResolver } from "@hookform/resolvers/yup";
import { useNavigate } from "react-router-dom";
import { Save, X, Pencil} from "lucide-react";
import { BeatLoader } from "react-spinners";
import { categorySchema } from "../../features/categories/categorySchema";
import Button from "../../components/ui/Button";


export default function CategoryForm({ category = null, onSubmit, loading }) {
  const navigate = useNavigate();
  
  const {
    register,
    handleSubmit,
    reset,
    formState: { errors, isSubmitting },
  } = useForm({
    resolver: yupResolver(categorySchema),
    mode: "onBlur",
    defaultValues: {
      name: "",
    },
  });

  // Load data when it arrives from Redux
  useEffect(() => {
    reset({
      name: category?.name ?? "",
    });
  }, [category, reset]);

  const submitting = loading || isSubmitting;
  const isEditing = Boolean(category);

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
      {/* name */}
      <div className="space-y-2">
        <label htmlFor="name" className="block text-sm font-medium text-slate-700">Nombre de la categoría <span className="text-red-500 ml-1">*</span></label>
        
        <input
          id="name"
          type="text"
          placeholder="Ej. Dama, Caballero..."
          disabled={submitting}
          {...register("name")}
          className={`w-full rounded-lg border px-4 py-2.5 text-sm
            outline-none transition
            disabled:bg-slate-100 disabled:cursor-not-allowed
            ${
              errors.name
                ? "border-red-500 focus:ring-2 focus:ring-red-100"
                : "border-slate-300 focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
            }`}
        />
        {/**Handle validation */}
        {errors.name && (
          <p className="text-sm text-red-600">
            {errors.name.message}
          </p>
        )}

      </div>

      {/* Buttons */}
      <div className="flex flex-col-reverse sm:flex-row
                      justify-end gap-3">

        <Button
          type="button"
          variant="secondary"
          disabled={submitting}
          onClick={() => navigate("/dashboard/categorias")}
        >
          <X></X>Cancelar
        </Button>

        <Button
          type="submit"
          disabled={submitting}
        >
          {submitting
            ? (<BeatLoader size={10}></BeatLoader>)
            : isEditing
              ? (<><Pencil></Pencil> Editar</>)
              : (<><Save></Save> Guardar</>)
          }
        </Button>

      </div>

    </form>
  );
}
