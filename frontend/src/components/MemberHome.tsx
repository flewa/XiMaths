import Link from "next/link";

import type { CourseNoteSummary, DailyChallenge, ExerciseDetail, Leaderboard, Me, Progress } from "@/lib/api";
import { courseNotePath } from "@/lib/course-notes";
import { type ChallengeState, nextSkill } from "@/lib/home";
import { ordinal, plural } from "@/lib/labels";

import { Avatar } from "./Avatar";
import { Difficulty } from "./ExerciseMeta";
import { largePrimaryButtonClass } from "./Form";
import { MathMarkdown } from "./MathMarkdown";
import { MathText } from "./MathText";
import { SearchBox } from "./SearchBox";

const DAY_LETTERS = ["L", "M", "M", "J", "V", "S", "D"];
const DAY_NAMES = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"];

const sideTitle = "!text-[1.4rem]";
const sideLink = "lien inline-flex min-h-8 items-center text-sm";

/** La semaine, un rond par jour : plein si le membre a travaillé, cerclé pour aujourd'hui. */
export function WeekDays({ days }: { days: Progress["days"] }) {
  const today = days.findLastIndex((day) => !day.future);
  const active = days.flatMap((day, index) => (day.active ? [DAY_NAMES[index]] : []));
  return (
    <span
      role="img"
      aria-label={active.length ? `Jours actifs : ${active.join(", ")}` : "Aucun jour actif cette semaine"}
      className="mt-4 flex max-w-[17rem] justify-between"
    >
      {days.map((day, index) => (
        <span
          key={day.date}
          className={`grid size-8 place-items-center rounded-full border text-sm font-semibold ${
            day.active
              ? "border-ink-deep bg-ink-deep text-canvas"
              : index === today
                ? "border-ink-deep text-ink-deep"
                : "border-hairline text-mute"
          }`}
        >
          {DAY_LETTERS[index]}
        </span>
      ))}
    </span>
  );
}

type Action = { href: string; label: React.ReactNode; detail?: string; urgent?: boolean };

function actionsFor(me: Me, progress: Progress | null): Action[] {
  const actions: Action[] = [];
  // Une question de compréhension a un délai (72 h pour l'ouvrir) : elle passe en premier.
  if (me.pending_questions > 0) {
    actions.push({
      href: "/questions",
      label:
        me.pending_questions > 1
          ? `Répondre à ${me.pending_questions} questions sur tes copies`
          : "Répondre à une question sur ta copie",
      detail: "À ouvrir sous 72 heures",
      urgent: true,
    });
  }
  if (me.pending_reviews > 0) {
    actions.push({
      href: "/relectures",
      label: `Relire ${plural(me.pending_reviews, "copie")}`,
      detail: "À rendre sous 72 heures",
      urgent: true,
    });
  }
  for (const copy of progress?.copies ?? []) {
    if (copy.status !== "needs_work") continue;
    actions.push({
      href: `/exercices/${copy.exercise_id}#ta-solution`,
      label: (
        <>
          Reprendre « <MathText>{copy.exercise_title}</MathText> »
        </>
      ),
      detail: "Tes relecteurs ont laissé leurs commentaires",
      urgent: true,
    });
  }
  // Tant qu'aucune copie n'est partie, l'exercice proposé est déjà en haut de la page.
  const skill = progress && progress.summary.copies_sent > 0 ? nextSkill(progress.skills) : null;
  if (skill?.next) {
    actions.push({
      href: `/exercices/${skill.next.id}`,
      label: <MathText>{skill.next.title}</MathText>,
      detail: `Pour progresser en ${skill.topic.toLowerCase()}, difficulté ${skill.next.difficulty}`,
    });
  }
  if (me.unread_notifications > 0) {
    actions.push({ href: "/notifications", label: `Lire ${plural(me.unread_notifications, "notification")}` });
  }
  return actions;
}

/** En-tête de l'accueil d'un membre : la date, son niveau, et la recherche. */
export function MemberHeader({ me, levelName, today }: { me: Me; levelName: string | null; today: string }) {
  return (
    <header>
      <p className="mb-2 text-mute">
        {today}
        {levelName && `, ${levelName}`}
      </p>
      <h1>Bonjour, {me.username}</h1>
      <SearchBox id="recherche-accueil" className="mt-7 max-w-[34rem]" />
    </header>
  );
}

/** Pour qui n'a encore rien envoyé : un exercice facile de son niveau, énoncé compris. */
export function FirstCopy({ exercise }: { exercise: ExerciseDetail }) {
  return (
    <section aria-labelledby="premiere-copie" className="panneau">
      <h2 id="premiere-copie">Ta première copie</h2>
      <p className="mt-2 max-w-[56ch] text-body">
        Un exercice court pour commencer. Cherche sur papier, prends ta copie en photo : trois étudiants la relisent.
        {exercise.submitted_solutions === 0 &&
          " Personne ne l'a encore résolu : la première copie validée rapporte le badge Pionnier."}
      </p>
      <div className="mt-6 border-t border-hairline-strong pt-5">
        <p className="flex flex-wrap items-center gap-x-4 gap-y-1">
          <span className="font-titre text-[1.4rem] leading-snug">
            <MathText>{exercise.title}</MathText>
          </span>
          <Difficulty value={exercise.difficulty} />
        </p>
        <div className="text-lg text-ink">
          <MathMarkdown>{exercise.statement}</MathMarkdown>
        </div>
      </div>
      <p className="mt-6 flex flex-wrap items-center gap-x-5 gap-y-2">
        <Link href={`/exercices/${exercise.id}`} className={largePrimaryButtonClass}>
          Chercher cet exercice
        </Link>
        <Link href="#exercices" className="lien inline-flex min-h-10 items-center">
          En choisir un autre
        </Link>
      </p>
    </section>
  );
}

/** Le défi du jour du niveau déclaré. Relevé, ou quand la page a déjà son bouton principal
 * (`compact`), une ligne suffit. */
export function ChallengeCard({
  challenge,
  state = "a-faire",
  compact = false,
}: {
  challenge: DailyChallenge;
  state?: ChallengeState;
  compact?: boolean;
}) {
  if (state === "fait" || (compact && state === "a-faire")) {
    return (
      <section aria-labelledby="defi" className="flex flex-wrap items-baseline gap-x-4 gap-y-1 border-y border-hairline py-4">
        <h2 id="defi" className="!text-[1.4rem]">
          Défi du jour
        </h2>
        <p className="text-body">
          {state === "fait" ? (
            "Fait. Le prochain ouvre à minuit."
          ) : (
            <>
              <MathText>{challenge.exercise_title}</MathText>, {challenge.minutes} minutes
            </>
          )}
        </p>
        <Link href="/defi" className="lien sm:ml-auto">
          {state === "fait" ? "Voir mon résultat" : "Voir le défi"}
        </Link>
      </section>
    );
  }
  return (
    <section aria-labelledby="defi" className="panneau">
      <h2 id="defi" className="font-sans !text-base !font-semibold !tracking-normal text-body">
        Défi du jour, {challenge.group_label.split(" · ")[0].toLowerCase()}
      </h2>
      <p className="font-titre mt-2 text-[1.9rem] leading-tight">
        <MathText>{challenge.exercise_title}</MathText>
      </p>
      <p className="mt-3 max-w-[56ch] text-body">
        {challenge.minutes} minutes, une seule tentative, jusqu&apos;à minuit. Une copie validée rapporte jusqu&apos;à{" "}
        {challenge.points_max} points.
      </p>
      <p className="mt-6">
        <Link href="/defi" className={largePrimaryButtonClass}>
          {state === "en-cours" ? "Reprendre le défi" : "Commencer le défi"}
        </Link>
      </p>
    </section>
  );
}

/** Ta semaine : jours actifs face à l'objectif, et la série en cours. */
export function WeekSummary({ progress }: { progress: Progress }) {
  return (
    <section aria-labelledby="semaine">
      <h2 id="semaine" className={sideTitle}>
        Ta semaine
      </h2>
      <p className="mt-1 text-body">
        {plural(progress.active_days, "jour actif", "jours actifs")} sur {progress.goal_days}
        {progress.achieved && <span className="text-success">, objectif atteint</span>}
      </p>
      <WeekDays days={progress.days} />
      <p className="mt-3 text-sm text-mute">
        {progress.vacation
          ? "Mode vacances : ta série est en pause."
          : progress.streak > 0
            ? `Série de ${plural(progress.streak, "semaine")}.`
            : `Un exercice, une relecture ou 15 minutes de chronomètre comptent pour un jour.`}
      </p>
      <Link href="/progression" className={sideLink}>
        Ma progression
      </Link>
    </section>
  );
}

/** Ce qui attend le membre : questions, relectures, copies à reprendre, prochain exercice. */
export function Todo({ me, progress }: { me: Me; progress: Progress | null }) {
  const actions = actionsFor(me, progress);
  if (actions.length === 0) return null;
  return (
    <section aria-labelledby="a-faire">
      <h2 id="a-faire" className={sideTitle}>
        À faire
      </h2>
      <ul className="mt-1.5 divide-y divide-hairline">
        {actions.map((action) => (
          <li key={action.href}>
            <Link href={action.href} className="group block py-2.5 leading-snug">
              <span className="font-semibold text-ink-deep group-hover:text-accent-text">{action.label}</span>
              {action.detail && (
                <span className={`mt-0.5 block text-sm ${action.urgent ? "text-accent-text" : "text-mute"}`}>
                  {action.detail}
                </span>
              )}
            </Link>
          </li>
        ))}
      </ul>
    </section>
  );
}

/** Les trois premiers de la semaine (ou de la précédente, `lastWeek`, tant que celle-ci est
 * vide) : on voit qui est actif, et on va voir leur profil. */
export function Leaders({ board, lastWeek = false }: { board: Leaderboard; lastWeek?: boolean }) {
  const leaders = board.top.slice(0, 3);
  const mine = board.me?.rank ?? null;
  return (
    <section aria-labelledby="cette-semaine">
      <h2 id="cette-semaine">{lastWeek ? "En tête la semaine dernière" : "En tête cette semaine"}</h2>
      {leaders.length > 0 ? (
        <ol className="mt-3 divide-y divide-hairline">
          {leaders.map((entry) => (
            <li key={entry.username}>
              <Link href={`/membres/${encodeURIComponent(entry.username)}`} className="group flex items-center gap-4 py-2.5">
                <span aria-hidden="true" className="font-titre w-5 text-center text-xl text-mute">
                  {entry.rank}
                </span>
                <Avatar avatar={entry.avatar} size={34} />
                <span className="min-w-0 flex-1 truncate text-ink-deep group-hover:text-accent-text">
                  <span className="sr-only">{ordinal(entry.rank)} : </span>
                  {entry.username}
                  {entry.is_me && <span className="text-mute"> (toi)</span>}
                </span>
                <span className="shrink-0 tabular-nums text-body">{plural(entry.points, "point")}</span>
              </Link>
            </li>
          ))}
        </ol>
      ) : (
        <p className="mt-3 text-body">Personne n&apos;a encore marqué de points : la première place est libre.</p>
      )}
      <p className="mt-3 flex flex-wrap items-center gap-x-4 text-body">
        <Link href={lastWeek && board.week ? `/classements?semaine=${board.week}` : "/classements"} className="lien">
          Voir le classement
        </Link>
        {mine !== null && mine > 3 && (
          <span>
            Tu es {ordinal(mine)} sur {board.total}.
          </span>
        )}
      </p>
    </section>
  );
}

/** Rappels de cours publiés, proches du fil : de quoi revoir le cours avant de chercher. */
export function CourseReview({ notes }: { notes: CourseNoteSummary[] }) {
  return (
    <section aria-labelledby="cours">
      <h2 id="cours">Revoir le cours</h2>
      <ul className="mt-3 divide-y divide-hairline">
        {notes.map((note) => (
          <li key={note.slug}>
            <Link href={courseNotePath(note.slug)} className="group flex min-h-13 flex-wrap items-center justify-between gap-x-4 py-2.5">
              <span className="text-ink-deep group-hover:text-accent-text">{note.title}</span>
              <span className="text-sm text-mute">{note.programs}</span>
            </Link>
          </li>
        ))}
      </ul>
      <p className="mt-3">
        <Link href="/rappels" className="lien">
          Tous les rappels de cours
        </Link>
      </p>
    </section>
  );
}
