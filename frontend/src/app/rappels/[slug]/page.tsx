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
import { PdfLink } from "@/components/PdfLink";
import { PracticeInvite, practiceLabel } from "@/components/PracticeInvite";
import { PrintSource } from "@/components/PrintSource";
import { Livres } from "@/components/Livres";
import { Signature } from "@/components/Signature";
import { Neighbours, SeeAlso, Trail } from "@/components/Texts";
import { VRAI_FAUX_ID, VraiFaux } from "@/components/VraiFaux";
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
  articlePath,
  courseNotePath,
  cycleOf,
  demonstrationPath,
  frenchSpacing,
  isFormulaSheet,
  neighbours,
  newestFirst,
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
import { VRAI_FAUX } from "@/lib/vrai-faux";

// Ce que tapent les élèves : « formulaire de trigonométrie », « primitives usuelles »,
// « résumé de cours » plutôt que « rappels ».
function noteHeading(note: { slug: string; title: string }) {
  if (/^formulaire/i.test(note.title)) return note.title;
  const kind = isFormulaSheet(note) ? "formulaire" : "résumé de cours";
  // Un titre qui a déjà son deux-points (« Analyse complexe : … ») prend un tiret.
  return note.title.includes(" : ") ? `${note.title} — ${kind}` : `${note.title} : ${kind}`;
}

function describeNote(note: { slug: string; title: string; programs: string }, cycle: string) {
  if (isFormulaSheet(note)) {
    return `${note.title} : toutes les formules à connaître en prépa ${cycle.toLowerCase()} et en licence (${note.programs}), avec leurs conditions de validité et les pièges fréquents.`;
  }
  const level =
    cycle === "Licence"
      ? "licence"
      : `prépa ${cycle.toLowerCase()}${/\bL\d\b/.test(note.programs) ? " et de licence" : ""}`;
  return `${note.title} : résumé de cours de ${level} (${note.programs}). Définitions, théorèmes avec leurs hypothèses exactes, formules, méthodes et pièges fréquents.`;
}

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  const note = await fetchCourseNote(slug).catch(nullOnError);
  if (!note) return { title: "Cours" };
  const cycle = cycleOf(note);
  // Titre et résumé choisis pour Google quand le texte en a (en-tête titre_seo, description).
  const title = pageTitle(
    ...(note.seo_title ? [note.seo_title] : [`${noteHeading(note)} (${note.programs})`, noteHeading(note)]),
    note.title,
  );
  const description = pageDescription(note.description || describeNote(note, cycle.short));
  const english = englishVersionOf(note.slug);
  return {
    title,
    description,
    alternates: {
      canonical: courseNotePath(note.slug),
      // La version anglaise, quand la fiche en a une : chaque langue déclare l'autre (hreflang).
      ...(english ? { languages: { fr: courseNotePath(note.slug), en: english } } : {}),
    },
    openGraph: { title: typeof title === "string" ? title : title.absolute, description, url: courseNotePath(note.slug) },
    // Un brouillon n'est servi qu'à l'équipe ; il ne doit jamais être indexé.
    ...(note.published ? {} : { robots: { index: false, follow: false } }),
  };
}

export default async function CourseNotePage({ params }: Props) {
  const { slug } = await params;
  const [note, notes, me, topics] = await Promise.all([
    fetchCourseNote(slug),
    fetchCourseNotes(),
    fetchMe().catch(nullOnError),
    fetchTopics(),
  ]);
  if (!note) notFound();
  // Une démonstration ou un article a sa propre adresse.
  if (note.kind !== "fiche") permanentRedirect(notePath(note));
  // Les démonstrations et les articles du même chapitre, pour aller plus loin que le rappel.
  const [proofs, articles] = note.topic
    ? await Promise.all([fetchDemonstrations(note.topic), fetchArticles(note.topic).then(newestFirst)])
    : [[], []];
  const exercises = topics.find((topic) => topic.slug === note.topic)?.exercises ?? 0;
  // Un visiteur voit l'invitation à s'entraîner ; un membre, le simple lien.
  const invite = !me && exercises > 0;
  const cycle = cycleOf(note);
  const { previous, next } = neighbours(notes, note.slug);
  const parts = outline(note.body);

  return (
    <article className="print-sheet">
      <PageFigure name={figureFor(topics, note.topic ? [note.topic] : [])} />
      <p className="print-only text-sm text-mute">XiMaths, {cycle.label.toLowerCase()}</p>
      {note.published && (
        <JsonLd
          data={[
            breadcrumb([
              ["Accueil", "/"],
              ["Cours", "/rappels"],
              [note.title, courseNotePath(note.slug)],
            ]),
            noteData(note, {
              url: courseNotePath(note.slug),
              description: describeNote(note, cycle.short),
              siteUrl: SITE_URL,
              topicUrl: note.topic ? `${SITE_URL}${chapterPath(note.topic)}` : null,
            }),
          ]}
        />
      )}
      <Trail items={[{ href: "/rappels", label: "Cours" }, { label: cycle.label }]} />
      <h1>{insecables(note.title)}</h1>
      <p className="mt-5 text-lg text-body">
        Pour {note.programs}
      </p>
      <Signature updatedAt={note.updated_at} />
      {me?.is_staff && <CourseNoteReview slug={note.slug} published={note.published} />}

      <ExerciceDuChapitre topic={note.topic} slug={note.slug} />

      <SideColumn label="Sommaire et téléchargement" className="print-hidden mt-8">
        <Outline items={VRAI_FAUX[note.slug] ? [...parts, { id: VRAI_FAUX_ID, title: "Vrai ou faux ?" }] : parts} />
        <div className="mt-6 flex flex-wrap items-start gap-3">
          <PdfLink slug={note.slug} published={note.published} />
          {note.published && (
            <>
              <ExerciseShare
                url={`${SITE_URL}${courseNotePath(note.slug)}`}
                title={note.title}
                image={`${SITE_URL}${SHARE_IMAGE.url}`}
                what="une fiche de cours de maths"
                event="partage-fiche"
              />
              {englishVersionOf(note.slug) && (
                <Link
                  href={englishVersionOf(note.slug)!}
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
        <MathMarkdown headingIds={parts.map((part) => part.id)}>{frenchSpacing(note.body)}</MathMarkdown>
      </div>
      <VraiFaux slug={note.slug} />

      {note.topic && note.topic_name && invite && (
        <PracticeInvite topic={note.topic} topicName={note.topic_name} exercises={exercises} slug={note.slug} />
      )}
      <Livres topic={note.topic} chapter={topics.find((topic) => topic.slug === note.topic)?.parent ?? null} />
      <SeeAlso
        items={[
          ...(note.topic && note.topic_name && !invite
            ? [{ href: chapterPath(note.topic), kind: "S'entraîner", title: practiceLabel(note.topic_name, exercises) }]
            : []),
          ...proofs.map((proof) => ({ href: demonstrationPath(proof.slug), kind: "Démonstration", title: proof.title })),
          ...articles.map((article) => ({ href: articlePath(article.slug), kind: "Article", title: article.title })),
        ]}
      />

      <PrintSource path={courseNotePath(note.slug)} practicePath={note.topic ? chapterPath(note.topic) : null} />

      <Neighbours
        label="Fiches voisines"
        previous={previous && { href: courseNotePath(previous.slug), title: previous.title }}
        next={next && { href: courseNotePath(next.slug), title: next.title }}
      />
    </article>
  );
}
