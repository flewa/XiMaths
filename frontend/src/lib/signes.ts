import type { Topic } from "./api";
import { DESSINS_DES_NOTIONS } from "./figures-notions";

/** Le signe de chaque chapitre, en tracé dans un carré de 100 (l'intégrale en dépasse un peu, comme
 * d'une ligne de texte) : l'intégrale de l'analyse,
 * l'isomorphisme de l'algèbre, la somme directe de l'algèbre linéaire, le bord de la topologie, la
 * probabilité, la congruence de l'arithmétique, la perpendiculaire de la géométrie. Des tracés, et
 * non du texte : ils s'affichent d'emblée, sans attendre une police. Tirés des polices de KaTeX
 * (licence MIT), ramenés à la même présence. Leurs couleurs : [data-craie], dans globals.css. */
export const SIGNES = {
  analyse: "M31.7 104.4Q31.7 106.7 28.8 107.5Q28.9 107.7 29.2 107.8Q30.2 108.9 31.6 108.9Q32.3 109 33.1 108.3Q35.9 105.5 38.8 91.7Q40.4 84.6 42.7 71Q47.7 41.9 55 12.4Q56.2 7.8 56.9 5.5Q57.5 3.3 58.8 -0.4Q60 -4 61.4 -6.3Q62.8 -8.5 64.5 -9.7Q66.3 -11 68 -11Q70.8 -11 72.5 -9.2Q74.2 -7.4 74.4 -4.7Q74.4 -3.1 73.6 -2.2Q72.8 -1.3 71.3 -1.3Q70 -1.3 69.1 -2.2Q68.3 -3 68.3 -4.4Q68.3 -6.7 71.2 -7.5L71 -7.7Q70.8 -7.9 70.6 -8.1Q70.3 -8.3 70.1 -8.4Q69.3 -9 68.3 -9Q68 -9 67.9 -8.9Q66.2 -8.4 64.4 -3.4Q62.5 1.5 60.3 12.7Q58.7 20.7 57.3 29.2Q52.1 59.3 45 87.6Q43.3 94.5 42.1 98.2Q40 104.4 37.6 107.5Q35.1 111 31.6 111Q29.2 111 27.4 109.1Q25.7 107.3 25.6 104.6Q25.6 103.1 26.4 102.2Q27.2 101.3 28.7 101.3Q30 101.3 30.9 102.2Q31.7 103 31.7 104.4Z",
  algebre: "M85.4 18.5Q87 18.5 87 22.2Q87 24.2 86.6 26.4Q85.7 32 82.7 36.4Q79.8 40.7 75.7 42.7Q72.4 44.4 69.2 44.4H68.4Q65.3 44.4 62.8 43.5Q57.7 41.7 49.3 34.3Q43.3 29.1 40.6 27.5Q36 24.8 31.6 24.8Q26.6 24.8 22.9 27.6Q19.2 30.5 17.4 34.7Q16.4 37.5 16.1 41.1Q15.9 44.5 14.6 44.5Q13 44.5 13 40.8Q13 39.6 13.1 38.9Q14 30.6 18.3 25.2Q22.7 19.8 29.2 18.8Q30.3 18.5 31.5 18.5Q33.6 18.5 35 18.9Q37.9 19.5 40.8 21.2Q43.8 22.9 45.6 24.3Q47.4 25.8 50.7 28.8Q56.7 34 59.4 35.5Q64 38.3 68.4 38.3Q73.2 38.3 77 35.5Q80 33.4 82 29.6Q83.9 25.8 83.9 21.8Q83.9 20.4 84.4 19.5Q84.9 18.5 85.4 18.5ZM13.1 57.7Q13.1 56.3 14.7 55.5H85.3Q87 56.4 87 57.7Q87 58.9 85.4 59.8L50.2 59.9H14.9Q13.1 59.4 13.1 57.7ZM13.1 79.2Q13.1 77.6 14.9 77H85.4Q85.6 77.1 85.9 77.4Q86.3 77.7 86.5 77.8Q86.7 78 86.8 78.4Q87 78.8 87 79.2Q87 80.6 85.3 81.5H14.7Q13.1 80.7 13.1 79.2Z",
  "algebre-lineaire": "M23.6 23.9Q35 13 49.4 13Q65.1 13 76.3 23.9Q87 35.3 87 50Q87 52.4 86.8 54Q85.4 65.6 78.4 73.8Q71.4 82.1 61 85.3Q55.7 87 50.1 87Q41.1 87 33.1 83Q25.1 78.9 19.7 71.4Q14.3 63.9 13.1 54Q13 53.2 13 50Q13 46.8 13.1 46Q14.8 33.1 23.6 23.9ZM47.8 47.8V17.6H47.2Q42.7 17.8 37.8 19.8Q29.3 23.1 23.8 30.5Q18.3 37.9 17.4 46.9V47.8ZM82.4 46.9Q81.2 35.1 73.2 27.2Q65.2 19.2 54.2 17.8Q52.7 17.6 52.6 17.6H52.2V47.8H82.4ZM47.8 82.4V52.2H17.4V53.1Q18.7 64.9 26.7 72.8Q34.7 80.8 45.7 82.2Q47.2 82.4 47.4 82.4ZM82.4 53.1V52.2H52.2V82.4H52.6Q52.7 82.4 54.2 82.2Q65.2 80.8 73.2 72.8Q81.2 64.9 82.4 53.1Z",
  topologie: "M39.8 33.8Q37.9 33.8 36.6 32.7Q35.3 31.7 35.3 29.9Q35.3 28.9 35.7 27.6Q37.2 22.1 40.9 18.5Q44.6 14.8 49.7 13.5Q52.2 13 52.9 13H54.1Q57.4 13 58 13.1Q66.4 14.6 71.3 21.6Q76.3 28.6 76.3 38.9Q76.3 44.8 74.1 53.1Q68.9 71.2 59.8 79.5Q51.7 87 41.9 87Q36.5 87 33 85.1Q29.5 83.3 26.8 79.2Q24.6 76 23.9 72.4Q23.7 71.5 23.7 68.8Q23.7 65.6 24.3 63.2Q26.6 52.9 34.1 46Q41 39.8 47.6 38.5Q49.5 38.1 51.8 38.1Q54.8 38.1 56.8 38.8Q63.5 41.1 65.2 47.9L65.5 46.8Q67.5 38.5 67.5 33.1Q67.5 21.5 59.5 18Q56.8 16.9 54 16.9Q50.2 16.9 47 18.7Q43.8 20.5 41.9 23.3Q46 24 46 27.4Q46 30.1 44.1 31.9Q42.3 33.8 39.8 33.8ZM62.7 54.1Q62.7 43.5 54.5 41.9Q54 41.8 52.9 41.8Q48.1 41.8 44.4 44.2Q40.8 46.6 38.8 50.5Q36.7 53.9 34.5 62.6Q32.7 69.8 32.7 73.1Q32.7 82.7 42.8 82.7Q44 82.7 44.6 82.6Q52.3 81.3 57 73.5Q58.9 70.2 60.8 64.1Q62.7 58.4 62.7 54.1Z",
  probabilites: "M20.5 14.2Q20.8 14 38.1 14Q55.8 14 56.8 14.1Q67.6 14.7 74.1 19.5Q80.6 24.3 80.6 33.8Q80.6 40.8 75.9 45.7Q71.5 50.2 65.4 51.9Q59.3 53.7 49.7 53.7L45.2 53.6V65.9Q45.2 78.5 45.3 79Q45.5 81 46.5 81.5Q47.5 82.1 50.9 82.3Q53 82.3 53.2 82.4Q54.6 82.4 54.6 84.1Q54.6 85.6 53.4 85.9Q53.2 86 37 86Q24.3 86 22.4 85.9Q20.4 85.9 20 85.5Q19.4 85.1 19.4 84.2Q19.4 82.7 20.6 82.4H21.5Q22.2 82.3 22.8 82.3Q26 82.1 26.9 81.6Q27.8 81.1 28 79Q28 78.9 28 77.1Q28 75.4 28 72.5Q28 69.7 28 66.2Q28.1 62.8 28.1 58.4Q28.1 54 28.1 50.1Q28.1 46.1 28.1 41.7Q28.1 37.3 28 33.9Q28 30.4 28 27.5Q28 24.6 28 22.9Q28 21.1 28 21Q27.8 18.9 26.9 18.4Q26 17.9 22.8 17.7Q22.2 17.7 21.5 17.7L20.6 17.6Q19.4 17.3 19.4 15.9Q19.4 14.7 20.5 14.2ZM42.4 82.2Q42.3 82 42.2 81.6Q42.1 81.3 42 81.1Q42 81 41.9 80.6Q41.7 80.3 41.7 80Q41.7 79.7 41.7 79.3Q41.6 78.9 41.6 78.3Q41.6 77.7 41.6 77Q41.5 76.2 41.5 75.1Q41.5 74 41.5 72.8Q41.5 71.6 41.5 69.8V49.7Q41.5 21 41.6 20.4Q42.2 18.7 42.9 17.7H36.9Q30.9 17.7 30.9 17.9Q31.3 18.8 31.6 20Q31.8 21.3 31.8 50.1Q31.8 78.7 31.6 80Q31.3 81.2 30.9 82.1Q30.9 82.3 36.6 82.3Q42.4 82.3 42.4 82.2ZM61.6 24.6Q60.7 20.9 58.4 19.3Q56 17.7 51.6 17.7Q46.6 17.7 45.3 20.9L45.2 35.4V49.9H49.3Q54.5 49.8 56.1 49.2Q59.8 47.8 61.2 44Q62.6 40.1 62.6 33.6Q62.6 28.2 61.6 24.6ZM64.3 18.9Q63.3 18.7 63.2 18.6Q63 18.6 63.1 18.8Q66.2 23.9 66.2 33.4Q66.2 43.9 62.6 48.9L62.9 48.8Q63.4 48.8 64.8 48.3Q75 44.8 76.8 36.6Q76.9 36 76.9 34Q76.9 28.5 74.3 25Q71.3 20.8 64.3 18.9Z",
  arithmetique: "M13 28.4Q13 27 14.6 26.2H85.3Q87 27.1 87 28.4Q87 29.9 85.2 30.7H14.8Q13 30.1 13 28.4ZM14.6 47.8H85.3Q87 48.7 87 50Q87 51.3 85.3 52.2H14.6Q13 51.4 13 50Q13 48.6 14.6 47.8ZM13 71.6Q13 69.9 14.8 69.3H85.2Q87 70.1 87 71.6Q87 72.9 85.3 73.8H14.6Q13 73 13 71.6Z",
  geometrie: "M83.4 85H16.7Q15 84.1 15 82.9Q15 81.8 16.7 80.8H47.9V16.7Q49 15 50.2 15Q51.4 15.1 52.1 16.6V80.8H83.4Q85 81.6 85 82.9Q85 84.2 83.4 85Z",
} as const;

export type Chapitre = keyof typeof SIGNES;

function known(slug: string | null | undefined): Chapitre | null {
  return slug && slug in SIGNES ? (slug as Chapitre) : null;
}

/** Le chapitre d'après son nom, tel que l'API le donne : « Algèbre linéaire » → algebre-lineaire. */
export function chapitreNomme(name: string | undefined): Chapitre | null {
  return known(name?.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase().replaceAll(" ", "-"));
}

/** Le chapitre d'un chapitre ou d'une notion, d'après son slug. */
export function chapitreDe(topics: Topic[], slug: string | null | undefined): Chapitre | null {
  return known(topics.find((topic) => topic.slug === slug)?.parent) ?? known(slug);
}

/** Le chapitre d'un exercice dont les chapitres et les notions sont mêlés : le premier qui en a un. */
export function chapitreParmi(topics: Topic[], names: string[]): Chapitre | null {
  const slugs = names.map((name) => topics.find((topic) => topic.name === name)?.slug);
  return slugs.map((slug) => chapitreDe(topics, slug)).find(Boolean) ?? null;
}

/** Le chapitre d'un dessin (lib/figures.ts) : ceux des notions disent le leur, et l'analyse en a
 * quatre de plus. La surface de l'accueil n'est d'aucun chapitre et garde son corail. */
export function chapitreDuDessin(name: string): Chapitre | null {
  if (name in DESSINS_DES_NOTIONS) return DESSINS_DES_NOTIONS[name].chapitre;
  return ["suites", "fonctions", "series", "integrales"].includes(name) ? "analyse" : known(name);
}
