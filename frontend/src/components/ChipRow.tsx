import { Icon } from "./Icon";

// Au-delà, une liste de liens repousse les exercices de plusieurs écrans sur téléphone.
const PHONE_LIMIT = 8;
// Au-delà, la liste se lit mieux en colonnes qu'en ligne.
const INLINE_LIMIT = 6;

/** Des liens précédés de leur libellé (« Par notion »). Peu nombreux, ils se suivent sur une
 * ligne ; nombreux, ils se rangent en colonnes, comme un index. Sur téléphone, une liste longue
 * se replie derrière un bouton qui donne leur nombre. Les deux versions coexistent dans la
 * page, une seule est affichée. */
export function ChipRow({
  label,
  count,
  className = "mt-5",
  children,
}: {
  label: string;
  count: number;
  className?: string;
  children: React.ReactNode;
}) {
  if (count === 0) return null;
  const links = (
    <div
      className={
        count > INLINE_LIMIT
          ? "gap-x-8 sm:columns-2 lg:columns-3 [&>*]:flex [&>*]:break-inside-avoid"
          : "flex flex-wrap gap-x-6"
      }
    >
      {children}
    </div>
  );
  const row = (
    <>
      <p className="font-semibold text-ink-deep">{label}</p>
      <div className="mt-0.5">{links}</div>
    </>
  );
  if (count <= PHONE_LIMIT) return <div className={className}>{row}</div>;
  return (
    <div className={className}>
      <div className="max-sm:hidden">{row}</div>
      <details className="plain group sm:hidden">
        <summary className="flex min-h-11 items-center gap-2 font-semibold text-accent-text">
          {label} ({count})
          <Icon name="chevron" size={18} className="transition-transform group-open:rotate-180" />
        </summary>
        {links}
      </details>
    </div>
  );
}

/** Classe d'un lien de ces listes. */
export const chipLinkClass =
  "inline-flex min-h-9 items-center gap-1 leading-snug text-accent-text decoration-[1.5px] underline-offset-[3px] hover:underline";
