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
import { canReview, fetchMe, fetchOpenSolutions, fetchReviewTasks } from "@/lib/api";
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

export default async function ReviewsPage() {
  const [me, tasks, open] = await Promise.all([fetchMe(), fetchReviewTasks(), fetchOpenSolutions()]);
  if (!me) redirect("/connexion?suivant=/relectures");
  // L'équipe du site : sa relecture vaut décision, et elle voit toutes les copies en attente.
  const team = me.is_staff || me.trust_level >= MODERATOR_TRUST_LEVEL;
  const reviewer = canReview(me);
  const now = new Date();
  // La plus urgente : la première échéance ; à défaut (relectures spontanées), la plus ancienne.
  const urgent =
    [...tasks].filter((task) => task.due_at).sort((a, b) => a.due_at!.localeCompare(b.due_at!))[0] ?? tasks[0];

  return (
    <>
      <h1>Relectures</h1>
      <PageIntro id="relectures">
        L&apos;auteur reste anonyme et tu ne vois pas les autres verdicts avant d&apos;avoir rendu le
        tien. Une relecture tirée au sort est à rendre sous 72 heures. Passé ce délai, elle est confiée à
        quelqu&apos;un d&apos;autre, sans pénalité.
      </PageIntro>
      {team && (
        <p className="mt-4 max-w-[62ch] text-body">
          Tu fais partie de l&apos;équipe, ta relecture vaut décision. Dès que tu la rends, la copie est validée ou à
          reprendre, sans attendre les autres relecteurs.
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
          <p className="mt-10 text-lg text-body">Aucune copie à relire pour toi en ce moment.</p>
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
        <section aria-labelledby="a-relire" className="mt-12">
          <h2 id="a-relire">{plural(tasks.length, "copie")} à relire</h2>
          {/* Une copie ouverte à la fois, la plus urgente : les autres se déplient au besoin. */}
          <div className="mt-4 divide-y divide-hairline border-y border-hairline">
            {tasks.map((task) => {
              const aiBadge = AI_USAGE_BADGES[task.ai_usage];
              const soon = task.due_at !== null && new Date(task.due_at).getTime() - now.getTime() < SOON_MS;
              return (
                <details key={task.id} open={task.id === urgent?.id}>
                  <summary className="flex flex-wrap items-baseline gap-x-4 gap-y-1 py-4">
                    <span className="font-titre text-xl leading-snug text-ink-deep">
                      <MathText>{task.exercise_title}</MathText>
                    </span>
                    <span className="text-sm text-mute">{task.primary_level}</span>
                    <span className={`text-sm sm:ml-auto ${soon ? "font-semibold text-accent-text" : "text-body"}`}>
                      {!task.due_at
                        ? "Sans échéance"
                        : dueLabel(task.due_at, now)
                          ? `À rendre ${dueLabel(task.due_at, now)}`
                          : "Échéance passée, bientôt confiée à quelqu'un d'autre"}
                    </span>
                  </summary>
                  <div className="pb-8">
                    <div className="text-lg">
                      {task.challenge ? (
                        <EnonceDefi statement={task.exercise_statement} />
                      ) : (
                        <MathMarkdown>{task.exercise_statement}</MathMarkdown>
                      )}
                    </div>
                    <p className="mt-3">
                      <Link href={`/exercices/${task.exercise_id}`} className="lien text-sm">
                        Voir la page de l&apos;exercice
                      </Link>
                    </p>
                    <div className="panneau mt-6">
                      <h3 className="flex flex-wrap items-baseline gap-x-4">
                        La copie
                        {aiBadge && (
                          <span className="font-sans tracking-normal">
                            <Tag>{aiBadge}</Tag>
                          </span>
                        )}
                      </h3>
                      <CopyPhotoList photos={task.solution_photos} />
                      {task.solution_body && <MathMarkdown>{task.solution_body}</MathMarkdown>}
                      <ExpectedAnswer value={task.expected_answer} />
                    </div>
                    <div className="mt-8">
                      <ReviewForm reviewId={task.id} />
                    </div>
                    {/* Plagiat, IA non déclarée : le verdict ne le dit pas, un signalement si. */}
                    <div className="mt-6 flex justify-end">
                      <ReportButton target="solution" targetId={task.solution_id} canReportDuplicates={false} />
                    </div>
                  </div>
                </details>
              );
            })}
          </div>
        </section>
      )}

      {reviewer && (
        <section aria-labelledby="ouvertes" className="mt-16">
          <h2 id="ouvertes">{team ? "Copies en attente" : "Relire une copie de plus"}</h2>
          <p className="mt-2 max-w-[62ch] text-body">
            {team
              ? "Toutes les copies en relecture, les plus anciennes d'abord. Corrige celles que les relecteurs tardent à relire."
              : "Ces copies attendent leurs relecteurs. Ta relecture s'ajoute aux trois qui sont tirées au sort."}
          </p>
          {open.length === 0 ? (
            <p className="mt-4 text-mute">Aucune pour l&apos;instant.</p>
          ) : (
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
          )}
        </section>
      )}
    </>
  );
}
