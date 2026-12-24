import { fetchExercise, nullOnError } from "./api";

/** Pourquoi on demande de se connecter, selon la page d'où l'on vient ; null quand il n'y a rien à
 * expliquer. Le titre d'un exercice peut contenir des formules entre $…$. */
export async function signInReason(next: string) {
  const exercise = /^\/exercices\/(\d+)/.exec(next);
  if (exercise) {
    const found = await fetchExercise(exercise[1]).catch(nullOnError);
    return found && `Pour envoyer ta copie sur « ${found.title} ».`;
  }
  if (next.startsWith("/defi")) return "Pour relever le défi du jour.";
  return null;
}
