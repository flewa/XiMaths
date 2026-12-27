import type { TeamRole } from "@/lib/api";

import { Icon } from "./Icon";

const LABELS: Record<TeamRole, string> = { moderateur: "Modérateur", administrateur: "Administrateur" };

/** Le rôle d'un membre de l'équipe, à côté de son pseudo ou de son niveau : vert pour un
 * modérateur, rouge pour un administrateur. */
export function PastilleRole({ role, className = "" }: { role: TeamRole; className?: string }) {
  return (
    <span data-role={role} className={`pastille-role font-titre ${className}`}>
      <Icon name="shield" size={14} />
      {LABELS[role]}
    </span>
  );
}
