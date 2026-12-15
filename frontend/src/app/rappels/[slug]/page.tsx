import type { Metadata } from "next";
import Link from "next/link";
import { notFound, permanentRedirect } from "next/navigation";

import { CourseNoteReview } from "@/components/CourseNotes";
import { ExerciseShare } from "@/components/ExerciseShare";
import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { MathMarkdown } from "@/components/MathMarkdown";
import { Outline } from "@/components/Outline";
import { PdfLink } from "@/components/PdfLink";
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
import { chapterPath } from "@/lib/seo-pages";
import { SHARE_IMAGE, SITE_URL } from "@/lib/site";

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
  if (!note) return { title: "Rappels de cours" };
  const cycle = cycleOf(note);
  // Titre et résumé choisis pour Google quand le texte en a (en-tête titre_seo, description).
  const title = note.seo_title || `${noteHeading(note)} (${note.programs})`;
  const description = note.description || describeNote(note, cycle.short);
  const english = englishVersionOf(note.slug);
  return {
    title,
    description,
    alternates: {
      canonical: courseNotePath(note.slug),
      // La version anglaise, quand la fiche en a une : chaque langue déclare l'autre (hreflang).
      ...(english ? { languages: { fr: courseNotePath(note.slug), en: english } } : {}),
    },
    openGraph: { title, description, url: courseNotePath(note.slug) },
    // Un brouillon n'est servi qu'à l'équipe ; il ne doit jamais être indexé.
    ...(note.published ? {} : { robots: { index: false, follow: false } }),
  };
}

export default async function CourseNotePage({ params }: Props) {
  const { slug } = await params;
  let data;
  try {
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
    data = { note, notes, me, proofs, articles, exercises };
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const { note, notes, me, proofs, articles, exercises } = data;
  // Un visiteur voit l'invitation à s'entraîner ; un membre, le simple lien.
  const invite = !me && exercises > 0;
  const cycle = cycleOf(note);
  const { previous, next } = neighbours(notes, note.slug);
  const parts = outline(note.body);

  return (
    <article className="print-sheet">
      <p className="print-only text-sm text-mute">XiMaths · {cycle.label}</p>
      {note.published && (
        <JsonLd
          data={[
            breadcrumb([
              ["Accueil", "/"],
              ["Rappels de cours", "/rappels"],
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
      <nav aria-label="Fil d'Ariane" className="text-sm text-mute">
        <Link href="/rappels" className="hover:text-ink">
          Rappels de cours
        </Link>{" "}
        / {cycle.label}
      </nav>
      <h1 className="mt-3">{note.title}</h1>
      <p className="mt-3 text-mute">
        {cycle.label} · {note.programs}
      </p>
      <PdfLink slug={note.slug} published={note.published} />
      {note.published && (
        <div className="print-hidden mt-3 flex flex-wrap gap-2">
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
              className="inline-flex min-h-8 items-center px-1 text-sm text-body underline underline-offset-4 hover:text-ink"
            >
              English version
            </Link>
          )}
        </div>
      )}
      {me?.is_staff && <CourseNoteReview slug={note.slug} published={note.published} />}

      <Outline items={parts} />

      <div className="course-note mt-8">
        <MathMarkdown headingIds={parts.map((part) => part.id)}>{frenchSpacing(note.body)}</MathMarkdown>
      </div>

      {note.topic && note.topic_name && invite && (
        <PracticeInvite topic={note.topic} topicName={note.topic_name} exercises={exercises} slug={note.slug} />
      )}
      {note.topic && note.topic_name && (!invite || proofs.length > 0 || articles.length > 0) && (
        <div className={`${invite ? "mt-4" : "mt-10"} space-y-2 rounded-xl bg-surface-soft px-5 py-4`}>
          {!invite && (
            <p>
              <Link href={chapterPath(note.topic)} className="font-medium text-ink underline underline-offset-4">
                S&apos;entraîner : {practiceLabel(note.topic_name, exercises)}
              </Link>
            </p>
          )}
          {proofs.map((proof) => (
            <p key={proof.slug}>
              <Link href={demonstrationPath(proof.slug)} className="font-medium text-ink underline underline-offset-4">
                Démonstration : {proof.title}
              </Link>
            </p>
          ))}
          {articles.map((article) => (
            <p key={article.slug}>
              <Link href={articlePath(article.slug)} className="font-medium text-ink underline underline-offset-4">
                Article : {article.title}
              </Link>
            </p>
          ))}
        </div>
      )}

      <PrintSource path={courseNotePath(note.slug)} practicePath={note.topic ? chapterPath(note.topic) : null} />

      {(previous || next) && (
        <nav aria-label="Fiches voisines" className="mt-8 flex flex-wrap justify-between gap-4 text-sm">
          {previous ? (
            <Link href={courseNotePath(previous.slug)} className="inline-flex min-h-10 items-center text-body hover:text-ink">
              ← {previous.title}
            </Link>
          ) : (
            <span />
          )}
          {next && (
            <Link href={courseNotePath(next.slug)} className="inline-flex min-h-10 items-center text-body hover:text-ink">
              {next.title} →
            </Link>
          )}
        </nav>
      )}
    </article>
  );
}
