import { preload } from "react-dom";

// Les deux polices de presque toutes les formules, à la même adresse que dans la feuille de KaTeX.
const FORMULA_FONTS = [
  new URL("katex/dist/fonts/KaTeX_Main-Regular.woff2", import.meta.url),
  new URL("katex/dist/fonts/KaTeX_Math-Italic.woff2", import.meta.url),
];

// Celles d'un texte de maths : les ensembles (ℝ, ℕ…), puis les grandes parenthèses, sommes et
// intégrales. Une page sans formule n'en a pas besoin.
const SET_FONT = new URL("katex/dist/fonts/KaTeX_AMS-Regular.woff2", import.meta.url);
const TALL_FONTS = [
  new URL("katex/dist/fonts/KaTeX_Size1-Regular.woff2", import.meta.url),
  new URL("katex/dist/fonts/KaTeX_Size2-Regular.woff2", import.meta.url),
  new URL("katex/dist/fonts/KaTeX_Size4-Regular.woff2", import.meta.url),
];

const ask = (font: URL) => preload(font.href, { as: "font", type: "font/woff2", crossOrigin: "anonymous" });

/** Demande ces polices dès le début de la page : les formules ne changent plus de largeur une fois
 * affichées, et le texte ne bouge pas autour d'elles. */
export function preloadFormulaFonts() {
  FORMULA_FONTS.forEach(ask);
}

/** Les mêmes, plus celles que ce texte emploie, d'après le code de ses formules. */
export function preloadTextFonts(text: string) {
  if (/\\(?:[RNZQCKF]\b|mathbb|leqslant|geqslant|square)/.test(text)) ask(SET_FONT);
  if (/\\(?:sum|int|prod|left|big|Big|d?frac|sqrt|lim|sup)/.test(text)) TALL_FONTS.forEach(ask);
}
