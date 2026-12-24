import Link from "next/link";

import type { ExerciseSummary, FeedItem } from "@/lib/api";

import { Difficulty } from "./ExerciseMeta";
import { secondaryButtonClass } from "./Form";
import { MathText } from "./MathText";

/** Solutions envoyées : un compteur, les solutions elles-mêmes restent privées. Rien quand il
 * n'y en a pas : « aucune solution » sur chaque ligne ferait croire le site vide. */
function solutionsLabel(count: number) {
  return count === 0 ? null : `${count} copie${count > 1 ? "s" : ""} envoyée${count > 1 ? "s" : ""}`;
}

type Tag = { label: string; className: string };

/** Ce qui distingue l'exercice : en vogue, ou tout juste publié. Les autres raisons du fil
 * (« à résoudre », « à découvrir ») restent internes : l'élève voit l'état de l'exercice,
 * pas la mécanique qui l'a choisi. */
function tagOf(exercise: ExerciseSummary | FeedItem): Tag | null {
  if ("reason" in exercise && exercise.reason === "tendance") return { label: "Tendance", className: "text-accent-text" };
  if (exercise.is_new) return { label: "Nouveau", className: "text-success" };
  return null;
}

// Les premiers niveaux, puis « +n » : un exercice de 1re année en compte jusqu'à huit.
const SHOWN_LEVELS = 3;

/** Liste d'exercices : le titre en grand, puis dans des
 * colonnes fixes le chapitre, les niveaux et la difficulté, qu'on compare d'un regard. Dans une
 * colonne étroite ou sur téléphone, les mêmes informations suivent le titre. Toute la ligne
 * mène à l'exercice ; le pseudo de l'auteur, à son profil. `showAuthor` à faux : la liste d'un
 * seul auteur (sur son profil). */
export function ExerciseList({
  exercises,
  showAuthor = true,
}: {
  exercises: (ExerciseSummary | FeedItem)[];
  showAuthor?: boolean;
}) {
  const columns = "@2xl:grid @2xl:grid-cols-[minmax(0,1fr)_9.5rem_8rem_3.75rem] @2xl:items-baseline @2xl:gap-x-5";
  return (
    <div className="@container">
      <ul className="divide-y divide-hairline border-b border-hairline">
        {exercises.map((exercise) => {
          const tag = tagOf(exercise);
          const more = exercise.levels.length - SHOWN_LEVELS;
          const author = showAuthor ? exercise.author_profile : null;
          const sent = solutionsLabel(exercise.submitted_solutions);
          return (
            <li key={exercise.id} className={`group relative py-5 ${columns}`}>
              <div className="min-w-0">
                {/* Le lien s'étend à toute la ligne (after:) ; le pseudo de l'auteur passe au-dessus. */}
                <Link
                  href={`/exercices/${exercise.id}`}
                  className="font-titre text-[1.45rem] leading-snug after:absolute after:inset-0 group-hover:!text-accent-text"
                >
                  <MathText>{exercise.title}</MathText>
                </Link>
                {(author || tag || sent) && (
                  <p className="mt-1 flex flex-wrap items-center gap-x-3 text-sm text-mute @max-2xl:hidden">
                    <Provenance author={author} tag={tag} sent={sent} />
                  </p>
                )}
              </div>
              <span className="sr-only">Niveaux : {exercise.levels.join(", ")}.</span>
              <p className="text-base text-body @max-2xl:hidden">{exercise.topics.join(", ")}</p>
              <p aria-hidden="true" title={exercise.levels.join(", ")} className="text-base text-body @max-2xl:hidden">
                {exercise.levels.slice(0, SHOWN_LEVELS).join(", ")}
                {more > 0 && <span className="text-mute"> +{more}</span>}
              </p>
              <p className="@max-2xl:hidden">
                <Difficulty value={exercise.difficulty} />
              </p>
              <p className="mt-1.5 flex flex-wrap items-center gap-x-3 gap-y-0.5 text-sm text-body @2xl:hidden">
                {exercise.topics.length > 0 && <span>{exercise.topics.join(", ")}</span>}
                <span aria-hidden="true" className="font-semibold text-ink">
                  {exercise.levels.slice(0, SHOWN_LEVELS).join(", ")}
                  {more > 0 && <span className="font-normal text-mute"> +{more}</span>}
                </span>
                <Difficulty value={exercise.difficulty} />
                <Provenance author={author} tag={tag} sent={sent} />
              </p>
            </li>
          );
        })}
      </ul>
    </div>
  );
}

/** Ce qui distingue l'exercice, qui l'a proposé, et combien de copies il a reçues. */
function Provenance({ author, tag, sent }: { author: ExerciseSummary["author_profile"]; tag: Tag | null; sent: string | null }) {
  return (
    <>
      {tag && <span className={`font-semibold ${tag.className}`}>{tag.label}</span>}
      {author && (
        <Link
          href={`/membres/${encodeURIComponent(author.username)}`}
          className="relative z-10 inline-flex min-h-6 items-center hover:text-accent-text hover:underline"
        >
          par {author.username}
        </Link>
      )}
      {sent && <span>{sent}</span>}
    </>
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
}: {
  exercises: (ExerciseSummary | FeedItem)[];
  shown: number;
  moreHref: (count: number) => string;
  showAuthor?: boolean;
}) {
  const rest = exercises.length - shown;
  return (
    <>
      <ExerciseList exercises={exercises.slice(0, shown)} showAuthor={showAuthor} />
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
