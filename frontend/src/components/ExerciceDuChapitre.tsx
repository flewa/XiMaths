import Link from "@/components/Link";

import { fetchExercises } from "@/lib/api";
import { firstExercise } from "@/lib/home";

import { Difficulty } from "./ExerciseMeta";
import { MathText } from "./MathText";

/** Tout en haut d'une fiche, d'une démonstration ou d'un article : un exercice facile du chapitre.
 * On arrive ici d'un moteur de recherche, et la fin de la page est à six écrans de là. */
export async function ExerciceDuChapitre({ topic, slug }: { topic: string | null; slug: string }) {
  if (!topic) return null;
  // Secondaire : sans lui, la page s'affiche quand même. Deux textes d'un même chapitre n'ont pas
  // forcément le même.
  const exercises = await fetchExercises(undefined, "recent", topic).catch(() => []);
  const exercise = firstExercise(exercises, null, slug.length);
  if (!exercise) return null;
  return (
    <aside aria-label="Un exercice du chapitre" className="group print-hidden relative mt-8 max-w-[44rem] border-y border-hairline py-4">
      <p className="flex flex-wrap items-center justify-between gap-x-6 gap-y-1 text-sm text-body">
        Un exercice pour t&apos;entraîner
        <Difficulty value={exercise.difficulty} />
      </p>
      <Link
        href={`/exercices/${exercise.id}`}
        className="font-titre mt-1 block text-pretty text-xl leading-snug text-ink-deep after:absolute after:inset-0 group-hover:text-accent-text"
        data-umami-event="fiche-exercice"
        data-umami-event-fiche={slug}
      >
        <MathText>{exercise.title}</MathText>
      </Link>
    </aside>
  );
}
