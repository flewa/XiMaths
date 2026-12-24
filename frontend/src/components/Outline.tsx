import { Icon } from "./Icon";
import { MathText } from "./MathText";

// En deçà, la page se parcourt d'un coup d'œil.
const MIN_PARTS = 4;

/** Sommaire d'un texte long : un lien par partie. À côté du texte sur grand écran, où il suit la
 * lecture ; replié avant le texte en dessous. À placer dans une <SideColumn>. */
export function Outline({ items }: { items: { id: string; title: string }[] }) {
  if (items.length < MIN_PARTS) return null;
  return (
    <nav aria-label="Sommaire" className="print-hidden">
      <div className="text-sm max-xl:hidden">
        <p className="font-semibold text-ink-deep">Sommaire</p>
        <ol className="mt-1">
          {items.map((item) => (
            <li key={item.id}>
              <a href={`#${item.id}`} className="block py-1 leading-snug text-body hover:text-accent-text hover:underline">
                <MathText>{item.title}</MathText>
              </a>
            </li>
          ))}
        </ol>
      </div>
      <details className="plain group rounded-lg border border-hairline-strong xl:hidden">
        <summary className="flex min-h-12 items-center justify-between gap-3 px-4 font-semibold text-ink-deep">
          Sommaire
          <Icon name="chevron" size={20} className="transition-transform group-open:rotate-180" />
        </summary>
        <ol className="px-4 pb-3">
          {items.map((item) => (
            <li key={item.id}>
              <a href={`#${item.id}`} className="flex min-h-11 items-center text-accent-text">
                <MathText>{item.title}</MathText>
              </a>
            </li>
          ))}
        </ol>
      </details>
    </nav>
  );
}
