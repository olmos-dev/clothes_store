import { useEffect, useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { useNavigate } from 'react-router-dom';
import { ArrowDownWideNarrow, Plus, Tag, ChevronDown } from 'lucide-react';
import toast from 'react-hot-toast';

import Card from '../../../components/ui/Card';
import SearchBar from '../../../components/ui/SearchBar';
import Button from '../../../components/ui/Button';
import Table from '../../../components/ui/Table';
import Pagination from '../../../components/ui/Pagination';

import { fetchCategories, destroyCategory } from '../../../features/categories/categorySlice';
import { confirmDelete } from '../../../utils/confirmationModal';


const PAGE_SIZE = 10;
const columns = [{ key: 'name', label: 'Nombre' }];
const ORDER_OPTIONS = [
  { value: 'name', label: 'Nombre: A a Z' },
  { value: '-name', label: 'Nombre: Z a A' },
  { value: 'created_at', label: 'Antiguos primero' },
  { value: '-created_at', label: 'Recientes primero' },
];

export default function CategoryPage() {
  const dispatch = useDispatch();
  const access = useSelector((state) => state.auth.access);
  const { categories, count, next, previous, loading, error, deleteId } = useSelector(
    (state) => state.categories,
  );
  const [search, setSearch] = useState('');
  const [appliedSearch, setAppliedSearch] = useState('');
  const [ordering, setOrdering] = useState('-created_at');
  const [page, setPage] = useState(1);
  

  useEffect(() => {
    if (access) {
      dispatch(fetchCategories({ access, page, pageSize: PAGE_SIZE, search: appliedSearch, ordering }));
    }
  }, [dispatch, access, page, appliedSearch, ordering]);

  const navigate = useNavigate();

  const handleSearch = () => {
    setPage(1);
    setAppliedSearch(search);
  };

  /**Delete modal confirmation */
  const handleDeleteCategory = async (category) => {
    const moduleName = "la categoría"
    const confirmed = await confirmDelete(category.name, moduleName);
    
    if (!confirmed) return;

    try {
      await dispatch(destroyCategory(category.id)).unwrap();
      toast.success("Categoría eliminada correctamente");
      if (categories.length === 1 && page > 1) {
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
        icon = {Tag}
        title="Categorías"
        headerActions={
          <Button icon={Plus} onClick={() => navigate("/dashboard/categorias/agregar")}>
            Agregar categoría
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
            placeholder="Buscar categoría..."
          />

          {/**ORDERING */}
          <label className="relative flex w-full items-center sm:w-auto">
            <ArrowDownWideNarrow
              aria-hidden="true"
              className="pointer-events-none absolute left-3 h-4 w-4 text-slate-400"
            />
            <span className="sr-only">Ordenar categorías</span>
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
            <span aria-hidden="true" className="pointer-events-none absolute right-3 text-xs text-slate-400">< ChevronDown size={18}/></span>
          </label>
        </div>

        {error && <p className="mb-3 text-sm text-red-600">{error}</p>}
        
        <Table
          columns={columns}
          data={categories}
          loading={loading}
          onDelete={handleDeleteCategory}
          emptyMessage="No se encontraron categorías"
          url_path="/dashboard/categorias/"
        />
      </Card>
    </div>
  );
}
