import Link from "next/link";

import { Icon, type IconName } from "./Icon";

// Le rayon vaut la moitié d'une ligne : un nom qui passe à la deuxième garde des coins ronds.
const shape = "inline-flex items-center gap-1.5 rounded-[1.125rem] px-3 py-1.5 text-sm leading-snug";
/** Une pastille où l'on appuie est pleine ; une qui donne un fait est cernée. */
export const pastilleClass = `${shape} min-h-9 bg-selected text-ink-deep hover:bg-surface-dark-elevated`;
/** Pour les niveaux et les chapitres, plusieurs sur une ligne de téléphone. */
export const petitePastilleClass =
  "inline-flex min-h-7 items-center rounded-[0.875rem] bg-selected px-2.5 text-sm text-ink-deep hover:bg-surface-dark-elevated";
const factClass = `${shape} border border-hairline-strong text-ink`;

/** Des pastilles côte à côte, qui passent à la ligne. */
export function Pastilles({ className = "", children }: { className?: string; children: React.ReactNode }) {
  return <ul className={`flex flex-wrap gap-2 ${className}`}>{children}</ul>;
}

/** Une pastille : un lien si elle a une adresse, sinon un fait. `kind` dit à voix haute ce que
 * l'icône montre ; `count` est ce qui attend derrière le lien. */
export function Pastille({
  href,
  icon,
  kind,
  count = 0,
  children,
}: {
  href?: string;
  icon?: IconName;
  kind?: string;
  count?: number;
  children: React.ReactNode;
}) {
  const content = (
    <>
      {icon && <Icon name={icon} size={16} className="text-mute" />}
      {kind && <span className="sr-only">{kind}&nbsp;: </span>}
      <span>{children}</span>
      {count > 0 && (
        <span className="rounded-full bg-accent px-1.5 text-xs font-semibold leading-5 text-accent-ink">{count}</span>
      )}
    </>
  );
  return (
    <li>
      {href ? (
        <Link href={href} className={pastilleClass}>
          {content}
        </Link>
      ) : (
        <span className={factClass}>{content}</span>
      )}
    </li>
  );
}
