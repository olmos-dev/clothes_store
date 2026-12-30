
import { useDispatch, useSelector } from "react-redux";
import { useNavigate } from "react-router-dom";
import toast from "react-hot-toast";
import { clearCategoryError, createCategory } from "../../../features/categories/categorySlice";

import Card from "../../../components/ui/Card"
import CategoryForm from "../../../components/forms/CategoryForm";
import { Tag } from "lucide-react"

export default function CreateCategoryPage() {
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const loading = useSelector((state) => state.categories.createLoading);

  const handleCreateCategory = async (data) => {
    try {
      await dispatch(createCategory(data)).unwrap();
      toast.success("Categoría agregada correctamente");
      navigate("/dashboard/categorias");
    } catch (error) {
      const categoryError = Array.isArray(error?.fields?.name) ? error.fields.name[0] : error?.fields?.name ?? error?.data?.name?.[0];
      
      if (error?.status === 400 && categoryError) {
        toast.error(categoryError);
        return;
      }

      toast.error(
        error?.message || (typeof error === "string" ? error : "No se pudo agregar la categoría")
      );
    }
  }

  return (
    <Card icon = {Tag} title="Agregar nueva categoría">
      <CategoryForm
        onSubmit={handleCreateCategory}
        onCancel={() => dispatch(clearCategoryError())}
        loading={loading}
      >
      </CategoryForm>
    </Card>
  )
}
