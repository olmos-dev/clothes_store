import { ChevronLeft, ChevronRight } from 'lucide-react';

export default function Pagination({ count, page, pageSize = 10, next, previous, loading = false, onChange }) {
  const totalPages = Math.max(1, Math.ceil(count / pageSize));
  if (totalPages <= 1) return null;

  return (
    <div className="flex items-center justify-between gap-2 text-sm">
      <span className="text-slate-500">
        Página <strong className="text-slate-700">{page}</strong> de{' '}
        <strong className="text-slate-700">{totalPages}</strong>{' '}
        <span className="hidden sm:inline">· {count} registros</span>
      </span>

      <div className="flex items-center gap-1">
        <button
          disabled={!previous || loading}
          onClick={() => onChange(page - 1)}
          className="p-2 rounded-lg border border-slate-200 text-slate-600
                     hover:bg-slate-50 disabled:opacity-40 disabled:cursor-not-allowed transition"
          aria-label="Anterior"
        >
          <ChevronLeft className="w-4 h-4" />
        </button>

        {Array.from({ length: totalPages }, (_, i) => i + 1)
          .filter((p) => p === 1 || p === totalPages || Math.abs(p - page) <= 1)
          .map((p, i, arr) => (
            <span key={p} className="flex items-center">
              {i > 0 && arr[i - 1] !== p - 1 && (
                <span className="px-1 text-slate-400">…</span>
              )}
              <button
                disabled={loading}
                onClick={() => onChange(p)}
                className={`min-w-[34px] px-2 py-1.5 rounded-lg text-sm font-medium transition
                  ${p === page
                    ? 'bg-blue-600 text-white'
                    : 'text-slate-600 hover:bg-slate-100'}`}
              >
                {p}
              </button>
            </span>
          ))}

        <button
          disabled={!next || loading}
          onClick={() => onChange(page + 1)}
          className="p-2 rounded-lg border border-slate-200 text-slate-600
                     hover:bg-slate-50 disabled:opacity-40 disabled:cursor-not-allowed transition"
          aria-label="Siguiente"
        >
          <ChevronRight className="w-4 h-4" />
        </button>
      </div>
    </div>
  );
}
