import type { Metadata } from "next";
import Link from "next/link";
import { redirect } from "next/navigation";

import { ReviewForm, VolunteerButton } from "@/components/ContributionForms";
import { ReportButton } from "@/components/ReportButton";
import { primaryButtonClass } from "@/components/Form";
import { CopyPhotoList, ExpectedAnswer } from "@/components/CopyPhotos";
import { EnonceDefi } from "@/components/EnonceDefi";
import { MathMarkdown } from "@/components/MathMarkdown";
import { Tag } from "@/components/Tag";
import { type ReviewTask, canReview, fetchMe, fetchOpenSolutions, fetchReviewTasks } from "@/lib/api";
import { AI_USAGE_BADGES, dueLabel, plural } from "@/lib/labels";
import { MathText } from "@/components/MathText";
import { PageIntro } from "@/components/PageIntro";

export const metadata: Metadata = { title: "Relectures", robots: { index: false } };

// Niveau Expert : il évalue les réponses aux questions de compréhension.
const EXPERT_TRUST_LEVEL = 3;
const MODERATOR_TRUST_LEVEL = 4;
// Au-delà, une copie attend trop : l'équipe est prévenue.
const LATE_HOURS = 72;
// Moins de 12 heures avant l'échéance : elle s'affiche en corail.
const SOON_MS = 12 * 3_600_000;

function waiting(hours: number) {
  if (hours < 1) return "depuis moins d'une heure";
  if (hours < 24) return `depuis ${hours} h`;
  const days = Math.floor(hours / 24);
  return `depuis ${days} jour${days > 1 ? "s" : ""}`;
}

/** L'exercice, son niveau et l'échéance. `title` : l'identifiant du titre, quand la copie est seule ;
 * dans une liste, l'en-tête est le bouton qui déplie la copie. */
function CopyHeading({ task, now, title }: { task: ReviewTask; now: Date; title?: string }) {
  const aiBadge = AI_USAGE_BADGES[task.ai_usage];
  const due = task.due_at && dueLabel(task.due_at, now);
  const soon = task.due_at !== null && new Date(task.due_at).getTime() - now.getTime() < SOON_MS;
  const name = <MathText>{task.exercise_title}</MathText>;
  // Dans le bouton d'une liste repliable, pas de bloc : un <span> suffit.
  const Box = title ? "div" : "span";
  return (
    <Box className="block sm:flex sm:flex-wrap sm:items-baseline sm:justify-between sm:gap-x-8">
      {title ? <h2 id={title}>{name}</h2> : <span className="font-titre block text-xl leading-snug text-ink-deep">{name}</span>}
      <span className="mt-2 block text-balance text-sm leading-7 text-body sm:mt-0">
        <span className="etiquette mr-2.5">{task.primary_level}</span>
        <span className={soon ? "font-semibold text-accent-text" : ""}>
          {!task.due_at
            ? "Sans échéance"
            : due
              ? `À rendre ${due}`
              : "Échéance passée, bientôt confiée à quelqu'un d'autre"}
        </span>
        {aiBadge && (
          <span className="ml-3">
            <Tag>{aiBadge}</Tag>
          </span>
        )}
      </span>
    </Box>
  );
}

/** L'énoncé, la copie, de quoi la corriger. Sur un ordinateur, la copie prend la gauche en grand ; le
 * verdict et le commentaire la suivent à droite pendant toute la lecture. */
function Correction({ task, more = false }: { task: ReviewTask; more?: boolean }) {
  return (
    <div className="correction page-wide">
      <div className="correction-enonce">
        <div className="text-lg">
          {task.challenge ? (
            <EnonceDefi statement={task.exercise_statement} />
          ) : (
            <MathMarkdown>{task.exercise_statement}</MathMarkdown>
          )}
        </div>
        <Link href={`/exercices/${task.exercise_id}`} className="lien mt-2 inline-block text-sm">
          Voir la page de l&apos;exercice
        </Link>
      </div>
      <div className="correction-copie">
        <CopyPhotoList photos={task.solution_photos} large />
        {task.solution_body && <MathMarkdown>{task.solution_body}</MathMarkdown>}
      </div>
      <div className="correction-marge">
        <ExpectedAnswer value={task.expected_answer} latex={task.expected_latex} />
        <ReviewForm reviewId={task.id} more={more} />
        {/* Plagiat, IA non déclarée : le verdict ne le dit pas, un signalement si. */}
        <ReportButton target="solution" targetId={task.solution_id} canReportDuplicates={false} />
      </div>
    </div>
  );
}

export default async function ReviewsPage() {
  const [me, tasks, open] = await Promise.all([fetchMe(), fetchReviewTasks(), fetchOpenSolutions()]);
  if (!me) redirect("/connexion?suivant=/relectures");
  // L'équipe du site : sa relecture vaut décision, et elle voit toutes les copies en attente.
  const team = me.is_staff || me.trust_level >= MODERATOR_TRUST_LEVEL;
  const reviewer = canReview(me);
  const now = new Date();
  const several = tasks.length > 1;
  // La plus urgente : la première échéance ; à défaut (relectures spontanées), la plus ancienne.
  const urgent =
    [...tasks].filter((task) => task.due_at).sort((a, b) => a.due_at!.localeCompare(b.due_at!))[0] ?? tasks[0];

  return (
    <>
      <h1>Relectures</h1>
      <PageIntro id="relectures">
        L&apos;auteur reste anonyme, et tu ne vois pas les autres verdicts avant d&apos;avoir rendu le tien. Reste
        factuel et bienveillant. Sans réponse sous 72 heures, la copie passe à quelqu&apos;un d&apos;autre, sans
        pénalité.
      </PageIntro>
      {team && (
        <p className="mt-4 max-w-[62ch] text-body">
          Tu fais partie de l&apos;équipe : ta relecture décide seule si la copie est validée ou à reprendre.
        </p>
      )}
      {(team || me.trust_level >= EXPERT_TRUST_LEVEL) && (
        <p className="mt-4">
          <Link href="/evaluations" className="lien">
            Évaluer les réponses aux questions de compréhension
          </Link>
        </p>
      )}

      {tasks.length === 0 ? (
        reviewer ? (
          <p className="mt-10 text-lg text-body">Aucune copie à relire pour toi en ce moment. Une notification t&apos;annoncera la prochaine.</p>
        ) : (
          // Tout le monde relit, à condition d'avoir le niveau : il suffit de l'indiquer.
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
        )
      ) : (
        <section aria-labelledby={several ? "a-relire" : `copie-${tasks[0].id}`} className="mt-10 max-w-[71.5rem]">
          {several ? (
            <>
              <h2 id="a-relire">{tasks.length} copies à relire</h2>
              {/* Une copie ouverte à la fois, la plus urgente : les autres se déplient au besoin. */}
              <div className="mt-4 divide-y divide-hairline border-y border-hairline">
                {tasks.map((task) => (
                  <details key={task.id} name="copie" open={task.id === urgent?.id}>
                    <summary className="grid grid-cols-[auto_minmax(0,1fr)] items-baseline py-4">
                      <CopyHeading task={task} now={now} />
                    </summary>
                    <div className="pt-2 pb-12">
                      <Correction task={task} more />
                    </div>
                  </details>
                ))}
              </div>
            </>
          ) : (
            <>
              <CopyHeading task={tasks[0]} now={now} title={`copie-${tasks[0].id}`} />
              <div className="mt-6">
                <Correction task={tasks[0]} />
              </div>
            </>
          )}
        </section>
      )}

      {reviewer && open.length > 0 && (
        <section aria-labelledby="ouvertes" className="mt-16">
          <h2 id="ouvertes">{team ? "Copies en attente" : "Relire une copie de plus"}</h2>
          <p className="mt-2 max-w-[62ch] text-body">
            {team
              ? "Toutes les copies en relecture, les plus anciennes d'abord. Corrige celles que les relecteurs tardent à relire."
              : "Ces copies attendent leurs relecteurs. Ta relecture s'ajoute aux trois qui sont tirées au sort."}
          </p>
            <ul className="mt-4 divide-y divide-hairline border-y border-hairline">
              {open.map((item) => {
                const late = item.waiting_hours >= LATE_HOURS || item.short_staffed;
                return (
                  <li key={item.solution_id} className="grid grid-cols-[minmax(0,1fr)_auto] items-center gap-x-6 py-3.5">
                    <div>
                      <p className="font-titre text-xl leading-snug text-ink-deep">
                        <MathText>{item.exercise_title}</MathText>
                      </p>
                      <p className="mt-0.5 text-sm text-mute">
                        {item.primary_level}, {plural(item.reviews_done, "relecture")} sur {item.reviews_expected},{" "}
                        <span className={late ? "font-semibold text-accent-text" : ""}>
                          en attente {waiting(item.waiting_hours)}
                          {item.short_staffed && ", il manque des relecteurs"}
                        </span>
                      </p>
                    </div>
                    <VolunteerButton solutionId={item.solution_id} label={team ? "Corriger" : "Je relis"} />
                  </li>
                );
              })}
            </ul>
        </section>
      )}
    </>
  );
}
