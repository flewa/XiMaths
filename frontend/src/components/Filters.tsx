import Link from "@/components/Link";

import type { Chapitre } from "@/lib/signes";

import { Icon } from "./Icon";
import { PopMenu } from "./PopMenu";
import { Signe } from "./Signe";

export type FilterOption = {
  key: string;
  href: string;
  label: React.ReactNode;
  /** Exercices derrière ce choix ; un choix vide reste écrit, sans lien. */
  count?: number;
  active: boolean;
  title?: string;
  /** Le chapitre de ce choix : son signe, à sa craie, devant le nom. */
  chapitre?: Chapitre | null;
  /** Sous le choix précédent : une notion sous son chapitre. */
  nested?: boolean;
};

export type FilterSection = { title?: string; options: FilterOption[] };

export type Filter = {
  id: string;
  label: string;
  /** Le choix en cours, à la place du nom du filtre sur petit écran. */
  current?: React.ReactNode;
  /** L'adresse sans ce filtre. */
  clearHref: string;
  sections: FilterSection[];
};

// Croisés, les filtres font des centaines d'adresses : aucun intérêt pour un moteur de recherche.
const NOFOLLOW = "nofollow";

function Option({ option }: { option: FilterOption }) {
  const inner = (
    <>
      <span data-craie={option.chapitre ?? undefined} className={`min-w-0 ${option.chapitre ? "flex items-baseline gap-2.5" : ""}`}>
        {option.chapitre && <Signe chapitre={option.chapitre} className="size-[1.15rem] self-center" />}
        {option.label}
      </span>
      {option.count !== undefined && (
        <span className={`shrink-0 tabular-nums ${option.active ? "" : "text-mute"}`}>
          {option.count}
          <span className="sr-only"> {option.count > 1 ? "exercices" : "exercice"}</span>
        </span>
      )}
    </>
  );
  const row = `flex items-baseline justify-between gap-3 rounded-champ px-2.5 py-1.5 leading-snug ${option.nested ? "pl-[2.4rem]" : ""}`;
  if (option.count === 0 && !option.active) return <span className={`${row} text-mute`}>{inner}</span>;
  return (
    <Link
      href={option.href}
      rel={NOFOLLOW}
      scroll={false}
      title={option.title}
      aria-current={option.active ? "true" : undefined}
      className={`${row} ${option.active ? "bg-selected font-semibold text-ink-deep" : "text-body hover:bg-hover hover:text-ink-deep"}`}
    >
      {inner}
    </Link>
  );
}

/** Les choix d'un filtre, par paragraphes : les niveaux ont un titre par filière. */
function Sections({ filter }: { filter: Filter }) {
  return filter.sections.map((section, index) => (
    <div key={section.title ?? index} className={index > 0 ? "mt-3" : ""}>
      {section.title && <p className="px-2.5 pb-0.5 text-sm text-mute">{section.title}</p>}
      <ul>
        {section.options.map((option) => (
          <li key={option.key}>
            <Option option={option} />
          </li>
        ))}
      </ul>
    </div>
  ));
}

/** Les filtres ouverts, les uns sous les autres : la colonne de droite d'un grand écran. */
export function FilterColumn({ filters }: { filters: Filter[] }) {
  return (
    <div className="space-y-7 text-sm">
      {filters.map((filter) => (
        <section key={filter.id} aria-labelledby={`filtre-${filter.id}`}>
          <p id={`filtre-${filter.id}`} className="mb-1.5 px-2.5 text-base font-semibold text-ink-deep">
            {filter.label}
          </p>
          <Sections filter={filter} />
        </section>
      ))}
    </div>
  );
}

/** Les mêmes filtres en menus, sur un écran plus étroit. Sans script : `name` n'en laisse qu'un
 * ouvert à la fois, et `key` referme le menu une fois le choix fait. */
export function FilterMenus({ filters, className = "" }: { filters: Filter[]; className?: string }) {
  return (
    <div className={`relative flex flex-wrap gap-2 ${className}`}>
      {filters.map((filter) => (
        <PopMenu key={`${filter.id} ${filter.clearHref} ${typeof filter.current}`} name="filtres" className="plain sm:relative">
          <summary
            className={`flex min-h-11 items-center gap-1 rounded-bouton border px-3 font-semibold max-sm:text-sm sm:gap-1.5 sm:px-3.5 ${
              filter.current
                ? "border-ink bg-selected text-ink-deep"
                : "border-hairline-strong text-ink-deep hover:border-ink hover:bg-hover"
            }`}
          >
            {filter.current ?? filter.label}
            <Icon name="chevron" size={18} />
          </summary>
          {/* Sur téléphone, le menu prend la largeur de la page plutôt que de dépasser. */}
          <div className="thin-scroll absolute inset-x-0 top-full z-20 mt-1.5 max-h-[26rem] overflow-y-auto rounded-[0.875rem] border border-hairline-strong bg-surface-soft p-2 sm:right-auto sm:w-72">
            {filter.current && (
              <Link
                href={filter.clearHref}
                rel={NOFOLLOW}
                scroll={false}
                className="mb-1.5 flex items-center gap-2 rounded-champ px-2.5 py-1.5 font-semibold text-ink-deep hover:bg-hover"
              >
                <Icon name="close" size={16} />
                Retirer ce filtre
              </Link>
            )}
            <Sections filter={filter} />
          </div>
        </PopMenu>
      ))}
    </div>
  );
}

/** Un filtre actif, qu'on retire d'un clic. */
export function ActiveFilter({ href, children }: { href: string; children: React.ReactNode }) {
  return (
    <Link
      href={href}
      rel={NOFOLLOW}
      scroll={false}
      className="inline-flex min-h-9 items-center gap-1.5 rounded-bouton bg-selected pl-3 pr-2 text-sm font-semibold text-ink-deep hover:text-accent-text"
    >
      <span className="sr-only">Retirer le filtre </span>
      {children}
      <Icon name="close" size={16} />
    </Link>
  );
}
