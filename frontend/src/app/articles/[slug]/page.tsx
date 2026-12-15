import type { Metadata } from "next";
import Link from "next/link";
import { notFound, permanentRedirect } from "next/navigation";

import { CourseNoteReview } from "@/components/CourseNotes";
import { ExerciseShare } from "@/components/ExerciseShare";
import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { MathMarkdown } from "@/components/MathMarkdown";
import { Outline } from "@/components/Outline";
import { PracticeInvite, practiceLabel } from "@/components/PracticeInvite";
import { PrintSource } from "@/components/PrintSource";
import {
  fetchArticles,
  fetchCourseNote,
  fetchCourseNotes,
  fetchDemonstrations,
  fetchMe,
  fetchTopics,
  nullOnError,
} from "@/lib/api";
import {
  PROOF_STATUS,
  articlePath,
  courseNotePath,
  demonstrationPath,
  frenchSpacing,
  neighbours,
  noteData,
  notePath,
  outline,
} from "@/lib/course-notes";
import { englishVersionOf } from "@/lib/english-notes";
import { chapterPath } from "@/lib/seo-pages";
import { SHARE_IMAGE, SITE_URL } from "@/lib/site";

function describeArticle(article: { title: string; programs: string }) {
  return `${article.title} : explications pas à pas, exemples et exercices pour s'entraîner (niveau ${article.programs}).`;
}

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  const article = await fetchCourseNote(slug).catch(nullOnError);
  if (!article || article.kind !== "article") return { title: "Articles" };
  // Titre et résumé choisis pour Google quand le texte en a (en-tête titre_seo, description).
  const title = article.seo_title || `${article.title} (${article.programs})`;
  const description = article.description || describeArticle(article);
  const english = englishVersionOf(article.slug);
  return {
    title,
    description,
    alternates: {
      canonical: articlePath(article.slug),
      ...(english ? { languages: { fr: articlePath(article.slug), en: english } } : {}),
    },
    openGraph: { title, description, url: articlePath(article.slug) },
    // Un brouillon n'est servi qu'à l'équipe ; il ne doit jamais être indexé.
    ...(article.published ? {} : { robots: { index: false, follow: false } }),
  };
}

export default async function ArticlePage({ params }: Props) {
  const { slug } = await params;
  let data;
  try {
    const [article, articles, me, topics] = await Promise.all([
      fetchCourseNote(slug),
      fetchArticles(),
      fetchMe().catch(nullOnError),
      fetchTopics(),
    ]);
    if (!article) notFound();
    // Une fiche ou une démonstration a sa propre adresse.
    if (article.kind !== "article") permanentRedirect(notePath(article));
    // Le cours et les démonstrations du même chapitre.
    const [notes, proofs] = article.topic
      ? await Promise.all([fetchCourseNotes(article.topic), fetchDemonstrations(article.topic)])
      : [[], []];
    const exercises = topics.find((topic) => topic.slug === article.topic)?.exercises ?? 0;
    data = { article, articles, me, notes, proofs, exercises };
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const { article, articles, me, notes, proofs, exercises } = data;
  // Un visiteur voit l'invitation à s'entraîner ; un membre, le simple lien.
  const invite = !me && exercises > 0;
  // Dans l'ordre de publication : le précédent est le plus ancien.
  const { previous, next } = neighbours(articles, article.slug);
  const parts = outline(article.body);
  const status = article.status ? PROOF_STATUS[article.status] : null;
  const english = englishVersionOf(article.slug);

  return (
    <article className="print-sheet">
      <p className="print-only text-sm text-mute">XiMaths · Articles</p>
      {article.published && (
        <JsonLd
          data={[
            breadcrumb([
              ["Accueil", "/"],
              ["Articles", "/articles"],
              [article.title, articlePath(article.slug)],
            ]),
            noteData(article, {
              url: articlePath(article.slug),
              description: article.description || describeArticle(article),
              siteUrl: SITE_URL,
              topicUrl: article.topic ? `${SITE_URL}${chapterPath(article.topic)}` : null,
            }),
          ]}
        />
      )}
      <nav aria-label="Fil d'Ariane" className="text-sm text-mute">
        <Link href="/articles" className="hover:text-ink">
          Articles
        </Link>
        {article.topic_name && <> / {article.topic_name}</>}
      </nav>
      <h1 className="mt-3">{article.title}</h1>
      <p className="mt-3 text-mute">
        {status ? `${status.label} · ` : ""}niveau {article.programs}
      </p>
      {article.published && (
        <div className="print-hidden mt-3 flex flex-wrap gap-2">
          <ExerciseShare
            url={`${SITE_URL}${articlePath(article.slug)}`}
            title={article.title}
            image={`${SITE_URL}${SHARE_IMAGE.url}`}
            what="un article"
            event="partage-article"
          />
          {english && (
            <Link
              href={english}
              lang="en"
              hrefLang="en"
              className="inline-flex min-h-8 items-center px-1 text-sm text-body underline underline-offset-4 hover:text-ink"
            >
              English version
            </Link>
          )}
        </div>
      )}
      {me?.is_staff && <CourseNoteReview slug={article.slug} published={article.published} noun="article" />}

      <Outline items={parts} />

      <div className="course-note mt-8">
        <MathMarkdown headingIds={parts.map((part) => part.id)}>{frenchSpacing(article.body)}</MathMarkdown>
      </div>

      {article.topic && article.topic_name && invite && (
        <PracticeInvite topic={article.topic} topicName={article.topic_name} exercises={exercises} slug={article.slug} />
      )}
      {(notes.length > 0 || proofs.length > 0 || (article.topic && article.topic_name && !invite)) && (
        <div className={`${invite ? "mt-4" : "mt-10"} space-y-2 rounded-xl bg-surface-soft px-5 py-4`}>
          {notes.map((note) => (
            <p key={note.slug}>
              <Link href={courseNotePath(note.slug)} className="font-medium text-ink underline underline-offset-4">
                Revoir le cours : {note.title}
              </Link>
            </p>
          ))}
          {proofs.map((proof) => (
            <p key={proof.slug}>
              <Link href={demonstrationPath(proof.slug)} className="font-medium text-ink underline underline-offset-4">
                Démonstration : {proof.title}
              </Link>
            </p>
          ))}
          {article.topic && article.topic_name && !invite && (
            <p>
              <Link href={chapterPath(article.topic)} className="font-medium text-ink underline underline-offset-4">
                S&apos;entraîner : {practiceLabel(article.topic_name, exercises)}
              </Link>
            </p>
          )}
        </div>
      )}

      <PrintSource path={articlePath(article.slug)} practicePath={article.topic ? chapterPath(article.topic) : null} />

      {(previous || next) && (
        <nav aria-label="Articles voisins" className="mt-8 flex flex-wrap justify-between gap-4 text-sm">
          {previous ? (
            <Link href={articlePath(previous.slug)} className="inline-flex min-h-10 items-center text-body hover:text-ink">
              ← {previous.title}
            </Link>
          ) : (
            <span />
          )}
          {next && (
            <Link href={articlePath(next.slug)} className="inline-flex min-h-10 items-center text-body hover:text-ink">
              {next.title} →
            </Link>
          )}
        </nav>
      )}
    </article>
  );
}
