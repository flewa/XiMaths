import type { Metadata } from "next";
import Link from "next/link";
import { notFound, permanentRedirect } from "next/navigation";

import {
  ReviseSolution,
  SolutionForm,
  VoteButton,
} from "@/components/ContributionForms";
import { VerifyEmailNotice } from "@/components/AccountControls";
import { Avatar } from "@/components/Avatar";
import { BadgeMedal } from "@/components/BadgeMedal";
import { CopyPhotoList } from "@/components/CopyPhotos";
import { Discussion } from "@/components/Discussion";
import { ExerciseShare, ReadBeacon } from "@/components/ExerciseShare";
import { ApiUnavailable, Difficulty, License, logApiError } from "@/components/ExerciseMeta";
import { ExerciseList } from "@/components/ExerciseList";
import { primaryButtonClass, secondaryButtonClass } from "@/components/Form";
import { HideWhileVisible } from "@/components/HideWhileVisible";
import { Icon } from "@/components/Icon";
import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { SideColumn } from "@/components/SideColumn";
import { PageFigure } from "@/components/MathFigure";
import { MathMarkdown } from "@/components/MathMarkdown";
import { ModelCandidates, ModelConsent, ModelCopyPanel } from "@/components/ModelCopy";
import { ReportButton } from "@/components/ReportButton";
import { Tag } from "@/components/Tag";
import { Trail } from "@/components/Texts";
import {
  fetchExercise,
  fetchMe,
  fetchMessages,
  fetchModelCandidates,
  fetchModelCopy,
  fetchMySolutions,
  fetchRelated,
  fetchTopics,
  fetchCourseNotes,
  fetchDemonstrations,
  nullOnError,
  type AuthorReview,
  type CourseNoteSummary,
  type DiscussionMessage,
  type ExerciseDetail,
  type ExerciseStats,
  type ExerciseSummary,
  type Me,
  type MemberRef,
  type ModelCandidate,
  type ModelCopy,
  type MySolution,
  type Topic,
} from "@/lib/api";
import { aboutTopics, courseNotePath, demonstrationPath } from "@/lib/course-notes";
import { SOLUTION_STATUS_LABELS, dateFormat } from "@/lib/labels";
import { figureChapter } from "@/lib/figures";
import { excerpt } from "@/lib/seo";
import { chapterPath, levelPath, ofChapter } from "@/lib/seo-pages";
import { SHARE_IMAGE, SITE_URL } from "@/lib/site";
import { insecables } from "@/lib/typography";
import { MathText } from "@/components/MathText";

type Props = { params: Promise<{ id: string }> };

// À côté de l'énoncé, chaque fait a son libellé ; sur une ligne de téléphone, il se comprend seul.
const fact = "text-mute max-xl:sr-only";

// La colonne de lecture ; seule la liste des exercices proches prend toute la largeur.
const reading = "max-w-[48rem]";
const section = `${reading} mt-14 sm:mt-20`;
const sectionTitle = "mb-4";

/** Pourquoi le visiteur ne peut pas voter pour ce contenu, ou null s'il le peut. */
function voteBlocker(me: Me | null, author: string | null) {
  if (!me) return "Connecte-toi pour voter.";
  if (!me.email_verified) return "Confirme ton adresse email pour voter.";
  if (me.username === author) return "On ne vote pas pour sa propre contribution.";
  return null;
}

// Signaler un doublon est un droit du niveau Relecteur.
const REVIEWER_TRUST_LEVEL = 2;
const MODERATOR_TRUST_LEVEL = 4;

/** Bouton « Signaler », pour un membre vérifié et sur le contenu des autres seulement. */
function Report({ me, author, ...target }: { me: Me | null; author: string | null } & Omit<
  React.ComponentProps<typeof ReportButton>,
  "canReportDuplicates"
>) {
  if (!me?.email_verified || me.username === author) return null;
  return <ReportButton {...target} canReportDuplicates={me.trust_level >= REVIEWER_TRUST_LEVEL} />;
}

// Longueur qu'un moteur affiche pour une description.
const DESCRIPTION_MAX = 158;

/** « exercice de séries entières » : la notion d'abord, plus précise que le chapitre. */
function kindOf(exercise: ExerciseSummary) {
  const subject = exercise.notions[0] ?? exercise.topics[0];
  return subject ? `exercice ${ofChapter(subject)}` : "exercice de maths";
}

/** « Exercice de séries entières, niveau L2, MP, PSI. Déterminer le rayon… 2 indications. » */
function describe(exercise: ExerciseDetail) {
  const kind = kindOf(exercise);
  const head = `${kind.charAt(0).toUpperCase()}${kind.slice(1)}, niveau ${exercise.levels.join(", ")}. `;
  const hints = exercise.hints.length;
  const tail = hints > 0 ? ` ${hints} indication${hints > 1 ? "s" : ""} pour avancer.` : "";
  return `${head}${excerpt(exercise.statement, Math.max(60, DESCRIPTION_MAX - head.length - tail.length))}${tail}`;
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { id } = await params;
  const exercise = await fetchExercise(id).catch(nullOnError);
  if (!exercise) return { title: "Exercice" };
  const description = describe(exercise);
  // Un doublon fusionné reste lisible, mais l'adresse de référence est celle du canonique.
  const canonical = `/exercices/${exercise.merged_into ?? exercise.id}`;
  // « Intégrales de Wallis : exercice de calcul intégral (MPSI) » : ce que l'élève tape.
  const title = `${exercise.title_text} : ${kindOf(exercise)} (${exercise.primary_level})`;
  return {
    title,
    description,
    alternates: { canonical },
    openGraph: { title: exercise.title_text, description, type: "article", url: canonical },
  };
}

/** Ressource pédagogique schema.org : niveaux, chapitres, licence, auteur. Google n'en tire
 * plus de résultat enrichi pour les exercices depuis 2026, mais d'autres moteurs la lisent. */
function exerciseData(exercise: ExerciseDetail, topics: Topic[]) {
  const url = `${SITE_URL}/exercices/${exercise.id}`;
  return {
    "@context": "https://schema.org",
    "@type": "LearningResource",
    name: exercise.title_text,
    description: excerpt(exercise.statement),
    url,
    inLanguage: "fr",
    learningResourceType: "Exercice",
    educationalLevel: exercise.levels,
    about: [...exercise.topics, ...exercise.notions].map((name) => {
      const topic = topics.find((item) => item.name === name);
      return { "@type": "Thing", name, ...(topic ? { url: `${SITE_URL}${chapterPath(topic.slug)}` } : {}) };
    }),
    isAccessibleForFree: true,
    license: "https://creativecommons.org/licenses/by-sa/4.0/",
    datePublished: exercise.published_at,
    ...(exercise.author ? { author: { "@type": "Person", name: exercise.author } } : {}),
    publisher: { "@type": "Organization", name: "XiMaths", url: SITE_URL },
  };
}

/** Fil d'Ariane pour les moteurs : chapitre puis notion quand l'exercice en a une,
 * sinon son niveau. */
function trail(exercise: ExerciseDetail, topics: Topic[]): [string, string][] {
  const notion = topics.find((topic) => topic.name === exercise.notions[0] && topic.parent);
  const chapter = notion ? topics.find((topic) => topic.slug === notion.parent) : undefined;
  const middle: [string, string][] =
    notion && chapter
      ? [
          [chapter.name, chapterPath(chapter.slug)],
          [notion.name, chapterPath(notion.slug)],
        ]
      : [[exercise.primary_level, levelPath(exercise.primary_level)]];
  return [["Accueil", "/"], ...middle, [exercise.title_text, `/exercices/${exercise.id}`]];
}

export default async function ExercisePage({ params }: Props) {
  const { id } = await params;
  let exercise: ExerciseDetail | null;
  let me: Me | null;
  let topics: Topic[];
  let related: ExerciseSummary[];
  let mySolutions: MySolution[] = [];
  let messages: DiscussionMessage[];
  let modelCopy: ModelCopy | null;
  let candidates: ModelCandidate[] = [];
  let courseNotes: CourseNoteSummary[];
  let proofs: CourseNoteSummary[];
  try {
    [exercise, me, topics, related, messages, modelCopy, courseNotes, proofs] = await Promise.all([
      fetchExercise(id),
      fetchMe(),
      fetchTopics(),
      fetchRelated(Number(id)),
      fetchMessages(Number(id)),
      fetchModelCopy(Number(id)),
      // Le cours de la notion, à côté de l'exercice : sans lui, la page ne vit pas.
      fetchCourseNotes().catch(() => []),
      fetchDemonstrations().catch(() => []),
    ]);
    if (exercise && me) mySolutions = await fetchMySolutions(exercise.id);
    // L'équipe choisit la copie modèle depuis la page de l'exercice.
    if (exercise && me && (me.is_staff || me.trust_level >= MODERATOR_TRUST_LEVEL)) {
      candidates = await fetchModelCandidates(exercise.id);
    }
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  if (!exercise) notFound();
  // Doublon fusionné : son adresse redirige vers l'exercice canonique, qui a repris ses solutions.
  if (exercise.merged_into) permanentRedirect(`/exercices/${exercise.merged_into}`);

  const pending = mySolutions.some((s) => s.status === "under_review");
  // Les notions de l'exercice d'abord, plus précises que ses chapitres.
  const topicSlugs = [...exercise.notions, ...exercise.topics]
    .map((name) => topics.find((topic) => topic.name === name)?.slug)
    .filter((slug): slug is string => Boolean(slug));
  const lessons = aboutTopics(courseNotes, topicSlugs).slice(0, 3);
  const theorems = aboutTopics(proofs, topicSlugs).slice(0, 3);

  return (
    <article className="page-wide">
      <PageFigure name={figureChapter(topics, [...exercise.topics, ...exercise.notions])} />
      <div className={reading}>
        <Trail items={[{ href: "/exercices", label: "Tous les exercices" }]} />
        <h1>
          <MathText>{exercise.title}</MathText>
        </h1>
      </div>
      <JsonLd data={exerciseData(exercise, topics)} />
      <JsonLd data={breadcrumb(trail(exercise, topics))} />
      <ReadBeacon exerciseId={exercise.id} member={Boolean(me)} />

      {/* Pour qui, combien c'est dur, de qui, et l'action de la page : à côté de l'énoncé, en vue
          pendant toute la lecture. Sur téléphone, en une ligne sous le titre, pour que l'énoncé
          commence dans le premier écran. */}
      <SideColumn label="À propos de l'exercice" className="mt-5">
        <div className="xl:panneau xl:!p-7">
          <dl className="flex flex-wrap items-center gap-x-4 gap-y-1 xl:block xl:space-y-5">
            <div>
              <dt className={fact}>Niveaux</dt>
              <dd className="flex flex-wrap gap-x-3">
                {exercise.levels.map((code) => (
                  <Link key={code} href={levelPath(code)} className="inline-flex min-h-7 items-center text-ink-deep hover:text-accent-text">
                    {code}
                  </Link>
                ))}
              </dd>
            </div>
            <div>
              <dt className={fact}>Difficulté</dt>
              <dd className="xl:mt-0.5">
                <Difficulty value={exercise.difficulty} short />
              </dd>
            </div>
            {exercise.topics.length + exercise.notions.length > 0 && (
              <div>
                <dt className={fact}>{exercise.topics.length + exercise.notions.length > 1 ? "Chapitres" : "Chapitre"}</dt>
                <dd className="flex flex-wrap gap-x-3 xl:block">
                  {[...exercise.topics, ...exercise.notions].map((name) => {
                    const topic = topics.find((item) => item.name === name);
                    return topic ? (
                      <Link key={name} href={chapterPath(topic.slug)} className="flex min-h-7 items-center text-ink-deep hover:text-accent-text">
                        {name}
                      </Link>
                    ) : (
                      <span key={name}>{name}</span>
                    );
                  })}
                </dd>
              </div>
            )}
            {/* Sur petit écran, l'auteur est présenté plus bas. */}
            {exercise.author && (
              <div className="max-xl:hidden">
                <dt className={fact}>Proposé par</dt>
                <dd>
                  <Link
                    href={`/membres/${encodeURIComponent(exercise.author)}`}
                    className="inline-flex min-h-7 items-center gap-2 text-ink-deep hover:text-accent-text"
                  >
                    {exercise.author_profile && <Avatar avatar={exercise.author_profile.avatar} size={24} />}
                    {exercise.author}
                  </Link>
                </dd>
              </div>
            )}
          </dl>
          <HideWhileVisible target="ta-solution">
            <p className="mt-5 xl:mt-8">
              <a href="#ta-solution" className={`${pending ? secondaryButtonClass : primaryButtonClass} xl:w-full`}>
                {!pending && <Icon name="camera" size={18} />}
                {pending ? "Copie en relecture" : "Envoyer ma copie"}
              </a>
            </p>
          </HideWhileVisible>
        </div>
      </SideColumn>

      {/* L'énoncé est la page : la plus grande taille de texte courant du site. */}
      <section aria-labelledby="enonce" className={`${reading} mt-9 text-lg leading-[1.7] text-ink-deep sm:mt-12`}>
        <h2 id="enonce" className="sr-only">
          Énoncé
        </h2>
        <MathMarkdown>{exercise.statement}</MathMarkdown>
      </section>

      {exercise.hints.length > 0 && (
        <section aria-labelledby="indications" className={section}>
          <h2 id="indications" className={sectionTitle}>
            Indications
          </h2>
          {exercise.hints.map((hint, index) => (
            <details key={index} className="border-b border-hairline py-2.5 first-of-type:border-t">
              <summary className="py-1.5 font-semibold text-accent-text">Indication {index + 1}</summary>
              <div className="pb-2">
                <MathMarkdown>{hint}</MathMarkdown>
              </div>
            </details>
          ))}
        </section>
      )}

      {lessons.length + theorems.length > 0 && (
        <section aria-labelledby="cours" className={section}>
          <h2 id="cours" className={sectionTitle}>
            Revoir le cours
          </h2>
          <ul>
            {lessons.map((note) => (
              <li key={note.slug} className="py-1.5">
                Cours&nbsp;:{" "}
                <Link href={courseNotePath(note.slug)} className="lien">
                  {insecables(note.title)}
                </Link>
              </li>
            ))}
            {theorems.map((proof) => (
              <li key={proof.slug} className="py-1.5">
                Démonstration&nbsp;:{" "}
                <Link href={demonstrationPath(proof.slug)} className="lien">
                  {insecables(proof.title)}
                </Link>
              </li>
            ))}
          </ul>
        </section>
      )}

      <section id="ta-solution" aria-labelledby="ta-solution-titre" className={`${section} scroll-mt-20`}>
        <h2 id="ta-solution-titre" className={sectionTitle}>
          Ta solution
        </h2>
        <ExerciseStatsLine stats={exercise.stats} />
        {!me ? (
          <SignupInvite exerciseId={exercise.id} />
        ) : !me.email_verified ? (
          <div className="mt-3">
            <VerifyEmailNotice email={me.email} action="envoyer ta copie" />
          </div>
        ) : (
          <>
            {mySolutions.map((solution) => (
              <MySolutionCard key={solution.id} solution={solution} exerciseId={exercise.id} />
            ))}
            {!pending && (
              <>
                <SolutionForm exerciseId={exercise.id} />
                <p className="mt-6">
                  Tu préfères une vraie épreuve ?{" "}
                  <Link href={`/exercices/${exercise.id}/chrono`} className="lien">
                    S&apos;entraîner en temps limité
                  </Link>
                </p>
              </>
            )}
          </>
        )}
      </section>

      {/* Après la copie, pas avant : voter et partager viennent une fois l'exercice lu. */}
      <div className={`${reading} mt-14 flex flex-wrap items-center gap-3 border-t border-hairline pt-6`}>
        <span className="text-body">Cet exercice t&apos;a été utile ?</span>
        <VoteButton
          path={`/exercises/${exercise.id}/vote`}
          count={exercise.votes}
          disabledReason={voteBlocker(me, exercise.author)}
        />
        <ExerciseShare
          url={`${SITE_URL}/exercices/${exercise.id}`}
          title={exercise.title_text}
          image={`${SITE_URL}${SHARE_IMAGE.url}`}
        />
      </div>

      {exercise.variants.length > 0 && (
        <section aria-labelledby="variantes" className={section}>
          <h2 id="variantes" className={sectionTitle}>
            Variantes
          </h2>
          <ul className="mt-3 space-y-1">
            {exercise.variants.map((variant) => (
              <li key={variant.id}>
                <Link href={`/exercices/${variant.id}`} className="lien">
                  <MathText>{variant.title}</MathText>
                </Link>
              </li>
            ))}
          </ul>
        </section>
      )}

      {(modelCopy?.exists || candidates.length > 0) && (
        <section id="copie-modele" aria-labelledby="copie-modele-titre" className={`${section} scroll-mt-20`}>
          <h2 id="copie-modele-titre" className={sectionTitle}>
            Copie modèle
          </h2>
          {modelCopy?.exists ? (
            <ModelCopyPanel exerciseId={exercise.id} initial={modelCopy} />
          ) : (
            <p className="mt-3 text-body">Pas encore de copie modèle pour cet exercice.</p>
          )}
          {candidates.length > 0 && <ModelCandidates initial={candidates} />}
        </section>
      )}

      <section id="discussion" aria-labelledby="discussion-titre" className={`${section} scroll-mt-20`}>
        <Discussion exerciseId={exercise.id} initial={messages} viewer={me ? { verified: me.email_verified, email: me.email } : null} />
      </section>

      {exercise.author_profile && <AuthorCard author={exercise.author_profile} />}

      {related.length > 0 && (
        <section aria-labelledby="proches" className="mt-16 sm:mt-24">
          <h2 id="proches" className={sectionTitle}>
            Exercices proches
          </h2>
          <ExerciseList exercises={related} />
        </section>
      )}

      <div className="mt-14 flex flex-wrap items-start justify-between gap-x-4 gap-y-2">
        <p className="text-sm text-body">
          {exercise.source_reference ? `Source : ${exercise.source_reference}. ` : ""}
          Licence <License code={exercise.license} />.
        </p>
        <Report me={me} author={exercise.author} target="exercise" targetId={exercise.id} />
      </div>
    </article>
  );
}

/** Le visiteur qui veut envoyer sa copie n'a souvent pas encore de compte : on le lui propose
 * en premier, et on le ramène ici une fois inscrit. */
function SignupInvite({ exerciseId }: { exerciseId: number }) {
  const back = encodeURIComponent(`/exercices/${exerciseId}#ta-solution`);
  return (
    <div className="panneau mt-6">
      <p className="max-w-[52ch] text-lg text-ink">
        Cherche sur papier, prends ta copie en photo : trois étudiants la relisent et te disent ce qui est
        juste, et où ça bloque.
      </p>
      <p className="mt-4 flex flex-wrap items-center gap-x-4 gap-y-2">
        <Link href={`/inscription?suivant=${back}`} className={primaryButtonClass}>
          Créer un compte
        </Link>
        <Link
          href={`/connexion?suivant=${back}`}
          className="lien inline-flex min-h-10 items-center"
        >
          J&apos;ai déjà un compte
        </Link>
      </p>
      <p className="mt-3 text-sm text-body">Gratuit et sans publicité.</p>
    </div>
  );
}

/** L'auteur, quand c'est un membre : vers son profil, avec sa vitrine. */
function AuthorCard({ author }: { author: MemberRef }) {
  return (
    <section aria-label="Auteur de l'exercice" className={section}>
      <Link
        href={`/membres/${encodeURIComponent(author.username)}`}
        className="group inline-flex items-center gap-4"
      >
        <Avatar avatar={author.avatar} size={56} />
        <span className="min-w-0">
          <span className="block text-sm text-body">Exercice proposé par</span>
          <span className="font-titre block truncate text-xl group-hover:!text-accent-text">
            {author.username}
          </span>
        </span>
        {author.featured_badges.length > 0 && (
          <span className="ml-2 flex gap-1.5 max-sm:hidden">
            {author.featured_badges.map((badge) => (
              <BadgeMedal key={badge.slug} slug={badge.slug} size={36} />
            ))}
          </span>
        )}
      </Link>
    </section>
  );
}

/** Les solutions restent privées : seuls ces trois nombres sont publics. */
function ExerciseStatsLine({ stats }: { stats: ExerciseStats }) {
  // Personne n'a encore tenté : une invitation, plutôt que deux nombres à zéro.
  if (stats.senders === 0) {
    return (
      <p className="flex max-w-[46ch] items-center gap-5 text-lg text-body">
        <BadgeMedal slug="pionnier" size={64} />
        <span>
          <strong className="font-semibold text-ink-deep">Sois la première personne à le résoudre.</strong> La première
          copie validée rapporte le badge Pionnier.
        </span>
      </p>
    );
  }
  const share = (count: number) => `${Math.round((100 * count) / stats.readers)} %`;
  const items = [
    { value: stats.readers, label: stats.readers > 1 ? "personnes l'ont lu" : "personne l'a lu", share: null },
    { value: stats.senders, label: stats.senders > 1 ? "ont envoyé une copie" : "a envoyé une copie", share: share(stats.senders) },
    { value: stats.solvers, label: stats.solvers > 1 ? "l'ont réussi" : "l'a réussi", share: share(stats.solvers) },
  ];
  return (
    <dl className="grid max-w-xl grid-cols-3 gap-6">
      {items.map((item) => (
        <div key={item.label} className="flex flex-col-reverse justify-end">
          <dt className="text-sm leading-snug text-body">{item.label}</dt>
          <dd className="font-titre text-3xl leading-tight tabular-nums">
            {item.value}
            {item.share && item.value > 0 && (
              <span className="ml-1.5 font-sans text-sm text-body">
                {item.share}
                <span className="sr-only"> des lecteurs</span>
              </span>
            )}
          </dd>
        </div>
      ))}
    </dl>
  );
}

function MySolutionCard({ solution, exerciseId }: { solution: MySolution; exerciseId: number }) {
  return (
    <article className="panneau mt-5">
      <p className="flex flex-wrap items-baseline gap-x-4">
        <Tag strong>{SOLUTION_STATUS_LABELS[solution.status]}</Tag>
        {solution.published_at && (
          <span className="text-mute">
            envoyée le {dateFormat.format(new Date(solution.published_at))}
          </span>
        )}
      </p>
      <details className="mt-2">
        <summary className="py-1.5 font-semibold text-accent-text">Relire ma solution</summary>
        <CopyPhotoList photos={solution.photos} compact />
        {solution.body && <MathMarkdown>{solution.body}</MathMarkdown>}
      </details>
      <ReviewsReceived solution={solution} />
      {solution.after_model && (
        <p className="mt-3 text-sm text-mute">
          Envoyée après avoir ouvert la copie modèle : elle peut être validée, sans rapporter de points.
        </p>
      )}
      {solution.status !== "hidden" && solution.ai_usage !== "generee" && <ModelConsent solution={solution} />}
      {(solution.status === "needs_work" || solution.status === "validated") && (
        <ReviseSolution
          solutionId={solution.id}
          exerciseId={exerciseId}
          validated={solution.status === "validated"}
        />
      )}
    </article>
  );
}

const VERDICT_STYLES: Record<AuthorReview["verdict"], string> = {
  correcte: "text-success",
  lacunes: "text-warning",
  incorrecte: "text-danger-text",
};

/** Les corrections reçues : verdict et commentaire de chaque relecteur, anonymes, lus dès
 * qu'ils arrivent. C'est la seule correction de l'exercice : aucune solution n'est publique. */
function ReviewsReceived({ solution }: { solution: MySolution }) {
  if (solution.reviews_expected === 0) return null;
  const done = solution.reviews.length;
  return (
    <div className="mt-5">
      <p className="font-titre text-xl">
        Corrections reçues{" "}
        {/* Une fois la copie décidée, seul compte ce qui a été rendu. */}
        <span className="font-sans text-base text-body">
          {solution.status === "under_review"
            ? `${done} sur ${solution.reviews_expected}. Les points viennent si tous tes relecteurs la jugent juste.`
            : done}
        </span>
      </p>
      {solution.status === "under_review" && (
        <p className="mt-1 text-mute">
          {done === 0 && "Tes relecteurs ont 72 heures, et une notification t'annonce chaque correction. "}
          Si la relecture n&apos;est pas terminée sous 3 jours, l&apos;équipe du site est prévenue et prend le
          relais.
        </p>
      )}
      {done > 0 && (
        <ol className="mt-3 space-y-5">
          {solution.reviews.map((review, index) => (
            <li key={review.submitted_at}>
              <p className="text-body">
                Relecteur {index + 1}&nbsp;:{" "}
                <span className={`font-semibold ${VERDICT_STYLES[review.verdict]}`}>{review.verdict_label}</span>
              </p>
              <p className="mt-1 whitespace-pre-line text-ink">{review.comment}</p>
            </li>
          ))}
        </ol>
      )}
    </div>
  );
}
