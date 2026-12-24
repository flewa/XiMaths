import type { Metadata } from "next";
import Link from "next/link";
import { redirect } from "next/navigation";

import { BadgeMedal } from "@/components/BadgeMedal";
import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { Figures } from "@/components/Figures";
import { largePrimaryButtonClass, smallSecondaryButtonClass } from "@/components/Form";
import { Icon } from "@/components/Icon";
import { MathText } from "@/components/MathText";
import { WeekDays } from "@/components/MemberHome";
import { ProgressBar } from "@/components/ProgressBar";
import { DeleteGoalButton, GoalForm, VacationForm, WeeklyGoalForm } from "@/components/ProgressForms";
import { SideColumn } from "@/components/SideColumn";
import {
  type BadgeProgress,
  type ExerciseDetail,
  type MyCopy,
  type Progress,
  type Skill,
  type WeekStatus,
  fetchMe,
  fetchProgress,
  fetchTopics,
} from "@/lib/api";
import { nextSkill } from "@/lib/home";
import { dateFormat, oneDecimal, plural, weekRange } from "@/lib/labels";
import { chaptersOf } from "@/lib/seo-pages";
import { starterExercise } from "@/lib/starter";

export const metadata: Metadata = { title: "Ma progression" };

const shortDate = new Intl.DateTimeFormat("fr-FR", { day: "numeric", month: "short", timeZone: "UTC" });

function day(iso: string) {
  return dateFormat.format(new Date(iso));
}

function short(iso: string) {
  return shortDate.format(new Date(iso));
}

function plus(iso: string, days: number) {
  const date = new Date(`${iso}T00:00:00Z`);
  date.setUTCDate(date.getUTCDate() + days);
  return date.toISOString().slice(0, 10);
}

/* ---------- Bilan ---------- */

/** Les chiffres du membre, sur une ligne ; un zéro n'apprend rien, il n'est pas affiché. */
function Summary({ progress }: { progress: Progress }) {
  const { summary, contributor } = progress;
  const figures = [
    { value: contributor.points, label: contributor.points > 1 ? "points" : "point" },
    {
      value: summary.validated_exercises,
      label: summary.validated_exercises > 1 ? "exercices réussis" : "exercice réussi",
    },
    { value: summary.in_review, label: summary.in_review > 1 ? "copies en relecture" : "copie en relecture" },
    { value: summary.needs_work, label: summary.needs_work > 1 ? "copies à reprendre" : "copie à reprendre" },
    { value: summary.reviews_done, label: summary.reviews_done > 1 ? "relectures rendues" : "relecture rendue" },
  ].filter((figure) => figure.value > 0);
  return (
    <>
      <p className="mt-4 flex flex-wrap items-center gap-x-4 gap-y-2 text-lg text-body">
        Niveau {contributor.level} de contributeur
        {contributor.next !== null && (
          <span className="flex items-center gap-3 text-base text-mute tabular-nums">
            <ProgressBar done={contributor.points - contributor.floor} target={contributor.next - contributor.floor} />
            encore {plural(contributor.next - contributor.points, "point")} pour le niveau {contributor.level + 1}
          </span>
        )}
      </p>
      <Figures items={figures} className="mt-8" />
    </>
  );
}

/* ---------- La suite ---------- */

/** Une seule chose à faire maintenant : reprendre une copie, envoyer la première, ou l'exercice
 * qui fait progresser. */
function NextStep({ progress, starter }: { progress: Progress; starter: ExerciseDetail | null }) {
  const rework = progress.copies.find((copy) => copy.status === "needs_work");
  if (rework) {
    return (
      <Step
        title="Reprends ta copie"
        exercise={rework.exercise_title}
        href={`/exercices/${rework.exercise_id}#ta-solution`}
        action="Lire les commentaires"
      >
        Tes relecteurs ont laissé leurs commentaires. Corrige ta copie, puis renvoie-la.
      </Step>
    );
  }
  if (starter) {
    return (
      <Step
        title="Envoie ta première copie"
        exercise={starter.title}
        href={`/exercices/${starter.id}`}
        action="Chercher cet exercice"
      >
        Un exercice court, de ton niveau. Une fois ta copie relue, ta progression par chapitre commencera ici.
      </Step>
    );
  }
  const skill = nextSkill(progress.skills);
  if (!skill?.next) return null;
  return (
    <Step title="Ton prochain exercice" exercise={skill.next.title} href={`/exercices/${skill.next.id}`} action="Chercher cet exercice">
      Difficulté {skill.next.difficulty}, choisi pour te faire progresser en {skill.topic.toLowerCase()}.
    </Step>
  );
}

function Step({
  title,
  exercise,
  href,
  action,
  children,
}: {
  title: string;
  exercise: string;
  href: string;
  action: string;
  children: React.ReactNode;
}) {
  return (
    <section aria-labelledby="la-suite" className="panneau mt-10">
      <h2 id="la-suite" className="font-sans !text-base !font-semibold !tracking-normal text-body">
        {title}
      </h2>
      <p className="font-titre mt-2 text-[1.9rem] leading-tight">
        <MathText>{exercise}</MathText>
      </p>
      <p className="mt-3 max-w-[56ch] text-body">{children}</p>
      <p className="mt-6">
        <Link href={href} className={largePrimaryButtonClass}>
          {action}
        </Link>
      </p>
    </section>
  );
}

/* ---------- Mes copies ---------- */

const COPY_STATUS: Partial<Record<MyCopy["status"], { label: string; className: string }>> = {
  needs_work: { label: "À reprendre", className: "text-accent-text" },
  under_review: { label: "En relecture", className: "text-body" },
  validated: { label: "Validée", className: "text-success" },
};

function copyDetail(copy: MyCopy) {
  const sent = copy.published_at ? `Envoyée le ${short(copy.published_at)}` : "Envoyée";
  switch (copy.status) {
    case "needs_work":
      return "Tes relecteurs ont laissé leurs commentaires";
    case "under_review":
      return `${sent}, ${copy.reviews_done} relecture${copy.reviews_done > 1 ? "s" : ""} sur ${copy.reviews_expected}`;
    case "validated":
      return copy.validated_at ? `Le ${short(copy.validated_at)}` : "";
    default:
      return sent;
  }
}

function Copies({ progress }: { progress: Progress }) {
  const { copies, summary } = progress;
  if (copies.length === 0) return null;
  return (
    <section aria-labelledby="copies">
      <h2 id="copies">Mes copies</h2>
      <ul className="mt-3 divide-y divide-hairline border-b border-hairline">
        {copies.map((copy) => {
          const status = COPY_STATUS[copy.status];
          return (
            <li key={copy.id}>
              <Link
                href={`/exercices/${copy.exercise_id}#ta-solution`}
                className="group grid gap-x-6 py-3.5 sm:grid-cols-[minmax(0,1fr)_auto] sm:items-baseline"
              >
                <span className="font-titre text-[1.32rem] leading-snug group-hover:text-accent-text">
                  <MathText>{copy.exercise_title}</MathText>
                </span>
                <span className={`font-semibold sm:text-right ${status?.className ?? ""}`}>{status?.label ?? copy.status}</span>
                <span className="text-sm text-mute">{copyDetail(copy)}</span>
              </Link>
            </li>
          );
        })}
      </ul>
      <p className="mt-3 max-w-[62ch] text-sm text-mute">
        {plural(summary.copies_sent, "copie envoyée", "copies envoyées")} en tout. Seuls tes relecteurs, tirés au sort,
        lisent tes copies, sauf celle que tu acceptes de voir servir de copie modèle.
      </p>
    </section>
  );
}

/* ---------- Par chapitre ---------- */

/** Ce que veut dire une maîtrise de 0 à 5, en mots, pour un chapitre commencé. */
function masteryLabel(mastery: number) {
  if (mastery < 1) return "Premiers pas";
  if (mastery < 2) return "Les bases";
  if (mastery < 3) return "Solide";
  if (mastery < 4) return "Avancé";
  return "Expert";
}

/** Cinq crans, remplis jusqu'à la maîtrise (qui peut s'arrêter au milieu d'un cran). */
function Pips({ mastery }: { mastery: number }) {
  return (
    <span aria-hidden="true" className="flex gap-1">
      {[0, 1, 2, 3, 4].map((index) => (
        <span key={index} className="h-1.5 w-7 overflow-hidden rounded-full bg-hairline-strong">
          <span
            className="block h-full rounded-full bg-accent"
            style={{ width: `${Math.max(0, Math.min(1, mastery - index)) * 100}%` }}
          />
        </span>
      ))}
    </span>
  );
}

function Chapters({ skills }: { skills: Skill[] }) {
  // Les chapitres commencés d'abord, du mieux maîtrisé au moins maîtrisé ; puis les autres.
  const rows = [...skills].sort((a, b) => Number(b.solved > 0) - Number(a.solved > 0) || b.mastery - a.mastery);
  const started = skills.some((skill) => skill.solved > 0);
  return (
    <section aria-labelledby="chapitres">
      <h2 id="chapitres">Par chapitre</h2>
      <p className="mt-2 max-w-[62ch] text-body">
        {started
          ? "Ta maîtrise de chaque chapitre, de 0 à 5, et l'exercice qui te fera passer un cran."
          : "Par où commencer dans chaque chapitre. Ta maîtrise s'affichera ici avec tes premières copies validées."}
      </p>
      <ul className="mt-4 divide-y divide-hairline border-y border-hairline">
        {rows.map((skill) => (
          <li key={skill.slug} className="grid gap-x-8 gap-y-1.5 py-4 md:grid-cols-[12rem_minmax(0,1fr)]">
            <div className="flex items-center justify-between gap-4 md:block">
              <p className="font-semibold text-ink-deep">{skill.topic}</p>
              {started && (
                <span className="flex md:mt-2">
                  <Pips mastery={skill.mastery} />
                </span>
              )}
            </div>
            <div>
              {skill.next ? (
                <Link href={`/exercices/${skill.next.id}`} className="font-titre text-[1.2rem] leading-snug hover:text-accent-text">
                  <MathText>{skill.next.title}</MathText>
                </Link>
              ) : (
                <p className="text-body">Rien de nouveau à te proposer ici pour l&apos;instant.</p>
              )}
              <p className="mt-0.5 text-sm text-mute">
                {skill.next && `Difficulté ${skill.next.difficulty}. `}
                {skill.solved > 0 && (
                  <>
                    <span className="sr-only">Maîtrise {oneDecimal.format(skill.mastery)} sur 5. </span>
                    {masteryLabel(skill.mastery)}, {plural(skill.solved, "exercice réussi", "exercices réussis")}.
                  </>
                )}
              </p>
            </div>
          </li>
        ))}
      </ul>
    </section>
  );
}

/* ---------- Objectifs ---------- */

function Goals({ progress, topics }: { progress: Progress; topics: Parameters<typeof GoalForm>[0]["topics"] }) {
  return (
    <section aria-labelledby="objectifs">
      <h2 id="objectifs">Mes objectifs</h2>
      {progress.goals.length === 0 ? (
        <p className="mt-2 max-w-[62ch] text-body">
          Un partiel, des oraux ? Fixe-toi un cap : «&nbsp;Partiel d&apos;algèbre linéaire : 10 exercices d&apos;ici
          le 10&nbsp;janvier&nbsp;», ou «&nbsp;Oraux : 3 exercices chronométrés par semaine&nbsp;».
        </p>
      ) : (
        <ul className="mt-2 divide-y divide-hairline">
          {progress.goals.map((goal) => {
            const reached = goal.done >= goal.target;
            return (
              <li key={goal.id} className="py-4">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <span className="font-semibold text-ink-deep">{goal.title}</span>
                  <DeleteGoalButton goalId={goal.id} />
                </div>
                <p className="mt-2 flex flex-wrap items-center gap-x-3 tabular-nums">
                  <ProgressBar done={goal.done} target={goal.target} className="w-48" /> {goal.done} / {goal.target}
                  {goal.per_week && <span className="text-mute"> cette semaine</span>}
                  {reached && <span className="text-success">Atteint</span>}
                </p>
                <p className="text-sm text-mute">
                  {goal.per_week ? "jusqu'au" : "d'ici le"} {day(goal.deadline)}
                  {goal.topic && ` · ${goal.topic}`}
                </p>
              </li>
            );
          })}
        </ul>
      )}
      <details className="plain mt-4">
        <summary className={smallSecondaryButtonClass}>
          <Icon name="plus" size={15} /> Nouvel objectif
        </summary>
        <div className="mt-5 max-w-[44rem]">
          <GoalForm topics={topics} />
        </div>
      </details>
    </section>
  );
}

/* ---------- Régularité ---------- */

// Couleur de chaque semaine passée selon son état ; l'état est aussi dit en toutes lettres.
const WEEK_FILL: Record<WeekStatus, string> = {
  atteint: "bg-accent",
  joker: "bg-stone",
  vacances: "bg-hairline-strong",
  manque: "bg-mute/50",
};
const WEEK_LEGEND: Record<WeekStatus, string> = {
  atteint: "objectif atteint",
  joker: "sauvée par un joker",
  vacances: "examens ou vacances",
  manque: "manquée",
};

/** Les semaines passées, de la plus ancienne à la dernière : une barre par semaine, haute
 * de ses jours actifs, un trait à hauteur de l'objectif. */
function WeeksChart({ history }: { history: Progress["history"] }) {
  const weeks = [...history].reverse();
  const statuses = (Object.keys(WEEK_LEGEND) as WeekStatus[]).filter((status) =>
    weeks.some((week) => week.status === status),
  );
  return (
    <figure className="mt-5">
      <figcaption className="text-sm text-mute">
        {weeks.length > 1 ? `Tes ${weeks.length} dernières semaines` : "Ta dernière semaine"}
      </figcaption>
      <ol className="mt-2 flex h-16 items-end gap-0.5 border-b border-hairline-strong">
        {weeks.map((week) => {
          const range = weekRange(week.week_start, plus(week.week_start, 6));
          const text = `${range} : ${plural(week.active_days, "jour actif", "jours actifs")} sur ${week.goal}, ${WEEK_LEGEND[week.status]}.`;
          return (
            <li key={week.week} title={text} className="relative flex h-full max-w-6 flex-1 items-end">
              <span className="sr-only">{text}</span>
              <span
                aria-hidden="true"
                className={`block w-full rounded-t-[4px] ${WEEK_FILL[week.status]}`}
                style={{ height: `max(2px, ${(week.active_days / 7) * 100}%)` }}
              />
              {/* L'objectif de la semaine. */}
              <span
                aria-hidden="true"
                className="absolute inset-x-0 h-px bg-ink/60"
                style={{ bottom: `${(week.goal / 7) * 100}%` }}
              />
            </li>
          );
        })}
      </ol>
      <div aria-hidden="true" className="mt-1 flex justify-between text-sm text-mute">
        <span>{short(weeks[0].week_start)}</span>
        <span>{short(weeks[weeks.length - 1].week_start)}</span>
      </div>
      <ul className="mt-2 flex flex-wrap gap-x-3 gap-y-1 text-sm text-mute">
        {statuses.map((status) => (
          <li key={status} className="inline-flex items-center gap-1.5">
            <span aria-hidden="true" className={`size-2 rounded-sm ${WEEK_FILL[status]}`} />
            {WEEK_LEGEND[status]}
          </li>
        ))}
        <li className="inline-flex items-center gap-1.5">
          <span aria-hidden="true" className="h-px w-3 bg-ink/60" />
          objectif
        </li>
      </ul>
    </figure>
  );
}

function Regularity({ progress }: { progress: Progress }) {
  const missing = Math.max(0, progress.goal_days - progress.active_days);
  return (
    <section aria-labelledby="regularite">
      <h2 id="regularite" className="!text-[1.4rem]">
        Ta régularité
      </h2>
      <p className="mt-1 text-body">Semaine {weekRange(progress.days[0].date, progress.days[6].date)}</p>
      <WeekDays days={progress.days} />
      <p className="mt-3 text-body">
        {plural(progress.active_days, "jour actif", "jours actifs")} sur {progress.goal_days}
        {progress.achieved ? (
          <span className="text-success">, objectif atteint</span>
        ) : (
          `, encore ${missing}`
        )}
      </p>
      <p className="mt-1 text-sm text-mute">
        {progress.streak > 0 && `Série de ${plural(progress.streak, "semaine")}. `}
        {plural(progress.jokers_left, "joker")} ce mois-ci
        {progress.vacation && `, en pause jusqu'au ${day(progress.vacation.end)}`}.
      </p>

      {progress.history.length > 0 && <WeeksChart history={progress.history} />}

      <details className="mt-3">
        <summary className="py-1.5 text-sm text-accent-text hover:underline">Régler mon rythme</summary>
        <div className="mt-3 space-y-5">
          <WeeklyGoalForm days={progress.goal_days} />
          <div>
            <p className="font-semibold text-ink-deep">Examens ou vacances</p>
            <p className="mt-0.5 text-sm text-mute">La série se met en pause jusqu&apos;à 4 semaines, sans rien perdre.</p>
            <div className="mt-2">
              <VacationForm until={progress.vacation?.end ?? null} />
            </div>
          </div>
        </div>
      </details>
    </section>
  );
}

/* ---------- Prochains badges ---------- */

function NextBadges({ badges }: { badges: BadgeProgress[] }) {
  return (
    <section aria-labelledby="prochains-badges">
      <h2 id="prochains-badges">Prochains badges</h2>
      {badges.length === 0 ? (
        <p className="mt-2 text-body">Tu as tous les badges qui se mesurent. Bravo.</p>
      ) : (
        <ul className="mt-3 divide-y divide-hairline border-b border-hairline">
          {badges.map((badge) => (
            <li key={badge.slug} className="flex items-center gap-5 py-4">
              <BadgeMedal slug={badge.slug} size={48} locked />
              <span className="min-w-0 flex-1">
                <span className="block font-semibold text-ink-deep">{badge.name}</span>
                <span className="block text-body">{badge.criterion}</span>
              </span>
              <span className="shrink-0 text-right tabular-nums text-body">
                {badge.done} / {badge.target}
                <ProgressBar done={badge.done} target={badge.target} className="mt-1 !block !w-20" />
              </span>
            </li>
          ))}
        </ul>
      )}
      <p className="mt-3">
        <Link href="/badges" className="lien">
          Tous les badges
        </Link>
      </p>
    </section>
  );
}

/* ---------- Page ---------- */

export default async function ProgressPage() {
  let data;
  try {
    const [progress, topics, me] = await Promise.all([fetchProgress(), fetchTopics(), fetchMe()]);
    data = { progress, topics, starter: me && (await starterExercise(me, progress)) };
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const { progress, topics, starter } = data;
  if (!progress) redirect("/connexion?suivant=/progression");

  return (
    <div className="page-wide">
      <h1>Ma progression</h1>
      <Summary progress={progress} />
      <NextStep progress={progress} starter={starter} />
      <SideColumn label="Ta régularité" className="max-xl:mt-12">
        <Regularity progress={progress} />
      </SideColumn>

      <div className="mt-16 space-y-16">
        <Copies progress={progress} />
        <Chapters skills={progress.skills} />
        <NextBadges badges={progress.next_badges} />
        <Goals progress={progress} topics={chaptersOf(topics)} />
      </div>

      <details className="mt-16 text-body">
        <summary className="py-1.5 text-accent-text hover:underline">Comment sont calculés ces chiffres ?</summary>
        <div className="mt-3 max-w-[70ch] space-y-2">
          <p>
            <span className="font-semibold text-ink-deep">Jour actif.</span> Une tentative de solution, une relecture ou 15 minutes de
            chronomètre ; une simple connexion ne compte pas. La série est hebdomadaire : tu choisis combien de jours
            par semaine. Deux jokers par mois protègent ta série quand une semaine est manquée. La régularité rapporte
            des badges, jamais de points.
          </p>
          <p>
            <span className="font-semibold text-ink-deep">Maîtrise d&apos;un chapitre.</span> La moyenne des difficultés de tes 5
            exercices réussis les plus difficiles, une case vide comptant 0 : cinq exercices de difficulté 3 donnent
            3. L&apos;exercice proposé vise un cran au-dessus. Cette carte n&apos;est visible que par toi.
          </p>
          <p>
            <span className="font-semibold text-ink-deep">Niveau de contributeur.</span> Il suit tes points sur une courbe quadratique :
            20 points pour le niveau 2, 1 620 pour le 10, 16 820 pour le 30.
          </p>
        </div>
      </details>
    </div>
  );
}
