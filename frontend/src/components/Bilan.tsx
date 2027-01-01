import Link from "@/components/Link";

import type { Progress } from "@/lib/api";

import { Cases } from "./Cases";
import { ProgressBar } from "./ProgressBar";
import { WeekDays } from "./WeekDays";

/** Où en est un membre : son niveau, trois chiffres, sa semaine. `progress` : pas encore arrivé
 * (undefined) ou indisponible (null). `href` : le niveau mène à une page. */
export function Bilan({
  level,
  points,
  progress,
  href,
  className = "",
  daysClassName = "",
}: {
  level: number;
  points: number;
  progress: Progress | null | undefined;
  href?: string;
  className?: string;
  daysClassName?: string;
}) {
  const contributor = progress?.contributor;
  const summary = progress?.summary;
  const many = (count = 0) => count > 1;
  const head = (
    <>
      <span className="flex items-baseline justify-between gap-3">
        <span className="font-titre text-lg leading-tight text-ink-deep">Niveau {level}</span>
        <span className="text-xs text-mute tabular-nums">
          {points} point{many(points) ? "s" : ""}
          {contributor?.next ? ` sur ${contributor.next}` : ""}
        </span>
      </span>
      {/* Refaite à l'arrivée des chiffres : elle se remplit à ce moment-là. */}
      {progress !== null && (
        <ProgressBar
          key={contributor ? "connu" : "attente"}
          accent
          done={contributor ? (contributor.next ? contributor.points - contributor.floor : 1) : 0}
          target={contributor?.next ? contributor.next - contributor.floor : 1}
          className="mt-2 !block !w-full"
        />
      )}
    </>
  );
  const headClass = "block rounded-t-lg px-3 pb-3 pt-2.5";
  return (
    <div className={`rounded-lg [&>*+*]:border-t [&>*+*]:border-hairline ${className}`}>
      {href ? (
        <Link href={href} className={`${headClass} hover:bg-hover`}>
          {head}
        </Link>
      ) : (
        <p className={headClass}>{head}</p>
      )}
      {progress !== null && (
        <>
          <Cases
            items={[
              {
                value: summary?.validated_exercises,
                label: many(summary?.validated_exercises) ? "exercices réussis" : "exercice réussi",
              },
              { value: summary?.reviews_done, label: many(summary?.reviews_done) ? "relectures rendues" : "relecture rendue" },
              { value: progress?.streak, label: many(progress?.streak) ? "semaines d'affilée" : "semaine d'affilée" },
            ]}
          />
          <div className={`min-h-11 px-2.5 py-2 ${daysClassName}`}>
            {progress && <WeekDays days={progress.days} className="[&>span]:size-7" />}
          </div>
        </>
      )}
    </div>
  );
}
