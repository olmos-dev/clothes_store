import { useEffect } from "react"
import { StarHalf } from "lucide-react"
import { useDispatch, useSelector } from "react-redux"
import { useNavigate, useParams } from "react-router-dom"
import toast from "react-hot-toast"
import NotFound from "../../NotFound"

import Card from "../../../components/ui/Card"
import TrademarkForm from "../../../components/forms/TrademarkForm"
import { clearCurrentTrademark, fetchTrademark, updateTrademark } from "../../../features/trademarks/trademarkSlice"


export default function EditTrademarkPage() {
  const {id} = useParams()
  const dispatch = useDispatch()
  const navigate = useNavigate()
  const {currentTrademark, updateLoading, detailError} = useSelector((state) => state.trademarks)
  

  /** Get trademark */
  useEffect(() => {
    dispatch(clearCurrentTrademark());
    dispatch(fetchTrademark(id))
      .unwrap()
      .catch(() => {
        toast.error("No se pudo consultar la marca");
      });
    return () => {
      dispatch(clearCurrentTrademark());
    };
  }, [dispatch, id]);

  /**Update request */
  const handleUpdateTrademark= async (data) => {
    try {
      await dispatch(
        updateTrademark({
          id,
          data,
        })
      ).unwrap();

      toast.success("Marca actualizada correctamente");
      navigate("/dashboard/marcas");
    } catch (error) {
      const categoryError = Array.isArray(error?.fields?.name) ? error.fields.name[0] : error?.fields?.name ?? error?.data?.name?.[0];

      if (error?.status === 400 && categoryError) {
        toast.error(categoryError);
        return;
      }

      toast.error(
        error?.message || (typeof error === "string" ? error : "No se pudo agregar la marca")
      );
      
    }
  };
  
  if(detailError) return <NotFound></NotFound>

  return (
    <Card
      icon={StarHalf}
      title="Editar marca"
    >
      <TrademarkForm
        trademark={currentTrademark}
        onSubmit={handleUpdateTrademark}
        loading={updateLoading}
      />
      
    
    </Card>
  )
}
