import { useDispatch, useSelector } from "react-redux"
import { useState,useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { ArrowDownWideNarrow, ChevronDown } from "lucide-react";


import { 
  fetchTrademarks,
  destroyTrademark,
} from "../../../features/trademarks/trademarkSlice";
import Card from "../../../components/ui/Card";
import { StarHalf, Plus } from "lucide-react";
import Button from "../../../components/ui/Button";
import Table from "../../../components/ui/Table";
import Pagination from "../../../components/ui/Pagination";
import SearchBar from "../../../components/ui/SearchBar";
import { confirmDelete } from "../../../utils/confirmationModal";
import toast from "react-hot-toast";


const PAGE_SIZE = 10;
const columns = [{ key: 'name', label: 'Nombre' }];
const ORDER_OPTIONS = [
  { value: 'name', label: 'Nombre: A a Z' },
  { value: '-name', label: 'Nombre: Z a A' },
  { value: 'created_at', label: 'Antiguos primero' },
  { value: '-created_at', label: 'Recientes primero' },
];

export default function TrademarkPage() {
  const dispatch = useDispatch()
  const navigate = useNavigate()
  const access = useSelector((state) => state.auth.access);
  const { trademarks, count, next, previous, loading } = useSelector((state) => state.trademarks,);
  const [page, setPage] = useState(1)  
  const [search, setSearch] = useState('');
  const [appliedSearch, setAppliedSearch] = useState('');
  const [ordering, setOrdering] = useState('-created_at');

  /**Lista trademarks */
  useEffect(() => {
      if (access) {
        dispatch(fetchTrademarks({ access, page, pageSize: PAGE_SIZE, search: appliedSearch, ordering }));
      }
    }, [dispatch, access, page, appliedSearch, ordering]);
  
  /**Search trademark*/
  const handleSearch = () => {
    setPage(1);
    setAppliedSearch(search);
  };
  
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

        <div className="mb-4 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <SearchBar
            value={search}
            onChange={setSearch}
            onSearch={handleSearch}
            placeholder="Buscar marca..."
          />

          {/**ORDERING */}
          <label className="relative flex w-full items-center sm:w-auto">
            <ArrowDownWideNarrow
              aria-hidden="true"
              className="pointer-events-none absolute left-3 h-4 w-4 text-slate-400"
            />
            <span className="sr-only">Ordenar marcas</span>
            <select
              value={ordering}
              onChange={(e) => {
                setOrdering(e.target.value);
                setPage(1);
              }}
              className="w-full appearance-none rounded-lg border border-slate-200 bg-white py-2 pl-9 pr-9 text-sm text-slate-700 transition focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-500 sm:min-w-52"
            >
              {ORDER_OPTIONS.map(({ value, label }) => (
                <option key={value} value={value}>{label}</option>
              ))}
            </select>
            <span aria-hidden="true" className="pointer-events-none absolute right-3 text-xs text-slate-400"><ChevronDown size={18}/></span>
          </label>

        </div>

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
