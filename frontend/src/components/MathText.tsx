import katex from "katex";
import { Fragment } from "react";

import { MACROS } from "@/lib/katex-macros";
import { insecables } from "@/lib/typography";

// Une formule en ligne : $…$, sans $ à l'intérieur.
const FORMULA = /\$([^$]+)\$/g;
// Ce qui suit une formule et ne doit pas passer seul à la ligne.
const PUNCTUATION = /^(?:\u00a0[:;?!»]|[,.;)])/;
// La fin d'une formule rendue : son dernier morceau, puis ses deux enveloppes.
const FORMULA_END = "</span></span></span>";

const OPTIONS = { throwOnError: false, strict: "ignore" as const, trust: false, maxExpand: 1000, maxSize: 10 };

/** La formule, avec la ponctuation qui la suit dans son dernier morceau : le navigateur couperait
 * sinon la ligne entre les deux. La ponctuation vient d'une courte liste, sans rien à échapper. */
function formulaHtml(tex: string, mark: string) {
  const html = katex.renderToString(tex, { ...OPTIONS, macros: { ...MACROS } });
  if (!mark) return { html, joined: true };
  if (!html.includes("katex-base") || !html.endsWith(FORMULA_END)) return { html, joined: false };
  return { html: `${html.slice(0, -FORMULA_END.length)}<span>${mark}</span>${FORMULA_END}`, joined: true };
}

/** Une ligne de texte (un titre d'exercice) dont les formules $…$ sont rendues par KaTeX.
 * Le reste est du texte ordinaire ; une formule invalide s'affiche en rouge, sans casser
 * la page. */
export function MathText({ children }: { children: string }) {
  const parts: React.ReactNode[] = [];
  let last = 0;
  const text = (end?: number) => insecables(children.slice(last, end));
  for (const match of children.matchAll(FORMULA)) {
    if (match.index > last) parts.push(<Fragment key={`t${last}`}>{text(match.index)}</Fragment>);
    last = match.index + match[0].length;
    const mark = PUNCTUATION.exec(insecables(children.slice(last)))?.[0] ?? "";
    const { html, joined } = formulaHtml(match[1], mark);
    if (joined) last += mark.length;
    // KaTeX échappe le texte et n'accepte aucune commande d'inclusion (trust: false).
    parts.push(<span key={`m${match.index}`} className="math-text" dangerouslySetInnerHTML={{ __html: html }} />);
  }
  if (last < children.length) parts.push(<Fragment key={`t${last}`}>{text()}</Fragment>);
  return <>{parts}</>;
}
