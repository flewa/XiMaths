import { preload } from "react-dom";

// Les deux polices de presque toutes les formules, à la même adresse que dans la feuille de KaTeX.
const FORMULA_FONTS = [
  new URL("katex/dist/fonts/KaTeX_Main-Regular.woff2", import.meta.url),
  new URL("katex/dist/fonts/KaTeX_Math-Italic.woff2", import.meta.url),
];

/** Demande ces polices dès le début de la page : les formules ne changent plus de largeur une fois
 * affichées, et le texte ne bouge pas autour d'elles. */
export function preloadFormulaFonts() {
  for (const font of FORMULA_FONTS) preload(font.href, { as: "font", type: "font/woff2", crossOrigin: "anonymous" });
}
