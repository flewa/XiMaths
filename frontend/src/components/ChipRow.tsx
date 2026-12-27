import { Icon } from "./Icon";

// Au-delà, une liste de liens repousse les exercices de plusieurs écrans sur téléphone.
const PHONE_LIMIT = 8;
// Au-delà, la liste se lit mieux en colonnes qu'en ligne.
const INLINE_LIMIT = 6;

/** Des liens précédés de leur libellé (« Par notion »). Peu nombreux, ils se suivent sur une
 * ligne ; nombreux, ils se rangent en colonnes, comme un index. Sur téléphone, une liste longue
 * se replie derrière un bouton qui donne leur nombre, et sur ordinateur aussi avec `fold`, quand
 * elle précède ce qu'on vient chercher. Sinon les deux versions coexistent dans la page, une
 * seule est affichée. */
export function ChipRow({
  label,
  count,
  className = "mt-5",
  fold = false,
  children,
}: {
  label: string;
  count: number;
  className?: string;
  fold?: boolean;
  children: React.ReactNode;
}) {
  if (count === 0) return null;
  const links = (
    <div
      className={
        count > INLINE_LIMIT
          ? "gap-x-8 sm:columns-2 lg:columns-3 [&>*]:block [&>*]:break-inside-avoid"
          : "flex flex-wrap gap-x-6"
      }
    >
      {children}
    </div>
  );
  const row = (
    <>
      <p className="font-semibold text-ink-deep">{label}</p>
      <div className="mt-1">{links}</div>
    </>
  );
  if (count <= PHONE_LIMIT) return <div className={className}>{row}</div>;
  return (
    <div className={className}>
      {!fold && <div className="max-sm:hidden">{row}</div>}
      <details className={`plain group ${fold ? "" : "sm:hidden"}`}>
        <summary className="flex min-h-11 items-center gap-2 font-semibold text-ink-deep">
          {label} ({count})
          <Icon name="chevron" size={18} className="transition-transform group-open:rotate-180" />
        </summary>
        {links}
      </details>
    </div>
  );
}

/** Classe d'un lien de ces listes : couleur du texte, pas corail, car toute la liste est faite de
 * liens. Le nombre d'exercices suit le dernier mot, même quand le nom passe à la ligne. */
export const chipLinkClass =
  "inline-block py-1.5 leading-snug text-ink decoration-1 underline-offset-4 hover:text-accent-text hover:underline";
