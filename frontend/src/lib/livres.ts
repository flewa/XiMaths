/** Des livres de référence, par chapitre et par notion : de quoi vérifier un énoncé ou aller plus
 * loin que le texte. Des ouvrages connus, présents dans la plupart des bibliothèques universitaires. */
export type Livre = { authors: string; title: string; publisher: string };

const GOURDON_ANALYSE = { authors: "Xavier Gourdon", title: "Les maths en tête : analyse", publisher: "Ellipses" };
const GOURDON_ALGEBRE = { authors: "Xavier Gourdon", title: "Les maths en tête : algèbre et probabilités", publisher: "Ellipses" };
const RUDIN = { authors: "Walter Rudin", title: "Analyse réelle et complexe", publisher: "Dunod" };
const BREZIS = { authors: "Haïm Brezis", title: "Analyse fonctionnelle : théorie et applications", publisher: "Dunod" };
const PERRIN = { authors: "Daniel Perrin", title: "Cours d'algèbre", publisher: "Ellipses" };
const GRIFONE = { authors: "Joseph Grifone", title: "Algèbre linéaire", publisher: "Cépaduès" };
const GARET = { authors: "Olivier Garet et Aline Kurtzmann", title: "De l'intégration aux probabilités", publisher: "Ellipses" };
const BARBE = { authors: "Philippe Barbe et Michel Ledoux", title: "Probabilité", publisher: "EDP Sciences" };
const QUEFFELEC = { authors: "Hervé Queffélec", title: "Topologie", publisher: "Dunod" };

const LIVRES: Record<string, Livre[]> = {
  analyse: [GOURDON_ANALYSE],
  algebre: [PERRIN, GOURDON_ALGEBRE],
  "algebre-lineaire": [GRIFONE, GOURDON_ALGEBRE],
  topologie: [QUEFFELEC, GOURDON_ANALYSE],
  probabilites: [BARBE, GARET],
  arithmetique: [
    PERRIN,
    { authors: "G. H. Hardy et E. M. Wright", title: "Introduction à la théorie des nombres", publisher: "Vuibert et Springer" },
  ],
  geometrie: [{ authors: "Michèle Audin", title: "Géométrie", publisher: "EDP Sciences" }],
  "integration-lebesgue": [RUDIN, GARET],
  "analyse-fonctionnelle": [BREZIS, RUDIN],
  "analyse-complexe": [RUDIN],
  "equations-differentielles": [
    { authors: "Jean-Pierre Demailly", title: "Analyse numérique et équations différentielles", publisher: "EDP Sciences" },
    GOURDON_ANALYSE,
  ],
};

/** Les livres d'une notion ; à défaut, ceux de son chapitre. */
export function livresOf(topic: string | null, chapter: string | null): Livre[] {
  return LIVRES[topic ?? ""] ?? LIVRES[chapter ?? ""] ?? [];
}
