import { useDispatch, useSelector } from "react-redux"
import { useState,useEffect } from "react";
import { useNavigate } from "react-router-dom";

import { 
  fetchTrademarks,
  destroyTrademark,
} from "../../../features/trademarks/trademarkSlice";
import Card from "../../../components/ui/Card";
import { StarHalf, Plus } from "lucide-react";
import Button from "../../../components/ui/Button";
import Table from "../../../components/ui/Table";
import Pagination from "../../../components/ui/Pagination";
import { confirmDelete } from "../../../utils/confirmationModal";
import toast from "react-hot-toast";


const PAGE_SIZE = 10;
const columns = [{ key: 'name', label: 'Nombre' }];

export default function TrademarkPage() {
  const dispatch = useDispatch()
  const navigate = useNavigate()
  const access = useSelector((state) => state.auth.access);
  const { trademarks, count, next, previous, loading } = useSelector(
    (state) => state.trademarks,
  );
  const [page, setPage] = useState(1)

  useEffect(() => {
      if (access) {
        dispatch(fetchTrademarks({ access, page, pageSize: PAGE_SIZE}));
      }
    }, [dispatch, access, page]);
  
  /**Delete modal confirmation request*/
  const handleDeleteTrademark = async (trademark) => {
    const moduleName = "la marca"
    const confirmed = await confirmDelete(trademark.name, moduleName);
    
    if (!confirmed) return;

    try {
      await dispatch(destroyTrademark(trademark.id)).unwrap();
      toast.success("Marca eliminada correctamente");
      if (trademarks.length === 1 && page > 1) {
        setPage((currentPage) => currentPage - 1);
      }
    } catch (error) {
            
      if (error?.status === 404) {
        toast.error(error.message)
        return
      }

      toast.error(
        typeof error === "string"
          ? error
          : "No se pudo procesar la solicitud"
      );

    }
  };

  return (
    <div className="space-y-6">
      <Card
        icon = {StarHalf }
        title="Marcas"
        headerActions={
          <Button icon={Plus} onClick={() => navigate("/dashboard/marcas/agregar")}>
            Agregar marca
          </Button>
        }
        footer={
          <Pagination
            count={count}
            page={page}
            pageSize={PAGE_SIZE}
            next={next}
            previous={previous}
            loading={loading}
            onChange={setPage}
          />
        }
      >

        <Table
          columns={columns}
          data={trademarks}
          loading={loading}
          onDelete={handleDeleteTrademark}
          emptyMessage="No se encontraron marcas"
          url_path="/dashboard/trademarks/"
        />

      </Card>

    </div>
  )
}
