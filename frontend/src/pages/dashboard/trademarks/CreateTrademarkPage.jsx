
import { useDispatch, useSelector } from "react-redux"
import { useNavigate } from "react-router-dom"
import { StarHalf } from "lucide-react"
import Card from "../../../components/ui/Card"
import TrademarkForm from "../../../components/forms/TrademarkForm"
import { clearTrademarkError,createTrademark } from "../../../features/trademarks/trademarkSlice"
import toast from "react-hot-toast"


export default function CreateTrademarkPage() {
  const dispatch = useDispatch()
  const navigate = useNavigate()
  const loading = useSelector((state) => state.trademarks.createLoading)

  const handleCreateTrademark = async (data) => {
    try {
      await dispatch(createTrademark(data)).unwrap();
      toast.success("Marca agregada correctamente")
      navigate("/dashboard/marcas");
    } catch (error) {
      const trademarkError = Array.isArray(error?.fields?.name) ? error.fields.name[0] : error?.fields?.name ?? error?.data?.name?.[0];
      
      if (error?.status === 400 && trademarkError) {
        toast.error(trademarkError);
        return;
      }

      toast.error(
        error?.message || (typeof error === "string" ? error : "No se pudo agregar la marca")
      );

    }
  }

  return (
    <Card icon={StarHalf} title="Agregar marca">
      <TrademarkForm 
        onSubmit={handleCreateTrademark}
        onCancel={()=>dispatch(clearTrademarkError())}
        loading={loading}
      >
      </TrademarkForm>
    </Card>
  )
}
