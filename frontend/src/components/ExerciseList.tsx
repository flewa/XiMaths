import Link from "next/link";

import type { ExerciseSummary, FeedItem } from "@/lib/api";
import { repere } from "@/lib/banques";
import { chapitreNomme } from "@/lib/signes";

import { Difficulty } from "./ExerciseMeta";
import { secondaryButtonClass } from "./Form";
import { MathText } from "./MathText";
import { PastilleChapitre, PastillesNiveaux, Signe } from "./Signe";

/** Solutions envoyées : un compteur, les solutions elles-mêmes restent privées. Rien quand il
 * n'y en a pas : « aucune solution » sur chaque ligne ferait croire le site vide. */
function solutionsLabel(count: number) {
  return count === 0 ? null : `${count} copie${count > 1 ? "s" : ""} envoyée${count > 1 ? "s" : ""}`;
}

type Tag = { label: string; className: string };

/** Ce qui distingue l'exercice : en vogue, ou tout juste publié. Les autres raisons du fil
 * (« à résoudre », « à découvrir ») restent internes : l'élève voit l'état de l'exercice,
 * pas la mécanique qui l'a choisi. */
function tagOf(exercise: ExerciseSummary | FeedItem, showNew: boolean): Tag | null {
  if ("reason" in exercise && exercise.reason === "tendance") return { label: "Tendance", className: "font-semibold text-ink-deep" };
  if (showNew && exercise.is_new) return { label: "Nouveau", className: "text-body" };
  return null;
}

/** Liste d'exercices : le signe du chapitre et le titre, à la même craie ; dessous, le chapitre et
 * les niveaux en pastilles, après le numéro officiel d'un exercice de concours. La difficulté se compare d'une ligne à l'autre à droite, en face du
 * titre sur ordinateur, en face des pastilles sur téléphone. Toute la ligne mène à l'exercice ; le
 * pseudo de l'auteur, à son profil. `showAuthor` à faux : la liste d'un seul auteur (sur son
 * profil). `showNew` à faux : la liste est déjà rangée par date, et « Nouveau » s'y répéterait à
 * chaque ligne. `within` : le chapitre dont c'est la page ; son signe est près du titre de la page,
 * les lignes ne le redisent pas. */
export function ExerciseList({
  exercises,
  showAuthor = true,
  showNew = true,
  within,
}: {
  exercises: (ExerciseSummary | FeedItem)[];
  showAuthor?: boolean;
  showNew?: boolean;
  within?: string;
}) {
  // Quand toute la liste a un corrigé, le redire à chaque ligne n'apprend rien.
  const mixed = exercises.some((exercise) => !exercise.has_correction);
  return (
    <ul className="divide-y divide-hairline border-b border-hairline">
      {exercises.map((exercise) => {
        const tag = tagOf(exercise, showNew);
        const chapitre = chapitreNomme(within ?? exercise.topics[0]);
        const topics = exercise.topics.filter((name) => name !== within);
        const author = showAuthor ? exercise.author_profile : null;
        const sent = solutionsLabel(exercise.submitted_solutions);
        const numero = repere(exercise);
        return (
          <li
            key={exercise.id}
            data-craie={chapitre ?? undefined}
            className={`ligne relative ${within ? "py-4" : "ligne-signee"}`}
          >
            {!within && (chapitre ? <Signe chapitre={chapitre} /> : <span className="signe" />)}
            {/* Le lien s'étend à toute la ligne (after:) ; le pseudo de l'auteur passe au-dessus. */}
            <Link
              href={`/exercices/${exercise.id}`}
              className="titre-ligne font-titre block text-pretty text-xl leading-snug text-ink-deep after:absolute after:inset-0 sm:pr-24"
            >
              <MathText>{exercise.title}</MathText>
            </Link>
            <p className={`flex flex-wrap items-center gap-x-2.5 gap-y-2 text-sm text-mute ${within ? "mt-2" : ""}`}>
              {numero && <span className="etiquette etiquette-banque">{numero}</span>}
              {topics.map((name) => (
                <PastilleChapitre key={name} chapitre={chapitreNomme(name)}>
                  {name}
                </PastilleChapitre>
              ))}
              <PastillesNiveaux levels={exercise.levels} />
              {tag && <span className={tag.className}>{tag.label}</span>}
              {mixed && exercise.has_correction && <span>Avec corrigé</span>}
              {sent && <span>{sent}</span>}
              {author && (
                <Link
                  href={`/membres/${encodeURIComponent(author.username)}`}
                  className="relative z-10 inline-flex min-h-6 items-center hover:text-accent-text hover:underline"
                >
                  par {author.username}
                </Link>
              )}
              <span className="max-sm:ml-auto sm:absolute sm:right-0 sm:top-6">
                <Difficulty value={exercise.difficulty} />
              </span>
            </p>
          </li>
        );
      })}
    </ul>
  );
}

/** Nombre d'exercices montrés d'abord, puis ajoutés à chaque « Voir plus ». */
export const PAGE_STEP = 30;

/** Valeur de ?voir= lue dans l'adresse : un multiple de PAGE_STEP, au moins PAGE_STEP. */
export function shownCount(value: string | undefined) {
  const n = Number.parseInt(value ?? "", 10);
  if (!Number.isFinite(n) || n <= PAGE_STEP) return PAGE_STEP;
  return Math.min(Math.ceil(n / PAGE_STEP) * PAGE_STEP, 2000);
}

/** Une liste longue montrée par tranches : les premiers exercices, puis un lien « Voir plus »
 * qui recharge la page avec la tranche suivante. Un lien, pas un bouton : les moteurs de
 * recherche le suivent et atteignent tous les exercices. Le défilement ne bouge pas. */
export function PagedExerciseList({
  exercises,
  shown,
  moreHref,
  showAuthor,
  showNew,
  within,
}: {
  exercises: (ExerciseSummary | FeedItem)[];
  shown: number;
  moreHref: (count: number) => string;
  showAuthor?: boolean;
  showNew?: boolean;
  within?: string;
}) {
  const rest = exercises.length - shown;
  return (
    <>
      <ExerciseList exercises={exercises.slice(0, shown)} showAuthor={showAuthor} showNew={showNew} within={within} />
      {rest > 0 && (
        <p className="mt-8 flex flex-wrap items-center gap-x-4 gap-y-2">
          <Link href={moreHref(shown + PAGE_STEP)} scroll={false} className={secondaryButtonClass}>
            Voir {Math.min(rest, PAGE_STEP)} exercice{Math.min(rest, PAGE_STEP) > 1 ? "s" : ""} de plus
          </Link>
          <span className="text-sm text-mute">
            {shown} sur {exercises.length}
          </span>
        </p>
      )}
    </>
  );
}
