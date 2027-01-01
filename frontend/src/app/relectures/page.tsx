import type { Metadata } from "next";
import Link from "@/components/Link";
import { redirect } from "next/navigation";

import { ReviewForm, VolunteerButton } from "@/components/ContributionForms";
import { CopyPhotoList, ExpectedAnswer } from "@/components/CopyPhotos";
import { EnonceDefi } from "@/components/EnonceDefi";
import { primaryButtonClass } from "@/components/Form";
import { Banniere, PageFigure } from "@/components/MathFigure";
import { MathMarkdown } from "@/components/MathMarkdown";
import { MathText } from "@/components/MathText";
import { PageIntro } from "@/components/PageIntro";
import { Loupe, Poste, type Vue } from "@/components/Poste";
import { ReportButton } from "@/components/ReportButton";
import { PastilleChapitre, Signe } from "@/components/Signe";
import { Tag } from "@/components/Tag";
import { Verdict } from "@/components/Verdict";
import {
  type DecidedSolution,
  type OpenSolution,
  type ReviewDone,
  type ReviewTask,
  type Reviewer,
  type Topic,
  canReview,
  fetchDecidedSolutions,
  fetchMe,
  fetchOpenSolutions,
  fetchReviewTasks,
  fetchReviewer,
  fetchTopics,
} from "@/lib/api";
import { figureFor } from "@/lib/figures";
import { AI_USAGE_BADGES, dateFormat, dueLabel, plural, timeLeft } from "@/lib/labels";
import { PRESSE } from "@/lib/relectures";
import { type Chapitre, chapitreParmi } from "@/lib/signes";

export const metadata: Metadata = { title: "Relectures", robots: { index: false } };

// Niveau Expert : il évalue les réponses aux questions de compréhension.
const EXPERT_TRUST_LEVEL = 3;
const MODERATOR_TRUST_LEVEL = 4;
// Au-delà, une copie attend trop : l'équipe est prévenue.
const LATE_HOURS = 72;

const hoursLeft = (iso: string, now: Date) => (new Date(iso).getTime() - now.getTime()) / 3_600_000;

function waiting(hours: number) {
  if (hours < 1) return "moins d'une heure";
  if (hours < 24) return `${hours}\u00a0h`;
  return plural(Math.floor(hours / 24), "jour");
}

const isLate = (item: OpenSolution) => item.waiting_hours >= LATE_HOURS || item.short_staffed;

const VERDICT_LABELS: Record<ReviewDone["verdict"], string> = {
  correcte: "Correcte",
  lacunes: "Correcte avec lacunes",
  incorrecte: "Incorrecte",
};

/** Le chapitre d'une copie, à sa craie : son signe en vignette, sinon son niveau. */
function Vignette({ chapitre, level }: { chapitre: Chapitre | null; level: string }) {
  return (
    <span aria-hidden="true" data-craie={chapitre ?? undefined} className="vignette">
      {chapitre ? <Signe chapitre={chapitre} /> : level}
    </span>
  );
}

/** Où en est une copie déjà décidée, et ce que change le verdict de l'équipe. */
const DEJA: Partial<Record<DecidedSolution["status"], { etat: string; effet: string }>> = {
  validated: { etat: "Déjà validée", effet: "Si tu la juges incorrecte, elle est à reprendre et ses points sont repris." },
  needs_work: { etat: "Déjà renvoyée à reprendre", effet: "Si tu la juges correcte, elle est validée et ses points sont accordés." },
};

/** Une copie dans la file : son chapitre, son titre, et le temps qu'il reste. */
function QueueRow({ task, chapitre, now }: { task: ReviewTask; chapitre: Chapitre | null; now: Date }) {
  const hours = task.due_at ? hoursLeft(task.due_at, now) : null;
  const presse = hours !== null && hours < PRESSE;
  const late = hours !== null && hours < 0;
  return (
    <>
      <Vignette chapitre={chapitre} level={task.primary_level} />
      <span className="poste-nom font-titre">
        <MathText>{task.exercise_title}</MathText>
      </span>
      <span className={`poste-note ${presse ? "font-semibold text-accent-text" : ""}`}>
        <span className="poste-detail">{task.primary_level}, {task.due_at && !late ? "reste " : ""}</span>
        {task.due_at ? (timeLeft(task.due_at, now) ?? "échéance passée") : "sans échéance"}
      </span>
    </>
  );
}

/** Une liste dans la file : combien elle compte de lignes, son nom, et ce qu'il faut en savoir. */
function ListRow({ label, count, note, alert = false }: { label: string; count: number; note?: string; alert?: boolean }) {
  return (
    <>
      <span className="vignette font-titre">{count}</span>
      <span className="poste-nom poste-nom-liste">{label}</span>
      {note && <span className={`poste-note poste-detail ${alert ? "font-semibold text-accent-text" : ""}`}>{note}</span>}
    </>
  );
}

/** La copie ; à côté, l'énoncé, le résultat attendu, le verdict et le commentaire. */
function Correction({ task, chapitre, more, now }: { task: ReviewTask; chapitre: Topic | null; more: boolean; now: Date }) {
  const aiBadge = AI_USAGE_BADGES[task.ai_usage];
  const due = task.due_at && dueLabel(task.due_at, now);
  const pages = task.solution_photos.length;
  const deja = DEJA[task.solution_status];
  return (
    <section aria-labelledby={`copie-${task.id}`} className="poste-correction">
      <header className="poste-titre">
        <h2 id={`copie-${task.id}`}>
          <MathText>{task.exercise_title}</MathText>
        </h2>
        <p className="flex flex-wrap items-center gap-2 text-sm text-mute">
          {chapitre && <PastilleChapitre>{chapitre.name}</PastilleChapitre>}
          <span className="etiquette">{task.primary_level}</span>
          {pages > 1 && <span className="etiquette">{pages} pages</span>}
          {aiBadge && <Tag>{aiBadge}</Tag>}
        </p>
      </header>
      <div className="poste-enonce">
        {task.challenge ? (
          <EnonceDefi statement={task.exercise_statement} />
        ) : (
          <div className="text-ink-deep">
            <p className="text-sm text-mute">Énoncé</p>
            <MathMarkdown>{task.exercise_statement}</MathMarkdown>
          </div>
        )}
        <Link href={`/exercices/${task.exercise_id}`} className="lien mt-1.5 inline-block text-sm">
          Voir la page de l&apos;exercice
        </Link>
      </div>
      <Loupe>
        <CopyPhotoList photos={task.solution_photos} large />
        {task.solution_body && (
          <div className="p-5">
            <MathMarkdown>{task.solution_body}</MathMarkdown>
          </div>
        )}
      </Loupe>
      <div className="poste-marge">
        <ExpectedAnswer value={task.expected_answer} latex={task.expected_latex} />
        {deja && (
          <p className="mb-5 max-w-[56ch] text-sm text-body">
            <strong className="font-semibold text-ink-deep">{deja.etat}.</strong> {deja.effet}
          </p>
        )}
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
function OpenList({ open, team, topics }: { open: OpenSolution[]; team: boolean; topics: Topic[] }) {
  return (
    <section aria-labelledby="ouvertes" className="poste-liste">
      <header className="poste-titre">
        <h2 id="ouvertes">{team ? "Copies en attente" : "Relire une copie de plus"}</h2>
        <p className="max-w-[43ch] text-body">
          {team
            ? "Les plus anciennes d'abord. Ta relecture décide seule si la copie est validée ou à reprendre."
            : "Ces copies attendent leurs relecteurs. Ta relecture s'ajoute aux trois qui sont tirées au sort."}
        </p>
      </header>
      <ul>
        {open.map((item) => (
          <li key={item.solution_id}>
            <Vignette chapitre={chapitreParmi(topics, item.topics)} level={item.primary_level} />
            <div>
              <h3>
                <MathText>{item.exercise_title}</MathText>
              </h3>
              <p>
                <span className="etiquette">{item.primary_level}</span>
                <span>
                  {item.reviews_done} avis sur {item.reviews_expected}
                </span>
                <span className={isLate(item) ? "font-semibold text-accent-text" : ""}>
                  {item.short_staffed ? "il manque des relecteurs" : `attend depuis ${waiting(item.waiting_hours)}`}
                </span>
              </p>
            </div>
            <VolunteerButton solutionId={item.solution_id} label={team ? "Corriger" : "Je relis"} />
          </li>
        ))}
      </ul>
    </section>
  );
}

/** Pour l'équipe : une copie se corrige encore une fois décidée. */
function DecidedList({ decided, topics }: { decided: DecidedSolution[]; topics: Topic[] }) {
  return (
    <section aria-labelledby="decidees" className="poste-liste">
      <header className="poste-titre">
        <h2 id="decidees">Copies déjà décidées</h2>
        <p className="max-w-[43ch] text-body">
          Les dernières copies validées ou renvoyées à reprendre. Si tu n&apos;es pas d&apos;accord, corrige-les&nbsp;: ton
          verdict remplace la décision.
        </p>
      </header>
      <ul>
        {decided.map((item) => (
          <li key={item.solution_id}>
            <Vignette chapitre={chapitreParmi(topics, item.topics)} level={item.primary_level} />
            <div>
              <h3>
                <MathText>{item.exercise_title}</MathText>
              </h3>
              <p>
                <span className="etiquette">{item.primary_level}</span>
                <span>{item.status === "validated" ? "validée" : "à reprendre"}</span>
              </p>
            </div>
            <VolunteerButton solutionId={item.solution_id} label="Corriger" />
          </li>
        ))}
      </ul>
    </section>
  );
}

/** Mes dernières relectures, et ce que le groupe en a pensé. */
function DoneList({ reviewer: { done, judged, agreed, recent }, topics }: { reviewer: Reviewer; topics: Topic[] }) {
  return (
    <section aria-labelledby="rendues" className="poste-liste">
      <header className="poste-titre">
        <h2 id="rendues">Relectures rendues</h2>
        <p className="max-w-[43ch] text-body">
          Un avis confirmé, c&apos;est quand le groupe a jugé la copie comme toi : il rapporte des points.
          {judged > 0 && ` Tu en as ${agreed} sur ${plural(judged, "copie jugée", "copies jugées")}.`}
          {done > recent.length && ` Voici les ${recent.length} dernières.`}
        </p>
      </header>
      <ul>
        {recent.map((review) => (
          <li key={review.id}>
            <Vignette chapitre={chapitreParmi(topics, review.topics)} level={review.primary_level} />
            <div>
              <h3>
                <Link href={`/exercices/${review.exercise_id}`} className="hover:text-accent-text">
                  <MathText>{review.exercise_title}</MathText>
                </Link>
              </h3>
              <p>
                <span className="etiquette">{review.primary_level}</span>
                <span className={review.agreed ? "text-ink-deep" : ""}>
                  {review.agreed === null ? "pas encore jugée" : review.agreed ? "avis confirmé" : "avis différent"}
                </span>
                <span>le {dateFormat.format(new Date(review.submitted_at))}</span>
              </p>
            </div>
            <Verdict value={review.verdict}>{VERDICT_LABELS[review.verdict]}</Verdict>
          </li>
        ))}
      </ul>
    </section>
  );
}

function Rules() {
  return (
    <PageIntro id="relectures">
      L&apos;auteur reste anonyme, et tu ne vois pas les autres verdicts avant d&apos;avoir rendu le tien. Reste factuel
      et bienveillant. Sans réponse sous 72 heures, la copie passe à quelqu&apos;un d&apos;autre, sans pénalité.
    </PageIntro>
  );
}

export default async function ReviewsPage({ searchParams }: { searchParams: Promise<{ copie?: string }> }) {
  const [{ copie }, me, tasks, open, decided, reviewer, topics] = await Promise.all([
    searchParams,
    fetchMe(),
    fetchReviewTasks(),
    fetchOpenSolutions(),
    fetchDecidedSolutions(),
    fetchReviewer(),
    fetchTopics(),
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
  const late = open.filter((item) => item.waiting_hours >= LATE_HOURS).length;
  const { done = 0, judged = 0, agreed = 0, points = 0, recent = [] } = reviewer ?? {};
  const experts = (team || me.trust_level >= EXPERT_TRUST_LEVEL) && (
    <p>
      <Link href="/evaluations" className="lien">
        Réponses à évaluer
      </Link>
    </p>
  );
  // Le dessin en haut à droite : celui du chapitre de la copie ouverte.
  const dessin = (names: string[]) => <Banniere name={figureFor(topics, names) ?? "accueil"} className="poste-dessin" />;

  const vues: Vue[] = [
    ...queue.map((task) => {
      const chapitre = chapitreParmi(topics, task.topics);
      return {
        id: `${task.id}`,
        craie: chapitre,
        copie: {
          heures: task.due_at ? hoursLeft(task.due_at, now) : null,
          temps: task.due_at ? (timeLeft(task.due_at, now) ?? "Passée") : "",
        },
        ligne: <QueueRow task={task} chapitre={chapitre} now={now} />,
        dessin: dessin(task.topics),
        contenu: (
          <Correction
            task={task}
            chapitre={topics.find(({ slug }) => slug === chapitre) ?? null}
            more={queue.length > 1}
            now={now}
          />
        ),
      };
    }),
    ...(open.length > 0
      ? [
          {
            id: "attente",
            craie: null,
            ligne: (
              <ListRow
                label={team ? "Copies en attente" : "Relire une copie de plus"}
                count={open.length}
                note={team && late > 0 ? `${late} depuis plus de 3 jours` : undefined}
                alert
              />
            ),
            dessin: dessin(open[0].topics),
            contenu: <OpenList open={open} team={team} topics={topics} />,
          },
        ]
      : []),
    ...(decided.length > 0
      ? [
          {
            id: "decidees",
            craie: null,
            ligne: <ListRow label="Copies déjà décidées" count={decided.length} note="à corriger si besoin" />,
            dessin: dessin(decided[0].topics),
            contenu: <DecidedList decided={decided} topics={topics} />,
          },
        ]
      : []),
    ...(recent.length > 0
      ? [
          {
            id: "rendues",
            craie: null,
            ligne: (
              <ListRow
                label="Relectures rendues"
                count={done}
                note={points > 0 ? `${plural(points, "point")} ${points > 1 ? "gagnés" : "gagné"}` : undefined}
              />
            ),
            dessin: dessin(recent[0].topics),
            contenu: <DoneList reviewer={{ done, judged, agreed, points, recent }} topics={topics} />,
          },
        ]
      : []),
  ];

  if (vues.length === 0) {
    return (
      <>
        <PageFigure name="accueil" />
        <h1>Relectures</h1>
        <p className="mt-5 max-w-[48ch] text-lg text-body">
          Aucune copie à relire pour toi en ce moment. Une notification t&apos;annoncera la prochaine.
        </p>
        <Rules />
        {experts}
      </>
    );
  }
  return (
    <Poste
      vues={vues}
      demandee={copie ?? null}
      vide={team ? null : "Rien à relire. Une notification t'annoncera la prochaine copie."}
      tete={
        <>
          <h1>Relectures</h1>
          {queue.length > 0 && <p className="mt-1 text-mute">{plural(queue.length, "copie")} à relire</p>}
        </>
      }
      pied={
        <>
          <Rules />
          {experts}
        </>
      }
    />
  );
}
