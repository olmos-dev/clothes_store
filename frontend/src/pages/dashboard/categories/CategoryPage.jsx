import { useEffect, useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { Plus,Tag } from 'lucide-react';
import { useNavigate } from 'react-router-dom';
import Card from '../../../components/ui/Card';
import SearchBar from '../../../components/ui/SearchBar';
import Button from '../../../components/ui/Button';
import Table from '../../../components/ui/Table';
import Pagination from '../../../components/ui/Pagination';
import { fetchCategories } from '../../../features/categories/categorySlice';

const PAGE_SIZE = 10;
const columns = [{ key: 'name', label: 'Nombre' }];

export default function CategoryPage() {
  const dispatch = useDispatch();
  const access = useSelector((state) => state.auth.access);
  const { categories, count, next, previous, loading, error } = useSelector(
    (state) => state.categories,
  );
  const [search, setSearch] = useState('');
  const [appliedSearch, setAppliedSearch] = useState('');
  const [page, setPage] = useState(1);

  useEffect(() => {
    if (access) {
      dispatch(fetchCategories({ access, page, pageSize: PAGE_SIZE, search: appliedSearch }));
    }
  }, [dispatch, access, page, appliedSearch]);

  const navigate = useNavigate();

  const handleSearch = () => {
    setPage(1);
    setAppliedSearch(search);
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
        </div>

        {error && <p className="mb-3 text-sm text-red-600">{error}</p>}
        <Table
          columns={columns}
          data={categories}
          loading={loading}
          onEdit={(row) => console.log('Editar', row)}
          onDelete={(row) => console.log('Eliminar', row)}
          emptyMessage="No se encontraron categorías"
        />
      </Card>
    </div>
  );
}
