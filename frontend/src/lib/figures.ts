import type { Topic } from "./api";

export type Figure = { src: string; width: number; height: number; caption: string };

/** Les figures calculées par scripts/figures.py, une par chapitre, et leur légende (les
 * formules entre $…$). Les légendes disent ce que l'image montre : les garder d'accord avec le script. */
const FIGURES: Record<string, Omit<Figure, "src">> = {
  accueil: {
    width: 2200,
    height: 1900,
    caption: "Attracteur de Clifford : 126 millions d'itérés de $(x, y) \\mapsto (\\sin ay + c \\cos ax,\\ \\sin bx + d \\cos by)$",
  },
  analyse: {
    width: 2200,
    height: 1500,
    caption: "Les trajectoires d'un pendule amorti, ${x'' = -\\sin x - x'/10}$, dans le plan $(x, x')$",
  },
  algebre: {
    width: 2000,
    height: 1600,
    caption: "Les racines complexes des polynômes de degré 16 dont tous les coefficients valent $1$ ou $-1$",
  },
  "algebre-lineaire": {
    width: 2200,
    height: 1700,
    caption: "Les valeurs propres d'une matrice $7 \\times 7$ quand deux de ses coefficients parcourent un cercle",
  },
  topologie: {
    width: 2200,
    height: 1900,
    caption: "La fibration de Hopf : des cercles deux à deux enlacés, projetés de la sphère $S^3$",
  },
  probabilites: {
    width: 2200,
    height: 1500,
    caption: "260 marches aléatoires de 900 pas, parties du même point",
  },
  arithmetique: {
    width: 1600,
    height: 1600,
    caption: "La table de 8 modulo 900 : chaque point $k$ du cercle est relié à $8k$",
  },
  geometrie: {
    width: 2200,
    height: 1700,
    caption: "Les normales à une ellipse, et la courbe qu'elles enveloppent",
  },
};

export function figureOf(name: string): Figure | null {
  const figure = FIGURES[name];
  return figure ? { src: `/figures/${name}.webp`, ...figure } : null;
}

/** Le chapitre dont une page prend la figure : le chapitre lui-même, ou celui de sa notion. */
export function figureChapter(topics: Topic[], names: string[]): string | null {
  for (const name of names) {
    const topic = topics.find((item) => item.name === name || item.slug === name);
    const chapter = topic?.parent ?? topic?.slug;
    if (chapter && chapter in FIGURES) return chapter;
  }
  return null;
}
