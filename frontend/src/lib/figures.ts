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

/** Les beaux morceaux de chaque figure : position en %, puis agrandissement. Une tuile prise au
 * hasard tomberait souvent sur du vide, et deux tuiles du même chapitre se ressembleraient. */
const CROPS: Record<string, [x: number, y: number, zoom: number][]> = {
  accueil: [[70, 38, 1.5], [8, 50, 1.6], [30, 75, 1.5]],
  analyse: [[92, 50, 1.5], [72, 32, 1.6], [8, 50, 1.7], [28, 66, 1.6]],
  algebre: [[32, 36, 2], [24, 58, 2.4], [54, 14, 2.4], [52, 62, 1.7]],
  "algebre-lineaire": [[56, 30, 1.7], [12, 50, 2], [58, 70, 2.1], [76, 50, 1.6]],
  topologie: [[48, 45, 1.5], [58, 55, 2.3], [40, 42, 2.1]],
  probabilites: [[5, 50, 1.4], [30, 40, 1.5], [85, 30, 1.6]],
  arithmetique: [[26, 20, 1.9], [84, 34, 2.1], [58, 14, 2.2], [12, 50, 2]],
  geometrie: [[50, 50, 1.3], [50, 24, 1.9], [34, 50, 1.9]],
};

/** Le style qui cadre la figure `name` sur son morceau numéro `index`, remonté vers le haut de la
 * tuile puisque le titre occupe le bas. */
export function figureCrop(name: string, index = 0) {
  const crops = CROPS[name] ?? [[50, 50, 1]];
  const [x, y, zoom] = crops[index % crops.length];
  const point = `${x}% ${y}%`;
  return { objectPosition: point, transformOrigin: point, transform: `translateY(${Math.min(0, 38 - y)}%) scale(${zoom})` };
}

/** Le point fort de la figure, pour la cadrer quand l'écran est étroit. */
export function figureFocus(name: string) {
  const [x, y] = CROPS[name]?.[0] ?? [50, 50];
  return `${x}% ${y}%`;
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
