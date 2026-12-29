import type { ExerciseSummary } from "./api";

/** Banque publique d'exercices, reprise avec ses numéros officiels et sous sa licence. */
export type Banque = {
  /** Le nom court, celui des pastilles : « CCINP 41 ». */
  nom: string;
  titre: string;
  auteur: string;
  /** Le document d'origine. */
  source: string;
  /** La page du site qui en donne tous les énoncés, dans l'ordre (content/reviser/). */
  page: string;
};

export const BANQUES: Record<string, Banque> = {
  ccinp: {
    nom: "CCINP",
    titre: "Banque de l'oral CCINP",
    auteur: "Concours commun INP",
    source: "https://www.concours-commun-inp.fr/fr/epreuves/les-epreuves-orales.html",
    page: "/reviser/banque-ccinp-mp",
  },
};

type Origine = Pick<ExerciseSummary, "bank" | "bank_number">;

export function banqueDe(exercise: Origine): Banque | null {
  return BANQUES[exercise.bank] ?? null;
}

/** « CCINP 41 » : le nom sous lequel un candidat connaît l'exercice ; null hors d'une banque. */
export function repere(exercise: Origine) {
  const banque = banqueDe(exercise);
  return banque && `${banque.nom} ${exercise.bank_number}`;
}

/** Les énoncés de concours après tous les autres, l'ordre gardé de part et d'autre : dans une liste
 * de tous niveaux, des centaines d'exercices de MP publiés le même jour cacheraient le reste. */
export function concoursApres<T extends Pick<ExerciseSummary, "from_contest">>(exercises: T[]) {
  return [...exercises.filter((exercise) => !exercise.from_contest), ...exercises.filter((exercise) => exercise.from_contest)];
}
