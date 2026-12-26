import Link from "next/link";

import { Icon, type IconName } from "./Icon";

/** Pour les niveaux et les chapitres, plusieurs sur une ligne de téléphone. */
export const petitePastilleClass =
  "inline-flex min-h-7 items-center rounded-[0.875rem] bg-selected px-2.5 text-sm text-ink-deep hover:bg-surface-dark-elevated";

/** Des pastilles côte à côte, qui passent à la ligne. */
export function Pastilles({ children }: { children: React.ReactNode }) {
  return <ul className="flex flex-wrap gap-2">{children}</ul>;
}

/** Une pastille mène à une page. `kind` dit à voix haute ce que l'icône montre. Le rayon vaut la
 * moitié d'une ligne : un nom qui passe à la deuxième garde des coins ronds. */
export function Pastille({
  href,
  icon,
  kind,
  children,
}: {
  href: string;
  icon: IconName;
  kind: string;
  children: React.ReactNode;
}) {
  return (
    <li>
      <Link
        href={href}
        className="inline-flex min-h-9 items-center gap-1.5 rounded-[1.125rem] bg-selected px-3 py-1.5 text-sm leading-snug text-ink-deep hover:bg-surface-dark-elevated"
      >
        <Icon name={icon} size={16} className="text-mute" />
        <span className="sr-only">{kind}&nbsp;: </span>
        <span>{children}</span>
      </Link>
    </li>
  );
}
