// Filtres du catalogue : niveau, chapitre ou notion, difficulté. Ils s'appliquent à la liste
// reçue de l'API, ce qui donne aussi le nombre d'exercices derrière chaque choix.
import type { ExerciseSummary, Topic } from "./api";

export type CatalogFilter = {
  /** Code d'un niveau (?niveau=). */
  level?: string;
  /** Slug d'un chapitre ou d'une notion (?chapitre=). */
  topic?: string;
  /** De 1 à 5 (?difficulte=). */
  difficulty?: number;
};

/** Valeur de ?difficulte= lue dans l'adresse : de 1 à 5, sinon rien. */
export function readDifficulty(value: string | undefined) {
  const n = Number(value);
  return Number.isInteger(n) && n >= 1 && n <= 5 ? n : undefined;
}

/** Les exercices qui passent tous les filtres. Un chapitre inconnu n'en garde aucun. */
export function filterExercises<T extends ExerciseSummary>(exercises: T[], filter: CatalogFilter, topics: Topic[]): T[] {
  const name = filter.topic ? topics.find((topic) => topic.slug === filter.topic)?.name : undefined;
  return exercises.filter(
    (exercise) =>
      (!filter.level || exercise.levels.includes(filter.level) || exercise.primary_level === filter.level) &&
      (!filter.topic || (name !== undefined && (exercise.topics.includes(name) || exercise.notions.includes(name)))) &&
      (!filter.difficulty || exercise.difficulty === filter.difficulty),
  );
}

/** Combien d'exercices donnerait chaque choix d'un filtre, les autres filtres restant en place. */
export function facetCounts(exercises: ExerciseSummary[], filter: CatalogFilter, topics: Topic[]) {
  const count = (keys: string[]) => {
    const total = new Map<string, number>();
    for (const key of keys) total.set(key, (total.get(key) ?? 0) + 1);
    return total;
  };
  const without = (key: keyof CatalogFilter) => filterExercises(exercises, { ...filter, [key]: undefined }, topics);
  return {
    levels: count(without("level").flatMap((exercise) => [...new Set([exercise.primary_level, ...exercise.levels])])),
    /** Par nom, chapitres et notions ensemble. */
    topics: count(without("topic").flatMap((exercise) => [...exercise.topics, ...exercise.notions])),
    difficulties: count(without("difficulty").map((exercise) => String(exercise.difficulty))),
  };
}
