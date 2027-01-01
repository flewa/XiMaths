import type { Metadata } from "next";
import Link from "@/components/Link";
import { notFound, permanentRedirect } from "next/navigation";

import { CourseNoteReview } from "@/components/CourseNotes";
import { ExerciceDuChapitre } from "@/components/ExerciceDuChapitre";
import { ExerciseShare } from "@/components/ExerciseShare";
import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { PageFigure } from "@/components/MathFigure";
import { MathMarkdown } from "@/components/MathMarkdown";
import { SideColumn } from "@/components/SideColumn";
import { Outline } from "@/components/Outline";
import { PracticeInvite, practiceLabel } from "@/components/PracticeInvite";
import { PrintSource } from "@/components/PrintSource";
import { Livres } from "@/components/Livres";
import { Signature } from "@/components/Signature";
import { Neighbours, SeeAlso, Trail } from "@/components/Texts";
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
import { figureFor } from "@/lib/figures";
import { pageDescription, pageTitle } from "@/lib/seo";
import { chapterPath } from "@/lib/seo-pages";
import { SHARE_IMAGE, SITE_URL } from "@/lib/site";
import { insecables } from "@/lib/typography";

function describeArticle(article: { title: string; programs: string }) {
  return `${article.title} : explications pas à pas, exemples et exercices pour s'entraîner (niveau ${article.programs}).`;
}

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  const article = await fetchCourseNote(slug).catch(nullOnError);
  if (!article || article.kind !== "article") return { title: "Articles" };
  // Titre et résumé choisis pour Google quand le texte en a (en-tête titre_seo, description).
  const title = pageTitle(
    ...(article.seo_title ? [article.seo_title] : [`${article.title} (${article.programs})`]),
    article.title,
  );
  const description = pageDescription(article.description || describeArticle(article));
  const english = englishVersionOf(article.slug);
  return {
    title,
    description,
    alternates: {
      canonical: articlePath(article.slug),
      ...(english ? { languages: { fr: articlePath(article.slug), en: english } } : {}),
    },
    openGraph: { title: typeof title === "string" ? title : title.absolute, description, url: articlePath(article.slug) },
    // Un brouillon n'est servi qu'à l'équipe ; il ne doit jamais être indexé.
    ...(article.published ? {} : { robots: { index: false, follow: false } }),
  };
}

export default async function ArticlePage({ params }: Props) {
  const { slug } = await params;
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
  // Un visiteur voit l'invitation à s'entraîner ; un membre, le simple lien.
  const invite = !me && exercises > 0;
  // Dans l'ordre de publication : le précédent est le plus ancien.
  const { previous, next } = neighbours(articles, article.slug);
  const parts = outline(article.body);
  const status = article.status ? PROOF_STATUS[article.status] : null;
  const english = englishVersionOf(article.slug);

  return (
    <article className="print-sheet">
      <PageFigure name={figureFor(topics, article.topic ? [article.topic] : [])} />
      <p className="print-only text-sm text-mute">XiMaths, articles</p>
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
      <Trail items={[{ href: "/articles", label: "Articles" }, ...(article.topic_name ? [{ label: article.topic_name }] : [])]} />
      <h1>{insecables(article.title)}</h1>
      <p className="mt-5 text-lg text-body">
        {status ? `${status.label}, niveau` : "Niveau"} {article.programs}
      </p>
      <Signature updatedAt={article.updated_at} />
      {me?.is_staff && <CourseNoteReview slug={article.slug} published={article.published} noun="article" />}

      <ExerciceDuChapitre topic={article.topic} slug={article.slug} />

      <SideColumn label="Sommaire et téléchargement" className="print-hidden mt-8">
        <Outline items={parts} />
        <div className="mt-6 flex flex-wrap items-start gap-3">
          {article.published && (
            <>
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
                  className="lien inline-flex min-h-9 items-center"
                >
                  English version
                </Link>
              )}
            </>
          )}
        </div>
      </SideColumn>

      <div className="course-note mt-12">
        <MathMarkdown headingIds={parts.map((part) => part.id)}>{frenchSpacing(article.body)}</MathMarkdown>
      </div>

      {article.topic && article.topic_name && invite && (
        <PracticeInvite topic={article.topic} topicName={article.topic_name} exercises={exercises} slug={article.slug} />
      )}
      <Livres topic={article.topic} chapter={topics.find((topic) => topic.slug === article.topic)?.parent ?? null} />
      <SeeAlso
        items={[
          ...notes.map((note) => ({ href: courseNotePath(note.slug), kind: "Cours", title: note.title })),
          ...proofs.map((proof) => ({ href: demonstrationPath(proof.slug), kind: "Démonstration", title: proof.title })),
          ...(article.topic && article.topic_name && !invite
            ? [{ href: chapterPath(article.topic), kind: "S'entraîner", title: practiceLabel(article.topic_name, exercises) }]
            : []),
        ]}
      />

      <PrintSource path={articlePath(article.slug)} practicePath={article.topic ? chapterPath(article.topic) : null} />

      <Neighbours
        label="Articles voisins"
        previous={previous && { href: articlePath(previous.slug), title: previous.title }}
        next={next && { href: articlePath(next.slug), title: next.title }}
      />
    </article>
  );
}
