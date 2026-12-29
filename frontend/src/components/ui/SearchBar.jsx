import { Search } from 'lucide-react';

export default function SearchBar({ value, onChange, onSearch, placeholder = 'Buscar...' }) {
  return (
    <form
      onSubmit={(e) => {
        e.preventDefault();
        onSearch?.();
      }}
      className="flex items-center gap-2 w-full sm:w-auto"
    >
      <div className="relative flex-1 sm:w-64">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400" />
        <input
          type="text"
          value={value}
          onChange={(e) => onChange(e.target.value)}
          placeholder={placeholder}
          className="w-full pl-9 pr-3 py-2 text-sm rounded-lg border border-slate-200
                     focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500
                     transition"
        />
      </div>
      <button
        type="submit"
        className="px-4 py-2 text-sm font-medium rounded-lg bg-blue-600 text-white
                   hover:bg-blue-700 active:bg-blue-800 transition"
      >
        Buscar
      </button>
    </form>
  );
}