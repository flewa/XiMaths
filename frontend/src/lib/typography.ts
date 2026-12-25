/** Typographie française : une espace insécable avant « : ; ? ! » et à l'intérieur des guillemets.
 * Sans elle, un titre étroit commence une ligne par « : ». À l'affichage seulement : les titres
 * gardent leur espace ordinaire dans la base, les métadonnées et la recherche. */
export function insecables(text: string) {
  return text.replace(/ ([:;?!»])/g, "\u00a0$1").replace(/« /g, "«\u00a0");
}
