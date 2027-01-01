"use client";

import Link from "@/components/Link";
import { useRouter } from "next/navigation";
import { useState } from "react";

import type { Level } from "@/lib/api";
import { apiPost } from "@/lib/client-api";
import { LEVEL_TRACKS } from "@/lib/labels";

import { FormMessage, choiceClass } from "./Form";

/** Une seule question, un seul geste : toucher son niveau l'enregistre et ramène à la page d'où
 * l'on vient. */
export function ChoixNiveau({ levels, next }: { levels: Level[]; next: string }) {
  const router = useRouter();
  const [chosen, setChosen] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  async function choose(code: string) {
    setChosen(code);
    setError(null);
    const saved = await apiPost("/auth/preferences", { declared_level: code });
    if (!saved.ok) {
      setChosen(null);
      return setError(saved.error);
    }
    router.push(next);
    router.refresh();
  }

  return (
    <div className="space-y-7">
      {LEVEL_TRACKS.map(({ track, label }) => {
        const group = levels.filter((level) => level.track === track);
        if (group.length === 0) return null;
        return (
          <div key={track} role="group" aria-label={label}>
            <p aria-hidden="true" className="font-semibold text-ink-deep">
              {label}
            </p>
            <div className="mt-3 flex flex-wrap gap-2">
              {group.map((level) => (
                <button
                  key={level.code}
                  type="button"
                  aria-pressed={chosen === level.code}
                  title={level.name}
                  disabled={chosen !== null}
                  onClick={() => choose(level.code)}
                  className={choiceClass}
                >
                  {level.code}
                </button>
              ))}
            </div>
          </div>
        );
      })}
      <FormMessage error={error} />
      <p>
        <Link href={next} className="lien inline-flex min-h-10 items-center">
          Répondre plus tard
        </Link>
      </p>
    </div>
  );
}
