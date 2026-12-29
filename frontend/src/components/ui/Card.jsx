export default function Card({ icon: Icon, title, headerActions, footer, children }) {
  return (
    <div className="bg-white rounded-xl shadow-sm border border-slate-200 overflow-hidden">
      {/* Header */}
      {(title || headerActions) && (
        <div className="flex items-center justify-between px-5 py-4 border-b border-slate-100">
          {title && (
            <h2 className="inline-flex items-center gap-2 text-base md:text-lg font-semibold text-slate-800">
              {Icon && <Icon className="w-5 h-5 text-slate-600" />}
              <span>{title}</span>
            </h2>
          )}
          {headerActions && <div>{headerActions}</div>}
        </div>
      )}

      {/* Body */}
      <div className="p-5">{children}</div>

      {/* Footer */}
      {footer && (
        <div className="px-5 py-3 border-t border-slate-100 bg-slate-50/50">
          {footer}
        </div>
      )}
    </div>
  );
}