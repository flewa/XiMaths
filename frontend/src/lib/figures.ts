import type { Topic } from "./api";
import { DESSINS_DES_NOTIONS } from "./figures-notions";

/** `craie` : la même image sans son corail, sous le corail qui se trace (voir lib/traces.ts). */
export type Figure = { src: string; craie: string; width: number; height: number; caption: string };

/** Les figures calculées par scripts/figures.py, une par chapitre et quatre de plus pour l'analyse, et
 * leur légende (les formules entre $…$) ; puis celles des notions (lib/figures-notions.ts). Les légendes
 * disent ce que l'image montre : les garder d'accord avec le script.
 * `fichier` : le nom des images si ce n'est pas celui du chapitre. Un nouveau dessin prend un nouveau
 * nom : sous l'ancien, les navigateurs garderaient l'ancienne image quelques heures. */
const FIGURES: Record<string, Omit<Figure, "src" | "craie"> & { fichier?: string }> = {
  ...DESSINS_DES_NOTIONS,
  accueil: {
    width: 2200,
    height: 1900,
    caption: "La surface de Clebsch, de degré 3. En corail, ses 27 droites.",
  },
  analyse: {
    width: 2200,
    height: 1500,
    caption: "Les trajectoires d'un pendule amorti, ${x'' = -\\sin x - x'/10}$, dans le plan $(x, x')$. En corail, l'une d'elles.",
  },
  algebre: {
    width: 2000,
    height: 1600,
    caption: "Les racines complexes des polynômes de degré 13 dont tous les coefficients valent $1$ ou $-1$. En corail, celles d'un seul.",
  },
  "algebre-lineaire": {
    width: 2200,
    height: 1700,
    caption: "Les valeurs propres d'une matrice $7 \\times 7$ quand deux de ses coefficients parcourent un cercle. En corail, quand un seul des deux tourne.",
  },
  topologie: {
    width: 2200,
    height: 1900,
    caption: "La fibration de Hopf : des cercles deux à deux enlacés, projetés de la sphère $S^3$. En corail, deux d'entre eux.",
  },
  probabilites: {
    fichier: "cloche",
    width: 2200,
    height: 1400,
    caption: "La densité de la loi normale dans le plan, gravée par ses coupes. En corail, celle qui passe par le sommet : la courbe en cloche.",
  },
  arithmetique: {
    width: 1600,
    height: 1600,
    caption: "La table de 8 modulo 900 : chaque point $k$ du cercle est relié à $8k$. En corail, la suite $1, 8, 64, 512\\ldots$",
  },
  geometrie: {
    width: 2200,
    height: 1700,
    caption: "Les normales à une ellipse et, en corail, la courbe qu'elles enveloppent.",
  },
  suites: {
    width: 2200,
    height: 1500,
    caption: "Les valeurs que prend à la longue la suite $u_{n+1} = r u_n(1 - u_n)$, pour $r$ de $2{,}8$ à $4$. En corail, son point fixe $1 - 1/r$.",
  },
  fonctions: {
    width: 2200,
    height: 1500,
    caption: "Les polynômes de Taylor du sinus en $0$, jusqu'au degré $61$. En corail, le sinus.",
  },
  series: {
    width: 2200,
    height: 1500,
    caption: "Les sommes partielles de la série de Fourier d'un créneau, l'une derrière l'autre. En corail, la première.",
  },
  integrales: {
    width: 2200,
    height: 1700,
    caption: "La courbe $t \\mapsto \\left(\\int_0^t \\cos u^2\\,du, \\int_0^t \\sin u^2\\,du\\right)$, en corail, et ses cercles osculateurs.",
  },
};

/** Le nom de chaque dessin, pour le choisir en bannière de son profil. */
export const FIGURE_NAMES: Record<string, string> = {
  accueil: "Surface de Clebsch",
  analyse: "Pendule amorti",
  algebre: "Racines de polynômes",
  "algebre-lineaire": "Valeurs propres",
  topologie: "Fibration de Hopf",
  probabilites: "Loi normale",
  arithmetique: "Table de 8",
  geometrie: "Développée d'une ellipse",
  suites: "Suite logistique",
  fonctions: "Polynômes de Taylor",
  series: "Série de Fourier",
  integrales: "Spirale d'Euler",
};

/** Les notions dont le dessin de chapitre parle déjà ; toutes les autres ont le leur. */
const NOTIONS: Record<string, string> = {
  "equations-differentielles": "analyse",
  "suites-numeriques": "suites",
  "developpements-limites": "fonctions",
  "series-de-fourier": "series",
  "calcul-integral": "integrales",
  polynomes: "algebre",
  reduction: "algebre-lineaire",
  "espaces-metriques": "topologie",
  "variables-a-densite": "probabilites",
  congruences: "arithmetique",
  "courbes-coniques": "geometrie",
};

export function figureOf(name: string): Figure | null {
  if (!(name in FIGURES)) return null;
  const { fichier = name, width, height, caption } = FIGURES[name];
  return { src: `/planches/${fichier}.webp`, craie: `/planches/${fichier}-craie.webp`, width, height, caption };
}

/** Les beaux morceaux de chaque figure : position en %, puis agrandissement. Une tuile prise au
 * hasard tomberait souvent sur du vide, et deux tuiles du même chapitre se ressembleraient. */
const CROPS: Record<string, [x: number, y: number, zoom: number][]> = {
  accueil: [[70, 38, 1.5], [8, 50, 1.6], [30, 75, 1.5]],
  analyse: [[94, 50, 1.4], [6, 50, 1.4], [62, 94, 1.3], [18, 8, 1.3]],
  algebre: [[74, 26, 1.9], [24, 70, 2.3], [50, 12, 2.3], [84, 62, 1.8]],
  "algebre-lineaire": [[56, 30, 1.7], [12, 50, 2], [58, 70, 2.1], [76, 50, 1.6]],
  topologie: [[48, 45, 1.5], [58, 55, 2.3], [40, 42, 2.1]],
  probabilites: [[50, 55, 1.15], [70, 50, 1.7], [28, 62, 1.8]],
  arithmetique: [[26, 20, 1.9], [84, 34, 2.1], [58, 14, 2.2], [12, 50, 2]],
  geometrie: [[50, 50, 1.3], [50, 24, 1.9], [34, 50, 1.9]],
  suites: [[72, 40, 1.4], [58, 18, 2], [92, 30, 1.8]],
  fonctions: [[50, 48, 1.3], [24, 50, 1.6], [80, 50, 1.6]],
  series: [[60, 62, 1.25], [22, 80, 1.9], [82, 40, 1.8]],
  integrales: [[74, 24, 1.7], [50, 50, 1.4], [26, 78, 1.8]],
};

function cropsOf(name: string) {
  return CROPS[name] ?? DESSINS_DES_NOTIONS[name]?.crops ?? [[50, 50, 1]];
}

/** Le style qui cadre la figure `name` sur son morceau numéro `index`. */
export function figureCrop(name: string, index = 0) {
  const crops = cropsOf(name);
  const [x, y, zoom] = crops[index % crops.length];
  const point = `${x}% ${y}%`;
  return { objectPosition: point, transformOrigin: point, transform: `scale(${zoom})` };
}

/** Où cadrer la figure en grand, à droite du titre : ce qui compte reste entier. */
const LARGE: Record<string, string> = {
  accueil: "50% 50%",
  analyse: "94% 50%",
  algebre: "14% 50%",
  "algebre-lineaire": "72% 50%",
  topologie: "46% 45%",
  probabilites: "50% 56%",
  arithmetique: "50% 0%",
  geometrie: "50% 50%",
  suites: "50% 40%",
  fonctions: "50% 50%",
  series: "50% 70%",
  integrales: "50% 6%",
};

export function figureLarge(name: string) {
  return LARGE[name] ?? DESSINS_DES_NOTIONS[name]?.large ?? "50% 50%";
}

/** Le point fort de la figure, pour la cadrer dans une vignette étroite. */
export function figureFocus(name: string) {
  const [x, y] = cropsOf(name)[0];
  return `${x}% ${y}%`;
}

/** La figure d'une page, d'après ses chapitres et ses notions (noms ou slugs) : celle d'une de ses
 * notions s'il y en a une, sinon celle de son chapitre. */
export function figureFor(topics: Topic[], names: string[]): string | null {
  const found = names.flatMap((name) => topics.find((item) => item.name === name || item.slug === name) ?? []);
  const notion = found.map(({ slug }) => (slug in DESSINS_DES_NOTIONS ? slug : NOTIONS[slug])).find(Boolean);
  if (notion) return notion;
  const chapters = found.map((topic) => topic.parent ?? topic.slug);
  return chapters.find((chapter) => chapter in FIGURES) ?? null;
}

/** Où cadrer une figure sur toute la largeur d'un profil : très basse, elle perdrait le sommet de la
 * cloche. */
export function bannerFocus(name: string) {
  return name === "probabilites" ? "50% 30%" : figureFocus(name);
}

/** La bannière d'un profil : le dessin choisi, sinon celui d'un chapitre favori, sinon un dessin
 * tiré du pseudo, toujours le même. */
export function bannerOf(chosen: string, topics: Topic[], favorites: string[], username: string): string {
  if (chosen in FIGURES) return chosen;
  const names = Object.keys(FIGURE_NAMES);
  const seed = [...username.toLowerCase()].reduce((sum, letter) => sum + letter.charCodeAt(0), 0);
  return figureFor(topics, favorites) ?? names[seed % names.length];
}
