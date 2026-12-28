import type { Metadata } from "next";
import Link from "next/link";
import { redirect } from "next/navigation";

import { ReviewForm, VolunteerButton } from "@/components/ContributionForms";
import { CopyPhotoList, ExpectedAnswer } from "@/components/CopyPhotos";
import { EnonceDefi } from "@/components/EnonceDefi";
import { primaryButtonClass } from "@/components/Form";
import { MathMarkdown } from "@/components/MathMarkdown";
import { MathText } from "@/components/MathText";
import { PageIntro } from "@/components/PageIntro";
import { Loupe, Poste, type Vue } from "@/components/Poste";
import { ProgressBar } from "@/components/ProgressBar";
import { ReportButton } from "@/components/ReportButton";
import { Tag } from "@/components/Tag";
import { Verdict } from "@/components/Verdict";
import {
  type OpenSolution,
  type ReviewDone,
  type ReviewTask,
  canReview,
  fetchMe,
  fetchOpenSolutions,
  fetchReviewTasks,
  fetchReviewer,
} from "@/lib/api";
import { AI_USAGE_BADGES, dateFormat, dueLabel, plural, timeLeft } from "@/lib/labels";

export const metadata: Metadata = { title: "Relectures", robots: { index: false } };

// Niveau Expert : il évalue les réponses aux questions de compréhension.
const EXPERT_TRUST_LEVEL = 3;
const MODERATOR_TRUST_LEVEL = 4;
// Au-delà, une copie attend trop : l'équipe est prévenue.
const LATE_HOURS = 72;
// Le temps donné pour rendre une relecture.
const REVIEW_HOURS = 72;
// Moins de 12 heures avant l'échéance : elle s'affiche en corail.
const SOON_HOURS = 12;

const hoursLeft = (iso: string, now: Date) => (new Date(iso).getTime() - now.getTime()) / 3_600_000;

function waiting(hours: number) {
  if (hours < 1) return "moins d'une heure";
  if (hours < 24) return `${hours}\u00a0h`;
  return plural(Math.floor(hours / 24), "jour");
}

type Figure = { value: string | number; label: string; alert?: boolean };

const isLate = (item: OpenSolution) => item.waiting_hours >= LATE_HOURS || item.short_staffed;

const VERDICT_LABELS: Record<ReviewDone["verdict"], string> = {
  correcte: "Correcte",
  lacunes: "Correcte avec lacunes",
  incorrecte: "Incorrecte",
};

/** Une copie dans la file : son titre, son niveau, le temps qu'il reste et ce qu'il en reste sur 72 h. */
function QueueRow({ task, now }: { task: ReviewTask; now: Date }) {
  const hours = task.due_at ? hoursLeft(task.due_at, now) : null;
  const soon = hours !== null && hours < SOON_HOURS;
  return (
    <>
      <span className="font-titre line-clamp-2 text-ink-deep">
        <MathText>{task.exercise_title}</MathText>
      </span>
      <span className="mt-auto flex items-baseline justify-between gap-3 pt-1 text-xs text-mute">
        {task.primary_level}
        <span className={`tabular-nums ${soon ? "font-semibold text-accent-text" : ""}`}>
          {task.due_at ? (timeLeft(task.due_at, now) ?? "échéance passée") : "sans échéance"}
        </span>
      </span>
      {hours !== null && (
        <ProgressBar done={Math.max(0, hours)} target={REVIEW_HOURS} accent={soon} className="mt-1.5 !block !h-0.5 !w-full" />
      )}
    </>
  );
}

/** Une liste dans la file : son nom et combien elle compte de lignes. */
function ListRow({ label, count }: { label: string; count: number }) {
  return (
    <span className="flex items-baseline justify-between gap-3">
      <span className="text-ink-deep">{label}</span>
      <span className="text-sm text-mute tabular-nums">{count}</span>
    </span>
  );
}

/** La copie sur sa table ; à côté, l'énoncé, le résultat attendu, le verdict et le commentaire. */
function Correction({ task, more, now }: { task: ReviewTask; more: boolean; now: Date }) {
  const aiBadge = AI_USAGE_BADGES[task.ai_usage];
  const due = task.due_at && dueLabel(task.due_at, now);
  return (
    <section aria-labelledby={`copie-${task.id}`} className="poste-correction">
      <Loupe
        pages={task.solution_photos.length}
        enonce={
          <>
            {task.challenge ? (
              <EnonceDefi statement={task.exercise_statement} />
            ) : (
              <div className="text-ink-deep">
                <p className="text-sm text-mute">Énoncé</p>
                <MathMarkdown>{task.exercise_statement}</MathMarkdown>
              </div>
            )}
            <Link href={`/exercices/${task.exercise_id}`} className="lien mt-2 inline-block text-sm">
              Voir la page de l&apos;exercice
            </Link>
          </>
        }
        titre={
          <div className="flex flex-wrap items-center gap-x-3 gap-y-1.5 lg:flex-nowrap">
            <h2 id={`copie-${task.id}`} className="!text-xl leading-snug lg:min-w-0 lg:truncate lg:!text-lg">
              <MathText>{task.exercise_title}</MathText>
            </h2>
            <span className="etiquette shrink-0">{task.primary_level}</span>
            {aiBadge && <Tag>{aiBadge}</Tag>}
          </div>
        }
      >
        <CopyPhotoList photos={task.solution_photos} large />
        {task.solution_body && (
          <div className="p-5">
            <MathMarkdown>{task.solution_body}</MathMarkdown>
          </div>
        )}
      </Loupe>
      <div className="poste-marge">
        <ExpectedAnswer value={task.expected_answer} latex={task.expected_latex} />
        <ReviewForm
          reviewId={task.id}
          more={more}
          due={task.due_at ? (due ? `À rendre ${due}` : "Échéance passée, bientôt confiée à quelqu'un d'autre") : undefined}
        />
        {/* Plagiat, IA non déclarée : le verdict ne le dit pas, un signalement si. */}
        <ReportButton target="solution" targetId={task.solution_id} canReportDuplicates={false} />
      </div>
    </section>
  );
}

/** Les copies que personne n'a fini de relire, les plus anciennes d'abord. */
function OpenTable({ open, team }: { open: OpenSolution[]; team: boolean }) {
  return (
    <section aria-labelledby="ouvertes" className="poste-tableau">
      <h2 id="ouvertes">{team ? "Copies en attente" : "Relire une copie de plus"}</h2>
      <p className="mt-1.5 max-w-[62ch] text-body">
        {team
          ? "Les plus anciennes d'abord. Ta relecture décide seule si la copie est validée ou à reprendre."
          : "Ces copies attendent leurs relecteurs. Ta relecture s'ajoute aux trois qui sont tirées au sort."}
      </p>
      <table>
        <thead>
          <tr>
            <th scope="col">Exercice</th>
            <th scope="col">Niveau</th>
            <th scope="col">Relectures</th>
            <th scope="col">Attend depuis</th>
            <th scope="col">
              <span className="sr-only">Relire</span>
            </th>
          </tr>
        </thead>
        <tbody>
          {open.map((item) => (
            <tr key={item.solution_id}>
              <td className="font-titre text-lg leading-snug text-ink-deep">
                <MathText>{item.exercise_title}</MathText>
              </td>
              <td>{item.primary_level}</td>
              <td className="tabular-nums">
                {item.reviews_done} <span className="md:hidden">{item.reviews_done > 1 ? "relectures" : "relecture"}</span> sur{" "}
                {item.reviews_expected}
                {item.short_staffed && <span className="block text-sm text-accent-text">Il manque des relecteurs</span>}
              </td>
              <td className={isLate(item) ? "font-semibold text-accent-text" : ""}>
                <span className="md:hidden">depuis </span>
                {waiting(item.waiting_hours)}
              </td>
              <td>
                <VolunteerButton solutionId={item.solution_id} label={team ? "Corriger" : "Je relis"} />
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

/** Mes dernières relectures, et ce que le groupe en a pensé. */
function DoneTable({ recent, done }: { recent: ReviewDone[]; done: number }) {
  return (
    <section aria-labelledby="rendues" className="poste-tableau">
      <h2 id="rendues">Relectures rendues</h2>
      <p className="mt-1.5 max-w-[62ch] text-body">
        Un avis confirmé, c&apos;est quand le groupe a jugé la copie comme toi : il rapporte des points.
        {done > recent.length && ` Voici les ${recent.length} dernières.`}
      </p>
      <table>
        <thead>
          <tr>
            <th scope="col">Exercice</th>
            <th scope="col">Niveau</th>
            <th scope="col">Ton verdict</th>
            <th scope="col">Le groupe</th>
            <th scope="col">Rendue le</th>
          </tr>
        </thead>
        <tbody>
          {recent.map((review) => (
            <tr key={review.id}>
              <td className="font-titre text-lg leading-snug">
                <Link href={`/exercices/${review.exercise_id}`} className="text-ink-deep hover:text-accent-text">
                  <MathText>{review.exercise_title}</MathText>
                </Link>
              </td>
              <td>{review.primary_level}</td>
              <td>
                <Verdict value={review.verdict}>{VERDICT_LABELS[review.verdict]}</Verdict>
              </td>
              <td>
                {review.agreed === null ? (
                  <span className="text-mute">Pas encore jugée</span>
                ) : review.agreed ? (
                  "Avis confirmé"
                ) : (
                  "Avis différent"
                )}
              </td>
              <td>
                <span className="md:hidden">Rendue le </span>
                {dateFormat.format(new Date(review.submitted_at))}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

export default async function ReviewsPage() {
  const [me, tasks, open, reviewer] = await Promise.all([
    fetchMe(),
    fetchReviewTasks(),
    fetchOpenSolutions(),
    fetchReviewer(),
  ]);
  if (!me) redirect("/connexion?suivant=/relectures");
  // Tout le monde relit, à condition d'avoir le niveau : il suffit de l'indiquer.
  if (!canReview(me) && tasks.length === 0) {
    return (
      <>
        <h1>Relectures</h1>
        <section aria-labelledby="devenir" className="panneau mt-10">
          <h2 id="devenir">Relis les copies des autres</h2>
          <p className="mt-2 max-w-[56ch] text-body">
            Tu peux relire les copies de ton niveau et en dessous.{" "}
            {me.email_verified
              ? "Indique ton niveau d'études pour être tiré au sort."
              : "Il faut d'abord confirmer ton adresse email."}
          </p>
          {me.email_verified && (
            <p className="mt-6">
              <Link href="/reglages#preferences" className={primaryButtonClass}>
                Choisir mon niveau
              </Link>
            </p>
          )}
        </section>
      </>
    );
  }

  // L'équipe du site : sa relecture vaut décision, et elle voit toutes les copies en attente.
  const team = me.is_staff || me.trust_level >= MODERATOR_TRUST_LEVEL;
  const now = new Date();
  // La plus urgente d'abord ; les relectures spontanées, sans échéance, à la fin.
  const queue = [...tasks].sort((a, b) => (a.due_at ?? "9").localeCompare(b.due_at ?? "9"));
  const next = queue[0]?.due_at ?? null;
  const late = open.filter((item) => item.waiting_hours >= LATE_HOURS).length;
  const { done = 0, judged = 0, agreed = 0, points = 0, recent = [] } = reviewer ?? {};

  const figures: (Figure | false | null)[] = [
    (queue.length > 0 || !team) && { value: queue.length, label: queue.length > 1 ? "copies à relire" : "copie à relire" },
    next !== null && {
      value: timeLeft(next, now) ?? "Passée",
      label: "prochaine échéance",
      alert: hoursLeft(next, now) < SOON_HOURS,
    },
    team && { value: open.length, label: open.length > 1 ? "copies en attente" : "copie en attente" },
    team && { value: late, label: "depuis plus de 3 jours", alert: late > 0 },
    { value: done, label: done > 1 ? "relectures rendues" : "relecture rendue" },
    !team && judged > 0 && { value: `${agreed} sur ${judged}`, label: agreed > 1 ? "avis confirmés" : "avis confirmé" },
    points > 0 && { value: points, label: points > 1 ? "points gagnés" : "point gagné" },
  ];

  const vues: Vue[] = [
    ...queue.map((task) => ({
      id: `${task.id}`,
      copie: true,
      ligne: <QueueRow task={task} now={now} />,
      contenu: <Correction task={task} more={queue.length > 1} now={now} />,
    })),
    ...(open.length > 0
      ? [
          {
            id: "attente",
            copie: false,
            ligne: <ListRow label={team ? "Copies en attente" : "Relire une copie de plus"} count={open.length} />,
            contenu: <OpenTable open={open} team={team} />,
          },
        ]
      : []),
    ...(recent.length > 0
      ? [
          {
            id: "rendues",
            copie: false,
            ligne: <ListRow label="Relectures rendues" count={done} />,
            contenu: <DoneTable recent={recent} done={done} />,
          },
        ]
      : []),
  ];

  return (
    <div className="poste page-wide">
      <header className="poste-tete">
        <h1>Relectures</h1>
        <dl>
          {figures.filter((figure) => figure !== null && figure !== false).map(({ value, label, alert }) => (
            <div key={label}>
              <dt>{label}</dt>
              <dd className={alert ? "text-accent-text" : "text-ink-deep"}>{value}</dd>
            </div>
          ))}
        </dl>
      </header>
      <div className="poste-regles">
        <PageIntro id="relectures">
          L&apos;auteur reste anonyme, et tu ne vois pas les autres verdicts avant d&apos;avoir rendu le tien. Reste
          factuel et bienveillant. Sans réponse sous 72 heures, la copie passe à quelqu&apos;un d&apos;autre, sans
          pénalité.
        </PageIntro>
        {(team || me.trust_level >= EXPERT_TRUST_LEVEL) && (
          <p>
            <Link href="/evaluations" className="lien">
              Réponses à évaluer
            </Link>
          </p>
        )}
      </div>
      {vues.length > 0 ? (
        <Poste vues={vues} vide={team ? null : "Rien à relire. Une notification t'annoncera la prochaine copie."} />
      ) : (
        <p className="poste-vide">Aucune copie à relire pour toi en ce moment. Une notification t&apos;annoncera la prochaine.</p>
      )}
    </div>
  );
}
