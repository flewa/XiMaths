import { MathMarkdown } from "./MathMarkdown";

/** Au défi du jour, chacun reçoit ses propres valeurs : la copie ne répond pas à l'énoncé de la page
 * de l'exercice, mais à celui-ci. Rien pour une copie libre. */
export function EnonceDefi({ statement, mine = false }: { statement: string; mine?: boolean }) {
  if (!statement) return null;
  return (
    <div className="my-3">
      <p className="text-sm text-mute">
        {mine ? "Défi du jour : l'énoncé que tu as reçu" : "Défi du jour : l'énoncé reçu par l'auteur de cette copie"}
      </p>
      <div className="mt-1 text-ink-deep">
        <MathMarkdown>{statement}</MathMarkdown>
      </div>
    </div>
  );
}
