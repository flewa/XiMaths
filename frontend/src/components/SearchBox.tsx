import { Icon } from "./Icon";

/** Recherche d'exercices : un formulaire simple vers le catalogue (/exercices?q=…), sans script. */
export function SearchBox({
  id,
  defaultValue = "",
  className = "",
  keep = {},
}: {
  id: string;
  defaultValue?: string;
  className?: string;
  /** Autres paramètres de l'adresse à garder pendant la recherche : filtres, tri. */
  keep?: Record<string, string | undefined>;
}) {
  return (
    <form
      action="/exercices"
      role="search"
      className={`flex h-12 items-center gap-2.5 rounded-lg border border-hairline-strong bg-surface-soft px-3.5 text-mute focus-within:border-accent focus-within:ring-3 focus-within:ring-accent/20 ${className}`}
    >
      <Icon name="search" size={20} />
      {Object.entries(keep).map(([name, value]) => value && <input key={name} type="hidden" name={name} value={value} />)}
      <label htmlFor={id} className="sr-only">
        Chercher un exercice
      </label>
      <input
        id={id}
        name="q"
        type="search"
        defaultValue={defaultValue}
        placeholder="Chercher un exercice, une notion…"
        className="min-w-0 flex-1 bg-transparent text-base text-ink outline-none placeholder:text-mute"
      />
    </form>
  );
}
