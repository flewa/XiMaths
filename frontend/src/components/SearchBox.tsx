import { Icon } from "./Icon";

/** Recherche : un formulaire simple vers la page des résultats, sans script. Elle porte sur tout le
 * site (/recherche), ou sur les exercices seuls dans le catalogue, qui garde ses filtres. */
export function SearchBox({
  id,
  label = "Chercher sur le site",
  placeholder = "Un théorème, un exercice…",
  action = "/recherche",
  defaultValue = "",
  className = "h-12",
  keep = {},
}: {
  id: string;
  label?: string;
  placeholder?: string;
  action?: string;
  defaultValue?: string;
  className?: string;
  /** Autres paramètres de l'adresse à garder pendant la recherche : filtres, tri. */
  keep?: Record<string, string | undefined>;
}) {
  return (
    <form
      action={action}
      role="search"
      className={`flex items-center gap-2.5 rounded-bouton border border-hairline-strong bg-surface-soft px-3.5 text-mute focus-within:border-accent focus-within:ring-3 focus-within:ring-accent/20 ${className}`}
    >
      <Icon name="search" size={18} />
      {Object.entries(keep).map(([name, value]) => value && <input key={name} type="hidden" name={name} value={value} />)}
      <label htmlFor={id} className="sr-only">
        {label}
      </label>
      <input
        id={id}
        name="q"
        type="search"
        required
        defaultValue={defaultValue}
        placeholder={placeholder}
        className="min-w-0 flex-1 bg-transparent text-base text-ink outline-none placeholder:text-mute"
      />
    </form>
  );
}
