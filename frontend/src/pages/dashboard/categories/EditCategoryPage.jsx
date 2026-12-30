import { Tag } from "lucide-react"
import { useDispatch, useSelector } from "react-redux"
import { useNavigate, useParams } from "react-router-dom"
import { useEffect } from "react"
import toast from "react-hot-toast"
import { clearCurrentCategory, fetchCategory, updateCategory } from "../../../features/categories/categorySlice"
import Card from "../../../components/ui/Card"
import CategoryForm from "../../../components/forms/CategoryForm"
import NotFound from "../../NotFound"


export default function EditCategoryPage() {
  const {id} = useParams()
  const dispatch = useDispatch()
  const navigate = useNavigate()
  const {currentCategory,  detailLoading, detailError, updateLoading, updateError} = useSelector((state) => state.categories)

  /** Get category */
  useEffect(() => {
    dispatch(clearCurrentCategory());
    dispatch(fetchCategory(id))
      .unwrap()
      .catch(() => {
        toast.error("No se pudo consultar la categoría");
      });
    return () => {
      dispatch(clearCurrentCategory());
    };
  }, [dispatch, id]);

  /** Update request */
  const handleUpdateCategory = async (data) => {
    try {
      await dispatch(
        updateCategory({
          id,
          data,
        })
      ).unwrap();

      toast.success("Categoría actualizada correctamente");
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
  };

  if (detailError) return(<NotFound></NotFound>)

  return (
    <Card 
      icon={Tag}
      title="Editar categoría"
    >
      <CategoryForm
        category={currentCategory}
        onSubmit={handleUpdateCategory}
        loading={updateLoading}
      >
      </CategoryForm>
    </Card>
  )


}
