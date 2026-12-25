import { unstable_rethrow } from "next/navigation";

/** Difficulté en cinq points, allumés jusqu'à sa valeur ; `withLabel` l'écrit aussi en toutes
 * lettres, `short` en chiffres (« 2/5 »). */
export function Difficulty({
  value,
  withLabel = false,
  short = false,
}: {
  value: number;
  withLabel?: boolean;
  short?: boolean;
}) {
  return (
    <span
      role="img"
      aria-label={`Difficulté ${value} sur 5`}
      title={`Difficulté ${value} sur 5`}
      className="inline-flex items-center gap-2 whitespace-nowrap"
    >
      <svg aria-hidden="true" width="56" height="8" viewBox="0 0 56 8" className="shrink-0">
        {[0, 1, 2, 3, 4].map((index) => (
          <circle key={index} cx={4 + index * 12} cy="4" r="3.6" fill={index < value ? "var(--accent)" : "var(--hairline-strong)"} />
        ))}
      </svg>
      {withLabel && <span>difficulté {value}/5</span>}
      {short && !withLabel && <span className="tabular-nums">{value}/5</span>}
    </span>
  );
}

const LICENSES: Record<string, { label: string; url: string }> = {
  "CC-BY-SA-4.0": { label: "CC BY-SA 4.0", url: "https://creativecommons.org/licenses/by-sa/4.0/deed.fr" },
};

/** Licence d'un contenu, lisible et liée à son texte quand on la connaît. */
export function License({ code }: { code: string }) {
  const license = LICENSES[code];
  if (!license) return <>{code}</>;
  return (
    <a href={license.url} rel="license" className="lien">
      {license.label}
    </a>
  );
}

export function LevelTags({ levels }: { levels: string[] }) {
  return <span className="font-medium text-ink">{levels.join(", ")}</span>;
}

/** À appeler dans le catch d'une page : laisse remonter les signaux internes de Next
 * (rendu dynamique, redirection), puis consigne la vraie erreur. */
export function logApiError(error: unknown) {
  unstable_rethrow(error);
  console.error(error);
}

export function ApiUnavailable() {
  return (
    <div role="alert">
      <h1>L&apos;API ne répond pas</h1>
      <p className="mt-5 text-body">Lance le backend Django sur le port 8000, puis recharge la page.</p>
    </div>
  );
}
