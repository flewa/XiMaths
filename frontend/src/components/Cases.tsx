/** Trois chiffres côte à côte, chacun dans sa case. Pas encore connu, un chiffre laisse sa place. */
export function Cases({
  items,
  large = false,
}: {
  items: { value: number | undefined; label: string }[];
  large?: boolean;
}) {
  return (
    <dl className="grid grid-cols-3 divide-x divide-hairline">
      {items.map(({ value, label }) => (
        <div key={label} className={`flex flex-col-reverse justify-end gap-1 ${large ? "px-4 py-3.5 sm:px-5" : "px-3 py-2.5 max-[22.5rem]:px-2"}`}>
          <dt className={`leading-tight text-mute ${large ? "text-sm" : "text-xs"}`}>{label}</dt>
          <dd className={`font-titre leading-none text-ink-deep tabular-nums ${large ? "text-3xl" : "text-2xl"}`}>
            {value ?? <span className="text-mute">…</span>}
          </dd>
        </div>
      ))}
    </dl>
  );
}
