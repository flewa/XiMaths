import Link from "@/components/Link";

import type { Chapitre } from "@/lib/signes";
import { insecables } from "@/lib/typography";

import { PastilleChapitre, PastillesNiveaux, Signe } from "./Signe";

/** Fil d'Ariane au-dessus du titre : les pages parentes, en liens. La page elle-même n'y est
 * pas répétée, son titre est juste dessous. */
export function Trail({ label = "Fil d'Ariane", items }: { label?: string; items: { href?: string; label: string }[] }) {
  return (
    <nav aria-label={label} className="mb-3 flex flex-wrap gap-x-2 text-base text-mute">
      {items.map((item, index) => (
        <span key={item.label}>
          {index > 0 && <span className="mr-2 text-stone">/</span>}
          {item.href ? (
            <Link href={item.href} className="inline-block py-0.5 hover:text-accent-text hover:underline">
              {item.label}
            </Link>
          ) : (
            item.label
          )}
        </span>
      ))}
    </nav>
  );
}

export type TextRow = {
  key: string;
  href: string;
  title: React.ReactNode;
  /** Le chapitre du texte : sa ligne prend son signe et sa craie. */
  chapitre?: Chapitre | null;
  /** Le nom du chapitre ou de la notion, ou les classes concernées. */
  detail?: string | null;
  /** Avec un chapitre : les niveaux, ou la place au programme, en pastilles. */
  levels?: string[];
  /** Pour l'équipe : publié ou brouillon. */
  draft?: boolean;
  action?: React.ReactNode;
};

/** « Fonctions usuelles », dans le chapitre « Fonctions usuelles » : une fois suffit. */
function repeats(title: React.ReactNode, detail: string) {
  return typeof title === "string" && title.toLowerCase().includes(detail.toLowerCase());
}

/** Une table des matières. Un texte d'un chapitre porte son signe, comme un exercice, et ses
 * niveaux en pastilles ; le nom du chapitre n'est pas redit quand le titre le contient déjà. Sinon,
 * le titre à gauche et une précision en colonne. Avec une action (le PDF d'une fiche), les deux
 * tiennent sur une ligne à toutes les largeurs. */
export function TextList({ rows, ordered = false }: { rows: TextRow[]; ordered?: boolean }) {
  const List = ordered ? "ol" : "ul";
  const title = (row: TextRow) => (
    <Link
      href={row.href}
      className="titre-ligne font-titre block text-pretty text-xl leading-snug text-ink-deep after:absolute after:inset-0"
    >
      {typeof row.title === "string" ? insecables(row.title) : row.title}
      {row.draft && <span className="ml-2 font-sans text-sm font-semibold text-accent-text">Brouillon</span>}
    </Link>
  );
  return (
    <div className="@container mt-4">
      <List className="divide-y divide-hairline border-y border-hairline">
        {rows.map((row) => {
          if (row.action) {
            return (
              <li key={row.key} className="ligne relative grid grid-cols-[minmax(0,1fr)_auto] items-center gap-x-6 py-3.5">
                <div>
                  {title(row)}
                  <span className="text-sm text-mute">{row.detail}</span>
                </div>
                <span className="relative z-10">{row.action}</span>
              </li>
            );
          }
          if (row.chapitre !== undefined) {
            return (
              <li key={row.key} data-craie={row.chapitre ?? undefined} className="ligne ligne-signee relative">
                {row.chapitre ? <Signe chapitre={row.chapitre} /> : <span className="signe" />}
                {title(row)}
                <p className="flex flex-wrap items-center gap-2">
                  {row.detail && !repeats(row.title, row.detail) && <PastilleChapitre>{row.detail}</PastilleChapitre>}
                  <PastillesNiveaux levels={row.levels ?? []} shown={4} />
                </p>
              </li>
            );
          }
          return (
            <li
              key={row.key}
              className="ligne relative py-3.5 @2xl:grid @2xl:grid-cols-[minmax(0,1fr)_16rem] @2xl:items-baseline @2xl:gap-x-6"
            >
              {title(row)}
              <span className="text-sm text-body">{row.detail}</span>
            </li>
          );
        })}
      </List>
    </div>
  );
}

/** Pour l'équipe : combien de textes attendent d'être relus et publiés. */
export function DraftNotice({ children }: { children: React.ReactNode }) {
  return <p className="mt-6 rounded-lg bg-accent-soft px-4 py-3 text-ink">{children}</p>;
}

/** Après un texte : le cours, les preuves, les exercices du même chapitre. */
export function SeeAlso({ items }: { items: { href: string; kind: string; title: string }[] }) {
  if (items.length === 0) return null;
  return (
    <section aria-labelledby="pour-continuer" className="print-hidden mt-16">
      <h2 id="pour-continuer">Sur le même chapitre</h2>
      <ul className="mt-3">
        {items.map((item) => (
          <li key={item.href} className="py-1.5">
            {item.kind}&nbsp;:{" "}
            <Link href={item.href} className="lien">
              {insecables(item.title)}
            </Link>
          </li>
        ))}
      </ul>
    </section>
  );
}

/** Le texte précédent et le suivant, dans l'ordre du cours. */
export function Neighbours({
  label,
  previous,
  next,
}: {
  label: string;
  previous?: { href: string; title: string } | null;
  next?: { href: string; title: string } | null;
}) {
  if (!previous && !next) return null;
  const cell = (item: { href: string; title: string }, word: string, right: boolean) => (
    <Link href={item.href} className={`group block ${right ? "sm:col-start-2 sm:text-right" : ""}`}>
      <span className="block text-sm text-body">{word}</span>
      <span className="font-titre block text-xl leading-snug group-hover:!text-accent-text">
        {insecables(item.title)}
      </span>
    </Link>
  );
  return (
    <nav aria-label={label} className="print-hidden mt-16 grid gap-6 border-t border-hairline-strong pt-6 sm:grid-cols-2">
      {previous && cell(previous, "Précédent", false)}
      {next && cell(next, "Suivant", true)}
    </nav>
  );
}
