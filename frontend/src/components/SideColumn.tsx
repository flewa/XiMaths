import Link from "@/components/Link";

/** Ce qui entoure le texte d'une page : niveau, sommaire, filtres, actions. À droite sur grand
 * écran, où il reste en vue pendant la lecture ; à sa place dans la page en dessous de 1360 px. */
export function SideColumn({
  label,
  className = "",
  children,
}: {
  label: string;
  className?: string;
  children: React.ReactNode;
}) {
  return (
    <aside aria-label={label} className={`a-cote ${className}`}>
      <div className="a-cote-fixe">{children}</div>
    </aside>
  );
}

/** Une liste de liens de cette colonne, sous son titre : masquée sous 1360 px quand la page en a
 * déjà une version pour petit écran (`wideOnly`). */
export function SideList({
  title,
  items,
  wideOnly = false,
}: {
  title: string;
  items: { href: string; label: React.ReactNode; active?: boolean; title?: string }[];
  wideOnly?: boolean;
}) {
  if (items.length === 0) return null;
  return (
    <div className={`text-sm ${wideOnly ? "max-xl:hidden" : ""} [&+&]:mt-6`}>
      <p className="font-semibold text-ink-deep">{title}</p>
      <ul className="mt-1">
        {items.map((item) => (
          <li key={item.href}>
            <Link
              href={item.href}
              title={item.title}
              aria-current={item.active ? "true" : undefined}
              className={`block py-1 leading-snug ${
                item.active ? "font-semibold text-accent-text" : "text-body hover:text-accent-text hover:underline"
              }`}
            >
              {item.label}
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
