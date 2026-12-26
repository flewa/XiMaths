/** Des chiffres dits en une phrase : « 12 points, 3 copies validées et 5 relectures rendues. » */
export function Figures({
  items,
  className = "",
}: {
  items: { value: number; label: string }[];
  className?: string;
}) {
  if (items.length === 0) return null;
  return (
    <p className={`max-w-[46ch] text-xl leading-relaxed text-body ${className}`}>
      {items.map((item, index) => (
        <span key={item.label}>
          {index > 0 && (index === items.length - 1 ? " et " : ", ")}
          <span className="whitespace-nowrap">
            <span className="font-titre text-[1.4em] leading-none text-ink-deep tabular-nums">{item.value}</span>{" "}
            {item.label.split(" ")[0]}
          </span>
          {item.label.includes(" ") && ` ${item.label.split(" ").slice(1).join(" ")}`}
        </span>
      ))}
      .
    </p>
  );
}
