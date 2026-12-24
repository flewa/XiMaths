/** Quelques nombres et ce qu'ils comptent, sur une ligne : le bilan d'un membre. */
export function Figures({ items, className = "" }: { items: { value: number; label: string }[]; className?: string }) {
  if (items.length === 0) return null;
  return (
    <dl className={`flex flex-wrap gap-x-12 gap-y-5 ${className}`}>
      {items.map((item) => (
        <div key={item.label} className="flex flex-col-reverse">
          <dt className="text-body">{item.label}</dt>
          <dd className="font-titre text-[2.6rem] leading-none text-ink-deep tabular-nums">{item.value}</dd>
        </div>
      ))}
    </dl>
  );
}
