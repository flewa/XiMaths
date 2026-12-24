import Link from "next/link";

import type { Level } from "@/lib/api";
import { LEVEL_TRACKS } from "@/lib/labels";

import { Icon } from "./Icon";

/** Choix du niveau du fil : un menu déroulant, sans script. Il se referme en changeant de page. */
export function LevelPicker({
  levels,
  current,
  hrefFor,
}: {
  levels: Level[];
  current: string | undefined;
  hrefFor: (code: string | undefined) => string;
}) {
  const option = (active: boolean) =>
    `block px-4 py-1.5 ${active ? "font-semibold text-accent-text" : "text-ink hover:bg-hover hover:text-accent-text"}`;
  return (
    <details key={current ?? "tous"} className="plain relative">
      <summary className="flex min-h-10 items-center gap-1.5 font-semibold text-accent-text hover:underline">
        {current ? (levels.find((level) => level.code === current)?.name ?? current) : "Tous niveaux"}
        <Icon name="chevron" size={18} />
      </summary>
      <div className="thin-scroll absolute right-0 top-full z-10 mt-1 max-h-96 w-64 overflow-y-auto rounded-xl border border-hairline-strong bg-surface-soft py-2">
        <Link href={hrefFor(undefined)} className={option(!current)}>
          Tous les niveaux
        </Link>
        {LEVEL_TRACKS.map(({ track, label }) => (
          <div key={track} className="mt-2">
            <p className="px-4 py-1 text-sm text-mute">{label}</p>
            {levels
              .filter((level) => level.track === track)
              .map((level) => (
                <Link key={level.code} href={hrefFor(level.code)} className={option(current === level.code)}>
                  {level.name}
                </Link>
              ))}
          </div>
        ))}
      </div>
    </details>
  );
}

/** Les niveaux en colonne, à côté du catalogue : par filière, les codes seulement. */
export function LevelColumn({
  levels,
  current,
  hrefFor,
}: {
  levels: Level[];
  current: string | undefined;
  hrefFor: (code: string | undefined) => string;
}) {
  const option = (active: boolean) =>
    `inline-flex min-h-8 items-center ${
      active ? "font-semibold text-accent-text" : "text-ink hover:text-accent-text hover:underline"
    }`;
  return (
    <nav aria-label="Niveaux" className="space-y-4 text-sm">
      <Link href={hrefFor(undefined)} aria-current={!current ? "true" : undefined} className={option(!current)}>
        Tous les niveaux
      </Link>
      {LEVEL_TRACKS.map(({ track, label }) => (
        <div key={track}>
          <p className="font-semibold text-ink-deep">{label}</p>
          <p className="flex flex-wrap gap-x-4">
            {levels
              .filter((level) => level.track === track)
              .map((level) => (
                <Link
                  key={level.code}
                  href={hrefFor(level.code)}
                  title={level.name}
                  aria-current={current === level.code ? "true" : undefined}
                  className={option(current === level.code)}
                >
                  {level.code}
                </Link>
              ))}
          </p>
        </div>
      ))}
    </nav>
  );
}
