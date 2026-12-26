import type { Progress } from "@/lib/api";

const DAY_LETTERS = ["L", "M", "M", "J", "V", "S", "D"];
const DAY_NAMES = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"];

/** La semaine, une lettre par jour : sur un rond plein si le membre a travaillé, soulignée pour
 * aujourd'hui. */
export function WeekDays({
  days,
  className = "",
}: {
  days: Progress["days"];
  className?: string;
}) {
  const today = days.findLastIndex((day) => !day.future);
  const active = days.flatMap((day, index) => (day.active ? [DAY_NAMES[index]] : []));
  return (
    <span
      role="img"
      aria-label={active.length ? `Jours actifs : ${active.join(", ")}` : "Aucun jour actif cette semaine"}
      data-vue=""
      className={`flex justify-between ${className}`}
    >
      {days.map((day, index) => (
        <span
          key={day.date}
          style={{ "--rang": active.indexOf(DAY_NAMES[index]) } as React.CSSProperties}
          className={`grid size-8 place-items-center rounded-full text-sm font-semibold ${
            day.active ? "jour-actif bg-ink-deep text-canvas" : index === today ? "text-ink-deep" : "text-mute"
          } ${index === today ? "underline decoration-2 underline-offset-4" : ""}`}
        >
          {DAY_LETTERS[index]}
        </span>
      ))}
    </span>
  );
}
