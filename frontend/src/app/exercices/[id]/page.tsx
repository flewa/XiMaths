import type { Metadata } from "next";
import Link from "@/components/Link";
import { notFound, permanentRedirect } from "next/navigation";

import {
  ReviseSolution,
  SolutionForm,
  VoteButton,
} from "@/components/ContributionForms";
import { VerifyEmailNotice } from "@/components/AccountControls";
import { ApresPremiereCopie } from "@/components/ApresPremiereCopie";
import { Avatar } from "@/components/Avatar";
import { BadgeMedal } from "@/components/BadgeMedal";
import { Cases } from "@/components/Cases";
import { CopyPhotoList } from "@/components/CopyPhotos";
import { OpenCorrection } from "@/components/Correction";
import { Discussion } from "@/components/Discussion";
import { EnonceDefi } from "@/components/EnonceDefi";
import { ExerciseShare, ReadBeacon } from "@/components/ExerciseShare";
import { Difficulty, License, licenseUrl } from "@/components/ExerciseMeta";
import { ExerciseList } from "@/components/ExerciseList";
import { primaryButtonClass, secondaryButtonClass } from "@/components/Form";
import { FirstCopy } from "@/components/FirstCopy";
import { HideWhileVisible } from "@/components/HideWhileVisible";
import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { Pastille, Pastilles } from "@/components/Pastille";
import { SideColumn } from "@/components/SideColumn";
import { PageFigure } from "@/components/MathFigure";
import { PrintSource } from "@/components/PrintSource";
import { MathMarkdown } from "@/components/MathMarkdown";
import { ModelCandidates, ModelConsent, ModelCopyPanel } from "@/components/ModelCopy";
import { ProgressBar } from "@/components/ProgressBar";
import { ReportButton } from "@/components/ReportButton";
import { Tag } from "@/components/Tag";
import { Trail } from "@/components/Texts";
import { Verdict } from "@/components/Verdict";
import {
  fetchCorrection,
  fetchExercise,
  fetchMe,
  fetchMessages,
  fetchModelCandidates,
  fetchModelCopy,
  fetchProgress,
  fetchMySolutions,
  fetchRelated,
  fetchTopics,
  fetchCourseNotes,
  fetchDemonstrations,
  isTeam,
  nullOnError,
  type Correction,
  type ExerciseDetail,
  type ExerciseStats,
  type ExerciseSummary,
  type Me,
  type MemberRef,
  type MySolution,
  type Topic,
} from "@/lib/api";
import { banqueDe, repere } from "@/lib/banques";
import { aboutTopics, courseNotePath, demonstrationPath } from "@/lib/course-notes";
import { SOLUTION_STATUS_LABELS, dateFormat } from "@/lib/labels";
import { figureFor } from "@/lib/figures";
import { excerpt, exerciseTitles, pageTitle } from "@/lib/seo";
import { chapterPath, levelPath, ofChapter } from "@/lib/seo-pages";
import { chapitreDe } from "@/lib/signes";
import { SHARE_IMAGE, SITE_URL, authorData } from "@/lib/site";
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
const DESCRIBED_LEVELS = 3;

/** « exercice de séries entières » : la notion d'abord, plus précise que le chapitre. */
function kindOf(exercise: ExerciseSummary) {
  const subject = exercise.notions[0] ?? exercise.topics[0];
  return `exercice ${subject ? ofChapter(subject) : "de maths"}`;
}

/** « Exercice de séries entières, niveau L2, MP, PSI. Déterminer le rayon… 2 indications. » */
function describe(exercise: ExerciseDetail) {
  const kind = kindOf(exercise);
  const levels = [exercise.primary_level, ...exercise.levels.filter((code) => code !== exercise.primary_level)];
  const head = `${kind.charAt(0).toUpperCase()}${kind.slice(1)}, niveau ${levels.slice(0, DESCRIBED_LEVELS).join(", ")}. `;
  const hints = exercise.hints.length;
  const helps = [
    hints > 0 && `${hints} indication${hints > 1 ? "s" : ""}`,
    exercise.has_correction && "un corrigé pour les membres",
  ].filter(Boolean);
  const tail = helps.length > 0 ? ` Avec ${helps.join(" et ")}.` : "";
  return `${head}${excerpt(exercise.statement, DESCRIPTION_MAX - head.length - tail.length)}${tail}`;
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { id } = await params;
  const exercise = await fetchExercise(id).catch(nullOnError);
  if (!exercise) return { title: "Exercice" };
  const description = describe(exercise);
  // Un doublon fusionné reste lisible, mais l'adresse de référence est celle du canonique.
  const canonical = `/exercices/${exercise.merged_into ?? exercise.id}`;
  // Un exercice de concours se cherche par son numéro : « ccinp exercice 41 ».
  const banque = banqueDe(exercise);
  const title = banque
    ? pageTitle(`${banque.nom} exercice ${exercise.bank_number} : ${exercise.title_text}`, `${banque.nom} exercice ${exercise.bank_number} (${exercise.levels.join(", ")})`)
    : pageTitle(...exerciseTitles(exercise.title_text, kindOf(exercise), exercise.primary_level));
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
  const banque = banqueDe(exercise);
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
    license: licenseUrl(exercise.license) ?? exercise.license,
    datePublished: exercise.published_at,
    ...(banque
      ? { author: { "@type": "Organization", name: banque.auteur }, isBasedOn: banque.source }
      : exercise.author
        ? { author: authorData(exercise.author) }
        : {}),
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
  const [exercise, me, topics, related, messages, modelCopy, courseNotes, proofs] = await Promise.all([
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
  const [mySolutions, correction] = await Promise.all([
    exercise && me ? fetchMySolutions(exercise.id) : [],
    exercise?.has_correction && me ? fetchCorrection(exercise.id) : null,
  ]);
  // L'équipe choisit la copie modèle depuis la page de l'exercice.
  const candidates = exercise && isTeam(me) ? await fetchModelCandidates(exercise.id) : [];
  if (!exercise) notFound();
  // Doublon fusionné : son adresse redirige vers l'exercice canonique, qui a repris ses solutions.
  if (exercise.merged_into) permanentRedirect(`/exercices/${exercise.merged_into}`);

  const pending = mySolutions.some((s) => s.status === "under_review");
  // Le corrigé ouvert ferme l'envoi : le serveur refuserait la copie.
  const closed = Boolean(correction?.opened);
  // Sa toute première copie : on lui dit la suite. Secondaire, la page vit sans.
  const progress = pending ? await fetchProgress().catch(() => null) : null;
  const firstCopy = progress?.summary.copies_sent === 1;
  // Les notions de l'exercice d'abord, plus précises que ses chapitres.
  const topicSlugs = [...exercise.notions, ...exercise.topics]
    .map((name) => topics.find((topic) => topic.name === name)?.slug)
    .filter((slug): slug is string => Boolean(slug));
  const lessons = aboutTopics(courseNotes, topicSlugs).slice(0, 3);
  const theorems = aboutTopics(proofs, topicSlugs).slice(0, 3);
  const banque = banqueDe(exercise);

  return (
    <article className="print-sheet print-exercice page-wide">
      <PageFigure name={figureFor(topics, [...exercise.topics, ...exercise.notions])} />
      <div className={`print-garde ${reading}`}>
        <Trail items={[banque ? { href: banque.page, label: banque.titre } : { href: "/exercices", label: "Tous les exercices" }]} />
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
        <div className="xl:border-t xl:border-hairline-strong xl:pt-6">
          <dl className="flex flex-wrap items-center gap-x-4 gap-y-1 xl:block xl:space-y-5">
            {banque && (
              <div>
                <dt className={fact}>Oral de concours</dt>
                <dd className="xl:mt-1.5">
                  <Link href={banque.page} className="etiquette etiquette-banque hover:bg-hover">
                    {repere(exercise)}
                  </Link>
                </dd>
              </div>
            )}
            <div>
              <dt className={fact}>Niveaux</dt>
              <dd className="flex flex-wrap gap-1.5 xl:mt-1.5">
                {exercise.levels.map((code) => (
                  <Link key={code} href={levelPath(code)} className="etiquette hover:bg-hover hover:text-ink-deep">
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
                <dd className="flex flex-wrap gap-1.5 xl:mt-1.5">
                  {[...exercise.topics, ...exercise.notions].map((name) => {
                    const topic = topics.find((item) => item.name === name);
                    return topic ? (
                      <Link
                        key={name}
                        href={chapterPath(topic.slug)}
                        data-craie={chapitreDe(topics, topic.slug) ?? undefined}
                        className="etiquette etiquette-craie hover:bg-hover"
                      >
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
            {exercise.author && !banque && (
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
          <HideWhileVisible target={closed ? "corrige" : "ta-solution"}>
            <p className="mt-5 flex flex-wrap items-center gap-x-6 gap-y-3 xl:mt-8 xl:block">
              {closed ? (
                <a href="#corrige" className={`${secondaryButtonClass} xl:w-full`}>
                  Lire le corrigé
                </a>
              ) : (
                <a href="#ta-solution" className={`${pending ? secondaryButtonClass : primaryButtonClass} xl:w-full`}>
                  {pending ? "Copie en relecture" : "Envoyer ma copie"}
                </a>
              )}
            </p>
          </HideWhileVisible>
        </div>
      </SideColumn>

      {/* L'énoncé est la page : la plus grande taille de texte courant du site. */}
      <section aria-labelledby="enonce" className={`print-garde ${reading} mt-9 text-lg leading-[1.7] text-ink-deep sm:mt-12`}>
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
              <summary className="py-1.5 font-semibold text-ink-deep">Indication {index + 1}</summary>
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
          <Pastilles>
            {lessons.map((note) => (
              <Pastille key={note.slug} href={courseNotePath(note.slug)} icon="book" kind="Cours">
                {insecables(note.title)}
              </Pastille>
            ))}
            {theorems.map((proof) => (
              <Pastille key={proof.slug} href={demonstrationPath(proof.slug)} icon="proof" kind="Démonstration">
                {insecables(proof.title)}
              </Pastille>
            ))}
          </Pastilles>
        </section>
      )}

      <section id="ta-solution" aria-labelledby="ta-solution-titre" className={`${section} scroll-mt-20`}>
        <h2 id="ta-solution-titre" className={sectionTitle}>
          Ta solution
        </h2>
        {mySolutions.length === 0 && !closed && <ExerciseStatsLine stats={exercise.stats} />}
        {!me ? (
          <FirstCopy exerciseId={exercise.id} />
        ) : !me.email_verified ? (
          <div className="mt-3">
            <VerifyEmailNotice
              email={me.email}
              action="envoyer ta copie"
              next={`/exercices/${exercise.id}#ta-solution`}
              exerciseId={exercise.id}
            />
          </div>
        ) : (
          <>
            {mySolutions.map((solution) => (
              <MySolutionCard key={solution.id} solution={solution} exerciseId={exercise.id} closed={closed} />
            ))}
            {me && firstCopy && <ApresPremiereCopie me={me} related={related[0]} />}
            {closed && <SendingClosed next={related.find((other) => other.id !== exercise.id)} again={mySolutions.length > 0} />}
            {!pending && !closed && (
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

      {exercise.has_correction && (
        <section id="corrige" aria-labelledby="corrige-titre" className={`${section} scroll-mt-20`}>
          <h2 id="corrige-titre" className={sectionTitle}>
            Corrigé
          </h2>
          <CorrectionBody
            exerciseId={exercise.id}
            me={me}
            correction={correction}
            copy={(mySolutions.find((s) => s.status === "validated") ?? mySolutions[0])?.status ?? null}
          />
        </section>
      )}

      {/* Ces nombres parlent de l'exercice : à côté de sa propre copie, on croirait qu'elle a été lue. */}
      {(mySolutions.length > 0 || closed) && exercise.stats.senders > 0 && (
        <div className={`${reading} mt-14`}>
          <ExerciseStatsLine stats={exercise.stats} />
        </div>
      )}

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

      {/* Corrigé ouvert sans copie envoyée : la copie modèle ne se débloquera plus, inutile d'en parler. */}
      {((modelCopy?.exists && (modelCopy.can_open || !closed)) || candidates.length > 0) && (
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
          {banque ? (
            <>
              Source&nbsp;:{" "}
              <a href={banque.source} rel="noopener" className="lien">
                {exercise.source_reference}
              </a>
              . Titre{exercise.has_correction && ", corrigé"} et mise en page de XiMaths.{" "}
            </>
          ) : (
            exercise.source_reference && `Source : ${exercise.source_reference}. `
          )}
          Licence <License code={exercise.license} />.
        </p>
        <Report me={me} author={exercise.author} target="exercise" targetId={exercise.id} />
      </div>
      <PrintSource path={`/exercices/${exercise.id}`} what="Cet exercice" />
    </article>
  );
}

/** Ce qui garde le corrigé fermé, et jusqu'à quand. */
const CORRECTION_LOCKS: Record<Exclude<Correction["lock"], "">, string> = {
  defi: "Cet exercice est le défi du jour : son corrigé s'ouvrira demain.",
  chrono: "Il s'ouvrira quand tu auras terminé ton entraînement en cours sur cet exercice.",
  relecture: "Il s'ouvrira une fois ta copie relue, quand la décision sera rendue.",
  question: "Il s'ouvrira une fois réglée la question posée sur ta copie.",
};

/** Le corrigé : son texte pour qui l'a ouvert, et sinon ce qu'il faut pour l'ouvrir. Il demande un
 * compte, sans quoi le site ne pourrait pas retenir qui l'a lu. */
function CorrectionBody({
  exerciseId,
  me,
  correction,
  copy,
}: {
  exerciseId: number;
  me: Me | null;
  correction: Correction | null;
  copy: MySolution["status"] | null;
}) {
  if (!me) {
    const next = encodeURIComponent(`/exercices/${exerciseId}#corrige`);
    return (
      <div className="space-y-4">
        <p className="max-w-[62ch] text-body">
          Cet exercice a un corrigé rédigé, à lire avec un compte gratuit. Cherche d&apos;abord : après l&apos;avoir
          ouvert, on ne peut plus envoyer de copie sur l&apos;exercice.
        </p>
        <p className="flex flex-wrap items-center gap-x-5 gap-y-2">
          <Link href={`/inscription?suivant=${next}`} className={secondaryButtonClass}>
            Créer un compte
          </Link>
          <Link href={`/connexion?suivant=${next}`} className="lien inline-flex min-h-10 items-center">
            J&apos;ai déjà un compte
          </Link>
        </p>
      </div>
    );
  }
  if (!me.email_verified) return <p className="text-body">Confirme ton adresse email pour pouvoir le lire.</p>;
  if (!correction) return <p className="text-body">Le corrigé ne répond pas pour l&apos;instant. Recharge la page dans un moment.</p>;
  if (correction.opened) {
    return (
      <div className="text-lg leading-[1.7] text-ink-deep">
        <MathMarkdown>{correction.body}</MathMarkdown>
      </div>
    );
  }
  if (correction.lock) return <p className="max-w-[62ch] text-body">{CORRECTION_LOCKS[correction.lock]}</p>;
  return <OpenCorrection exerciseId={exerciseId} copy={copy} />;
}

/** Après l'ouverture du corrigé : plus de copie ici, et de quoi continuer ailleurs. */
function SendingClosed({ next, again }: { next?: ExerciseSummary; again: boolean }) {
  return (
    <p className={`max-w-[62ch] text-body ${again ? "mt-5" : ""}`}>
      Tu as ouvert le corrigé : l&apos;envoi de copie est fermé pour toi sur cet exercice.
      {next && (
        <>
          {" "}
          Pour t&apos;entraîner sans connaître la réponse, essaie{" "}
          <Link href={`/exercices/${next.id}`} className="lien">
            <MathText>{next.title}</MathText>
          </Link>
          .
        </>
      )}
    </p>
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
  const share = Math.round((100 * stats.solvers) / stats.readers);
  return (
    <div className="max-w-[30rem] divide-y divide-hairline rounded-xl bg-surface-soft">
      <Cases
        large
        items={[
          { value: stats.readers, label: stats.readers > 1 ? "lecteurs" : "lecteur" },
          { value: stats.senders, label: stats.senders > 1 ? "copies" : "copie" },
          { value: stats.solvers, label: stats.solvers > 1 ? "réussites" : "réussite" },
        ]}
      />
      <div className="px-4 pb-4 pt-3 sm:px-5">
        <p className="flex justify-between gap-4 text-sm text-body">
          Réussi par <strong className="font-semibold text-ink-deep">{share}&nbsp;% des lecteurs</strong>
        </p>
        <ProgressBar accent done={stats.solvers} target={stats.readers} className="mt-2 !block !w-full" />
      </div>
    </div>
  );
}

function MySolutionCard({ solution, exerciseId, closed }: { solution: MySolution; exerciseId: number; closed: boolean }) {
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
      <EnonceDefi statement={solution.variant_statement} mine />
      <details className="mt-2">
        <summary className="py-1.5 font-semibold text-ink-deep">Relire ma solution</summary>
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
      {!closed && (solution.status === "needs_work" || solution.status === "validated") && (
        <ReviseSolution
          solutionId={solution.id}
          exerciseId={exerciseId}
          validated={solution.status === "validated"}
        />
      )}
    </article>
  );
}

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
          {solution.late === "team"
            ? "Ta copie attend depuis plus de 3 jours. L'équipe du site est prévenue, et son avis suffira à décider."
            : solution.late === "nobody"
              ? "Ta copie attend depuis plus de 3 jours. Un autre membre de l'équipe peut la relire et décider, mais il n'y en a pas encore."
              : `${done === 0 ? "Tes relecteurs ont 72 heures, et une notification t'annonce chaque correction. " : ""}Si la relecture n'est pas terminée sous 3 jours, l'équipe du site est prévenue et prend le relais.`}
        </p>
      )}
      {done > 0 && (
        <ol className="mt-3 space-y-5">
          {solution.reviews.map((review, index) => (
            <li key={review.submitted_at}>
              <p className="flex flex-wrap items-baseline gap-x-3 text-mute">
                Relecteur {index + 1} <Verdict value={review.verdict}>{review.verdict_label}</Verdict>
              </p>
              <p className="mt-2 whitespace-pre-line text-ink">{review.comment}</p>
            </li>
          ))}
        </ol>
      )}
    </div>
  );
}
