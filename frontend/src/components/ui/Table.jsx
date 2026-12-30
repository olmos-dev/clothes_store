import { Link } from "react-router-dom";
import { Edit, Trash } from "lucide-react";


export default function Table({
  columns,
  data = [],
  loading = false,
  onDelete,
  emptyMessage = 'No hay registros',
  rowKey = 'id',
  url_path = "#",
}) {
  return (
    <div className="overflow-x-auto -mx-5 px-5">
      <table className="w-full min-w-[600px] text-sm">
        <thead>
          <tr className="border-b border-slate-200 text-left text-xs uppercase tracking-wider text-slate-500">
            {columns.map((col) => (
              <th key={col.key} className="py-3 px-4 font-semibold">
                {col.label}
              </th>
            ))}
            <th className="py-3 px-4 font-semibold text-right">Acciones</th>
          </tr>
        </thead>

        <tbody className="divide-y divide-slate-100">
          {loading ? (
            <tr>
              <td colSpan={columns.length + 1} className="py-10 text-center text-slate-400">
                Cargando…
              </td>
            </tr>
          ) : data.length === 0 ? (
            <tr>
              <td colSpan={columns.length + 1} className="py-10 text-center text-slate-400">
                {emptyMessage}
              </td>
            </tr>
          ) : (
            data.map((row) => (
              <tr key={row[rowKey]} className="hover:bg-slate-50 transition">
                {columns.map((col) => (
                  <td key={col.key} className="py-3 px-4 text-slate-700">
                    {col.render ? col.render(row) : row[col.key]}
                  </td>
                ))}
                <td className="py-3 px-4">
                  <div className="flex items-center justify-end gap-2">
                    <Link 
                      to={`${url_path}${row.id}`} 
                      className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium rounded-lg bg-blue-50 text-blue-600 hover:bg-blue-100 transition"
                    >
                      <Edit className="w-4 h-4" />
                      <span>Editar</span>
                    </Link>

                    <button
                      onClick={() => onDelete?.(row)}
                      className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium rounded-lg
                                bg-red-50 text-red-600 hover:bg-red-100 transition"
                    >
                      <Trash className="w-4 h-4" />
                      <span>Eliminar</span>
                    </button>
                  </div>
                </td>
              </tr>
            ))
          )}
        </tbody>
      </table>
    </div>
  );
}