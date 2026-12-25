import Image from "next/image";
import Link from "next/link";
import { ViewTransition } from "react";

import type {
  CourseNoteSummary,
  DailyChallenge,
  ExerciseDetail,
  ExerciseSummary,
  Leaderboard,
  Me,
  Progress,
  Skill,
  Topic,
} from "@/lib/api";
import { courseNotePath } from "@/lib/course-notes";
import { sheetPreview } from "@/lib/fiches-pdf";
import { figureChapter } from "@/lib/figures";
import { type ChallengeState, litPart } from "@/lib/home";
import { ordinal, plural } from "@/lib/labels";
import { chapterPath } from "@/lib/seo-pages";

import { Avatar } from "./Avatar";
import { Difficulty } from "./ExerciseMeta";
import { largePrimaryButtonClass } from "./Form";
import { FigureCrop, PageFigure } from "./MathFigure";
import { MathMarkdown } from "./MathMarkdown";
import { MathText } from "./MathText";
import { Progres } from "./Progres";
import { SearchBox } from "./SearchBox";

const DAY_LETTERS = ["L", "M", "M", "J", "V", "S", "D"];
const DAY_NAMES = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"];

const bandTitle = "font-titre !text-xl leading-snug text-ink-deep";

/** La semaine, une lettre par jour : sur un rond plein si le membre a travaillé, soulignée pour
 * aujourd'hui. */
export function WeekDays({ days }: { days: Progress["days"] }) {
  const today = days.findLastIndex((day) => !day.future);
  const active = days.flatMap((day, index) => (day.active ? [DAY_NAMES[index]] : []));
  return (
    <span
      role="img"
      aria-label={active.length ? `Jours actifs : ${active.join(", ")}` : "Aucun jour actif cette semaine"}
      data-vue=""
      className="-ml-2 mt-3 flex max-w-[15.5rem] justify-between"
    >
      {days.map((day, index) => (
        <span
          key={day.date}
          style={{ "--rang": active.indexOf(DAY_NAMES[index]) } as React.CSSProperties}
          className={`grid size-8 place-items-center rounded-full text-sm font-semibold ${
            day.active ? "jour-actif bg-ink-deep text-canvas" : index === today ? "text-ink-deep" : "text-mute"
          } ${index === today ? "underline decoration-2 underline-offset-4" : ""}`}
        >
          {DAY_LETTERS[index]}
        </span>
      ))}
    </span>
  );
}

/** L'ouverture : la date, la recherche, et une seule chose à chercher, en grand à côté du dessin
 * de son chapitre. */
export function Opening({
  levelName,
  today,
  figure,
  children,
}: {
  levelName: string | null;
  today: string;
  figure: string | null;
  children: React.ReactNode;
}) {
  return (
    <>
      <PageFigure name={figure ?? "accueil"} large />
      <header className="flex flex-wrap items-center justify-between gap-x-10 gap-y-5">
        <div>
          <h1 className="!text-xl">{today}</h1>
          {levelName && <p className="mt-1 text-body">{levelName}</p>}
        </div>
        <SearchBox id="recherche-accueil" className="w-full sm:w-[21rem]" />
      </header>
      <div className="mt-[13rem] max-w-[52rem] md:mt-[clamp(2.75rem,13vh,8rem)]">{children}</div>
    </>
  );
}

/** Le titre de l'ouverture, en très grand ; un titre long, ou une fenêtre basse, le fait plus
 * petit : le bouton doit se voir sans défiler. */
function LeadTitle({ children }: { children: string }) {
  const size =
    children.length > 42
      ? "!text-[clamp(2.1rem,min(1.5rem+2.2vw,6.6vh),3.4rem)]"
      : "!text-[clamp(2.6rem,min(1.7rem+4vw,10.5vh),5rem)]";
  return (
    <h2 id="a-chercher" className={`titre-formule text-balance !leading-[1.06] !tracking-[-0.025em] ${size}`}>
      <MathText>{children}</MathText>
    </h2>
  );
}

const leadText = "mt-5 max-w-[50ch] text-lg text-body bas:mt-4 bas:text-base";
const leadActions = "mt-6 sm:mt-8 bas:mt-6 flex flex-wrap items-center gap-x-6 gap-y-3";

/** Pour qui n'a encore rien envoyé : un exercice facile de son niveau, énoncé compris. */
export function FirstCopy({ exercise }: { exercise: ExerciseDetail }) {
  return (
    <section aria-labelledby="a-chercher">
      <LeadTitle>{exercise.title}</LeadTitle>
      <div className="mt-3 text-xl text-ink bas:text-lg">
        <MathMarkdown>{exercise.statement}</MathMarkdown>
      </div>
      <p className={leadText}>
        Un exercice court pour ta première copie. Cherche sur papier, prends ta copie en photo&nbsp;: trois étudiants la
        relisent.
        {exercise.submitted_solutions === 0 && (
          <span className="max-sm:hidden bas:hidden">
            {" "}
            Personne ne l&apos;a encore résolu&nbsp;: la première copie validée rapporte le badge Pionnier.
          </span>
        )}
      </p>
      <p className={leadActions}>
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

/** Le défi du jour du niveau déclaré, à faire ou en cours. */
export function LeadChallenge({ challenge, state }: { challenge: DailyChallenge; state: ChallengeState }) {
  return (
    <section aria-labelledby="a-chercher">
      <LeadTitle>{challenge.exercise_title}</LeadTitle>
      <p className={leadText}>
        Défi du jour, {challenge.group_label.split(" · ")[0]}. {challenge.minutes} minutes, une seule tentative,
        jusqu&apos;à minuit. Une copie validée rapporte jusqu&apos;à {challenge.points_max} points.
      </p>
      <p className={leadActions}>
        <Link href="/defi" className={largePrimaryButtonClass}>
          {state === "en-cours" ? "Reprendre le défi" : "Commencer le défi"}
        </Link>
      </p>
    </section>
  );
}

/** Défi relevé, ou pas de défi à ce niveau : l'exercice qui fait progresser. */
export function LeadNext({ skill, challengeDone }: { skill: Skill & { next: NonNullable<Skill["next"]> }; challengeDone: boolean }) {
  return (
    <section aria-labelledby="a-chercher">
      <LeadTitle>{skill.next.title}</LeadTitle>
      <p className={leadText}>
        {challengeDone && "Ton défi du jour est rendu, le prochain ouvre à minuit. "}
        Cet exercice de difficulté {skill.next.difficulty} te fait progresser en {skill.topic.toLowerCase()}.
      </p>
      <p className={leadActions}>
        <Link href={`/exercices/${skill.next.id}`} className={largePrimaryButtonClass}>
          Chercher cet exercice
        </Link>
        {challengeDone && (
          <Link href="/defi" className="lien inline-flex min-h-10 items-center">
            Voir mon défi
          </Link>
        )}
      </p>
    </section>
  );
}

type Action = { href: string; label: React.ReactNode; detail: string; urgent?: boolean };

function actionsFor(me: Me, progress: Progress | null, challenge: DailyChallenge | null): Action[] {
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
      label: `${plural(me.pending_reviews, "copie")} à relire`,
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
  if (challenge) {
    actions.push({
      href: "/defi",
      label: <MathText>{challenge.exercise_title}</MathText>,
      detail: `Défi du jour, ${challenge.minutes} minutes`,
    });
  }
  const waiting = progress?.summary.in_review ?? 0;
  if (waiting > 0) {
    actions.push({
      href: "/progression",
      label: `${plural(waiting, "copie")} en relecture`,
      detail: "Trois étudiants les lisent",
    });
  }
  return actions;
}

/** Sous l'ouverture : la semaine du membre, puis ce qui l'attend, côte à côte. `challenge` : le
 * défi du jour quand il n'est pas déjà en grand. */
export function Today({ me, progress, challenge }: { me: Me; progress: Progress | null; challenge: DailyChallenge | null }) {
  const actions = actionsFor(me, progress, challenge);
  if (!progress && actions.length === 0) return null;
  return (
    <div className="grid gap-x-14 gap-y-10 sm:grid-cols-2 xl:grid-cols-3">
      {progress && (
        <section aria-labelledby="semaine">
          <h2 id="semaine" className={bandTitle}>
            {plural(progress.active_days, "jour actif", "jours actifs")} sur {progress.goal_days}
          </h2>
          <WeekDays days={progress.days} />
          <p className="mt-3 text-sm text-mute">
            {progress.vacation
              ? "Mode vacances : ta série est en pause."
              : progress.achieved
                ? "Objectif de la semaine atteint."
                : progress.streak > 0
                  ? `Série de ${plural(progress.streak, "semaine")}.`
                  : "Un exercice ou une relecture compte pour un jour."}
          </p>
        </section>
      )}
      {actions.map((action) => (
        <p key={action.href}>
          <Link href={action.href} className="group block">
            <span className={`${bandTitle} block group-hover:text-accent-text`}>{action.label}</span>
            <span className={`mt-1 block ${action.urgent ? "font-semibold text-accent-text" : "text-body"}`}>
              {action.detail}
            </span>
          </Link>
        </p>
      ))}
    </div>
  );
}

/** Les exercices en mosaïque : une grande tuile, puis des petites, chacune sur le dessin de son
 * chapitre. */
export function ExerciseMosaic({ exercises, topics }: { exercises: ExerciseSummary[]; topics: Topic[] }) {
  const figures = exercises.map(
    (exercise) => figureChapter(topics, [...exercise.topics, ...exercise.notions]) ?? "accueil",
  );
  return (
    <ul className="mosaique">
      {exercises.map((exercise, index) => {
        const figure = figures[index];
        // Deux exercices du même chapitre montrent deux morceaux différents de son dessin.
        const crop = figures.slice(0, index).filter((name) => name === figure).length;
        const wide = index === 0 || index > 4;
        return (
          <li key={exercise.id}>
            <Link href={`/exercices/${exercise.id}`} className="tuile group">
              <ViewTransition name={`exercice-${exercise.id}`} share="dessin" default="none">
                <span className="tuile-dessin">
                  <FigureCrop
                    name={figure}
                    crop={crop}
                    sizes={wide ? "(min-width: 640px) 60rem, 150vw" : "(min-width: 640px) 34rem, 130vw"}
                  />
                </span>
              </ViewTransition>
              <span className="tuile-texte">
                <span
                  className={`titre-formule font-titre block text-pretty text-ink-deep group-hover:text-accent-text ${
                    index === 0 ? "text-xl leading-[1.18] sm:text-2xl sm:leading-[1.14]" : "text-base leading-[1.24] sm:text-lg sm:leading-[1.24]"
                  }`}
                >
                  <MathText>{exercise.title}</MathText>
                </span>
                <span className="mt-2.5 flex flex-wrap items-center justify-between gap-x-3 gap-y-1.5 text-sm text-body">
                  {exercise.topics[0] ?? exercise.primary_level}
                  <Difficulty value={exercise.difficulty} />
                </span>
              </span>
            </Link>
          </li>
        );
      })}
    </ul>
  );
}

/** Les sept chapitres du membre : chaque dessin s'allume par le bas quand il progresse. */
export function ChapterLights({ username, skills }: { username: string; skills: Skill[] }) {
  return (
    <section aria-labelledby="chapitres">
      <Progres username={username} chapitres={Object.fromEntries(skills.map((skill) => [skill.slug, litPart(skill)]))} />
      <h2 id="chapitres">Tes chapitres</h2>
      <p className="mt-2 max-w-[58ch] text-body">
        {skills.some((skill) => skill.solved > 0)
          ? "Chaque dessin s'allume à mesure que tes copies sont validées."
          : "Ta première copie validée allumera le dessin de son chapitre."}
      </p>
      <ul className="chapitres-membre">
        {skills.map((skill) => (
          <li key={skill.slug}>
            <Link href={chapterPath(skill.slug)} className="group block">
              <ViewTransition name={`chapitre-${skill.slug}`} share="dessin" default="none">
                <span
                  data-chapitre={skill.slug}
                  className="chapitre-dessin h-44 lg:h-56"
                  style={{ "--part": `${litPart(skill)}%` } as React.CSSProperties}
                >
                  <FigureCrop name={skill.slug} whole sizes="40rem" className="eteint" />
                  {skill.solved > 0 && <FigureCrop name={skill.slug} whole sizes="40rem" className="allume" />}
                </span>
              </ViewTransition>
              <span className="font-titre mt-3 block text-lg leading-tight text-ink-deep group-hover:text-accent-text">
                {skill.topic}
              </span>
              <span className="mt-0.5 block text-sm text-mute">
                {skill.solved > 0 ? plural(skill.solved, "résolu") : "À commencer"}
              </span>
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
        <ol className="mt-7 flex items-end gap-8">
          {leaders.map((entry, index) => (
            <li key={entry.username} className="min-w-0">
              <Link href={`/membres/${encodeURIComponent(entry.username)}`} className="group block">
                <Avatar avatar={entry.avatar} size={[104, 78, 60][index]} />
                <span className="mt-3 block truncate font-semibold text-ink-deep group-hover:text-accent-text">
                  <span className="sr-only">{ordinal(entry.rank)} : </span>
                  {entry.username}
                  {entry.is_me && " (toi)"}
                </span>
                <span className="block tabular-nums text-body">{plural(entry.points, "point")}</span>
              </Link>
            </li>
          ))}
        </ol>
      ) : (
        <p className="mt-3 text-body">Personne n&apos;a encore marqué de points : la première place est libre.</p>
      )}
      <p className="mt-6 flex flex-wrap items-center gap-x-4 text-body">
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

/** Les fiches de cours proches des exercices proposés, telles qu'elles s'impriment. */
export function CourseReview({ notes }: { notes: CourseNoteSummary[] }) {
  return (
    <section aria-labelledby="cours">
      <h2 id="cours">Revoir le cours</h2>
      <ul className="mt-7 grid grid-cols-3 gap-4 sm:gap-6">
        {notes.map((note) => {
          const sheet = sheetPreview(note.slug);
          return (
            <li key={note.slug}>
              <Link href={courseNotePath(note.slug)} className="group block">
                {sheet && <Image {...sheet} alt="" sizes="(min-width: 640px) 15rem, 30vw" className="fiche-apercu" />}
                <span className="mt-3 block text-sm font-semibold leading-snug text-ink-deep group-hover:text-accent-text sm:text-base">
                  <MathText>{note.title}</MathText>
                </span>
              </Link>
            </li>
          );
        })}
      </ul>
      <p className="mt-6">
        <Link href="/rappels" className="lien">
          Tous les rappels de cours
        </Link>
      </p>
    </section>
  );
}
