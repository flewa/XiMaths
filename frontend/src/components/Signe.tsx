import { type Chapitre, SIGNES } from "@/lib/signes";

/** Le signe d'un chapitre, à sa craie : la couleur vient du premier parent qui porte `data-craie`.
 * Le nom du chapitre est toujours écrit à côté, les lecteurs d'écran l'ignorent. */
export function Signe({ chapitre, className = "" }: { chapitre: Chapitre; className?: string }) {
  return (
    <svg aria-hidden="true" viewBox="0 0 100 100" className={`signe shrink-0 ${className}`}>
      <path d={SIGNES[chapitre]} />
    </svg>
  );
}

/** Le chapitre d'une ligne, en pastille à sa craie ; `chapitre` absent, celle de la ligne. */
export function PastilleChapitre({ chapitre, children }: { chapitre?: Chapitre | null; children: React.ReactNode }) {
  return (
    <span data-craie={chapitre ?? undefined} className="etiquette etiquette-craie">
      {children}
    </span>
  );
}

/** Les niveaux d'une ligne, en pastilles : les premiers, puis « +n ». */
export function PastillesNiveaux({ levels, shown = 3 }: { levels: string[]; shown?: number }) {
  if (levels.length === 0) return null;
  // Une pastille « +1 » prendrait la place du niveau qu'elle cache.
  const visible = levels.length === shown + 1 ? levels : levels.slice(0, shown);
  const more = levels.length - visible.length;
  return (
    <span className="contents" title={levels.join(", ")}>
      <span className="sr-only">Niveaux : {levels.join(", ")}.</span>
      {visible.map((level) => (
        <span key={level} aria-hidden="true" className="etiquette">
          {level}
        </span>
      ))}
      {more > 0 && (
        <span aria-hidden="true" className="etiquette">
          +{more}
        </span>
      )}
    </span>
  );
}
