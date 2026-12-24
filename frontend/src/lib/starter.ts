import { type Me, type Progress, fetchExercise, fetchExercises, nullOnError } from "./api";
import { firstExercise } from "./home";

/** L'exercice proposé à qui n'a encore envoyé aucune copie, avec son énoncé ; null sinon. Le même
 * sur l'accueil et la progression. Secondaire : sans lui, la page s'affiche quand même. */
export async function starterExercise(me: Me, progress: Progress | null) {
  if (!progress || progress.summary.copies_sent > 0) return null;
  const level = me.declared_level;
  const candidates = await fetchExercises(level ?? undefined).catch(() => []);
  const choice = firstExercise(candidates, level, me.id);
  return choice && fetchExercise(String(choice.id)).catch(nullOnError);
}
