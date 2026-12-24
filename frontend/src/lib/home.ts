import type { CourseNoteSummary, DailyChallenge, ExerciseSort, ExerciseSummary, Skill } from "./api";

/** Chapitre où proposer le prochain exercice : celui où le membre a le plus résolu
 * (on continue sur sa lancée), puis le mieux maîtrisé ; null s'il n'y a rien à proposer. */
export function nextSkill(skills: Skill[]): Skill | null {
  const candidates = skills.filter((skill) => skill.next !== null);
  if (candidates.length === 0) return null;
  return candidates.reduce((best, skill) =>
    skill.solved > best.solved || (skill.solved === best.solved && skill.mastery > best.mastery) ? skill : best,
  );
}

/** Part allumée du dessin d'un chapitre, en % : la maîtrise (sur 5), avec un minimum dès le premier
 * exercice résolu pour qu'il se voie. */
export function litPart(skill: Pick<Skill, "mastery" | "solved">) {
  if (skill.solved === 0) return 0;
  return Math.round(Math.min(100, 14 + (skill.mastery / 5) * 86));
}

/** L'exercice proposé pour une première copie : le plus facile du niveau, d'abord parmi ceux que
 * personne n'a résolus, et écrits pour ce niveau. `seed` (l'identifiant du membre) répartit les
 * nouveaux venus sur plusieurs exercices ; le même membre revoit toujours le même. */
export function firstExercise<T extends ExerciseSummary>(exercises: T[], level: string | null, seed: number): T | null {
  const rank = (exercise: T) =>
    exercise.difficulty * 4 +
    (exercise.submitted_solutions > 0 ? 2 : 0) +
    (level && exercise.primary_level !== level ? 1 : 0);
  if (exercises.length === 0) return null;
  const best = Math.min(...exercises.map(rank));
  const candidates = exercises.filter((exercise) => rank(exercise) === best).sort((a, b) => a.id - b.id);
  return candidates[seed % candidates.length];
}

/** Où en est le membre du défi du jour. */
export type ChallengeState = "a-faire" | "en-cours" | "fait";

/** Le défi du jour à montrer sur l'accueil, quel que soit son état : celui du niveau déclaré,
 * ou le premier ouvert si le membre n'a pas déclaré de niveau. */
export function todayChallenge(
  challenges: DailyChallenge[],
  level: string | null,
): { challenge: DailyChallenge; state: ChallengeState } | null {
  const mine = level
    ? challenges.find((challenge) => challenge.group_levels.includes(level))
    : challenges[0];
  if (!mine) return null;
  const status = mine.attempt?.status;
  const state: ChallengeState = !mine.attempt
    ? "a-faire"
    : status === "en_cours" || status === "en_pause"
      ? "en-cours"
      : "fait";
  return { challenge: mine, state };
}

/** Valeur de ?niveau= pour le fil de tous les niveaux. */
export const ALL_LEVELS = "tous";

/** Vues des exercices de l'accueil (?vue=) ; la première, le fil, est celle par défaut. */
export const HOME_VIEWS: { value: string; label: string; sort: ExerciseSort | null; intro: string }[] = [
  {
    value: "pour-toi",
    label: "Pour toi",
    sort: null,
    intro: "Ceux dont on parle, ceux qui attendent leur première copie, et quelques-uns tirés au hasard.",
  },
  {
    value: "sans-solution",
    label: "Sans solution",
    sort: "unsolved",
    intro: "Personne n'y a encore envoyé de copie. La première validée rapporte le badge Pionnier.",
  },
  {
    value: "tendance",
    label: "Tendance",
    sort: "trending",
    intro: "Ceux qui ont reçu le plus de copies et de votes ces dernières semaines.",
  },
  { value: "nouveaux", label: "Nouveaux", sort: "recent", intro: "Les derniers publiés." },
];

export function homeView(value: string | undefined) {
  return HOME_VIEWS.find((view) => view.value === value) ?? HOME_VIEWS[0];
}

/** Adresse de l'accueil pour une vue et un niveau (?niveau= tel quel : un code, « tous », ou rien). */
export function homeHref(view: string, niveau: string | undefined) {
  const query = new URLSearchParams();
  if (niveau) query.set("niveau", niveau);
  if (view !== HOME_VIEWS[0].value) query.set("vue", view);
  const search = query.toString();
  return search ? `/?${search}` : "/";
}

/** Rappels de cours à proposer : publiés, d'abord ceux des chapitres et notions du fil,
 * puis ceux du cycle du niveau déclaré (1re année : sup, 2e : spé, 3e : licence). */
export function suggestedNotes(
  notes: CourseNoteSummary[],
  { year, topics }: { year: number | null; topics: string[] },
  count = 3,
) {
  const cycle = year === 1 ? "sup" : year === 2 ? "spe" : year === 3 ? "lic" : null;
  const rank = (note: CourseNoteSummary) =>
    (note.topic_name && topics.includes(note.topic_name) ? 0 : 2) + (cycle && note.cycle !== cycle ? 1 : 0);
  return notes
    .filter((note) => note.published)
    .map((note, index) => ({ note, index }))
    .sort((a, b) => rank(a.note) - rank(b.note) || a.index - b.index)
    .slice(0, count)
    .map(({ note }) => note);
}

const DAY_FORMAT = new Intl.DateTimeFormat("fr-FR", {
  weekday: "long",
  day: "numeric",
  month: "long",
  timeZone: "Europe/Paris",
});

/** « Dimanche 8 novembre », à l'heure de Paris. */
export function dayLabel(date: Date) {
  const label = DAY_FORMAT.format(date);
  return label.charAt(0).toUpperCase() + label.slice(1);
}
