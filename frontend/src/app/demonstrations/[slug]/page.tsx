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
import { fetchCourseNote, fetchCourseNotes, fetchDemonstrations, fetchMe, fetchTopics, nullOnError } from "@/lib/api";
import {
  PROOF_STATUS,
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

function describeProof(proof: { title: string; programs: string }) {
  return `${proof.title} : énoncé, idée de la preuve et démonstration complète, étape par étape (niveau ${proof.programs}).`;
}

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  const proof = await fetchCourseNote(slug).catch(nullOnError);
  if (!proof || proof.kind !== "demonstration") return { title: "Démonstrations" };
  // Titre et résumé choisis pour Google quand le texte en a (en-tête titre_seo, description).
  const title = proof.seo_title || `${proof.title} : démonstration (${proof.programs})`;
  const description = proof.description || describeProof(proof);
  const english = englishVersionOf(proof.slug);
  return {
    title,
    description,
    alternates: {
      canonical: demonstrationPath(proof.slug),
      // La version anglaise, quand la démonstration en a une : chaque langue déclare l'autre.
      ...(english ? { languages: { fr: demonstrationPath(proof.slug), en: english } } : {}),
    },
    openGraph: { title, description, url: demonstrationPath(proof.slug) },
    // Un brouillon n'est servi qu'à l'équipe ; il ne doit jamais être indexé.
    ...(proof.published ? {} : { robots: { index: false, follow: false } }),
  };
}

export default async function DemonstrationPage({ params }: Props) {
  const { slug } = await params;
  let data;
  try {
    const [proof, proofs, me, topics] = await Promise.all([
      fetchCourseNote(slug),
      fetchDemonstrations(),
      fetchMe().catch(nullOnError),
      fetchTopics(),
    ]);
    if (!proof) notFound();
    // Une fiche de rappels ou un article a sa propre adresse.
    if (proof.kind !== "demonstration") permanentRedirect(notePath(proof));
    // La fiche du même chapitre, pour revoir le cours autour du théorème.
    const notes = proof.topic ? await fetchCourseNotes(proof.topic) : [];
    const exercises = topics.find((topic) => topic.slug === proof.topic)?.exercises ?? 0;
    data = { proof, proofs, me, notes, exercises };
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const { proof, proofs, me, notes, exercises } = data;
  // Un visiteur voit l'invitation à s'entraîner ; un membre, le simple lien.
  const invite = !me && exercises > 0;
  const { previous, next } = neighbours(proofs, proof.slug);
  const parts = outline(proof.body);
  const status = proof.status ? PROOF_STATUS[proof.status] : null;

  return (
    <article className="print-sheet">
      <p className="print-only text-sm text-mute">XiMaths · Démonstrations</p>
      {proof.published && (
        <JsonLd
          data={[
            breadcrumb([
              ["Accueil", "/"],
              ["Démonstrations", "/demonstrations"],
              [proof.title, demonstrationPath(proof.slug)],
            ]),
            noteData(proof, {
              url: demonstrationPath(proof.slug),
              description: describeProof(proof),
              siteUrl: SITE_URL,
              topicUrl: proof.topic ? `${SITE_URL}${chapterPath(proof.topic)}` : null,
            }),
          ]}
        />
      )}
      <nav aria-label="Fil d'Ariane" className="text-sm text-mute">
        <Link href="/demonstrations" className="hover:text-ink">
          Démonstrations
        </Link>
        {proof.topic_name && <> / {proof.topic_name}</>}
      </nav>
      <h1 className="mt-3">{proof.title}</h1>
      <p className="mt-3 text-mute">
        {status ? status.label : "Démonstration"} · niveau {proof.programs}
      </p>
      <PdfLink slug={proof.slug} published={proof.published} />
      {proof.published && (
        <div className="print-hidden mt-3 flex flex-wrap gap-2">
          <ExerciseShare
            url={`${SITE_URL}${demonstrationPath(proof.slug)}`}
            title={proof.title}
            image={`${SITE_URL}${SHARE_IMAGE.url}`}
            what="une démonstration"
            event="partage-demonstration"
          />
          {englishVersionOf(proof.slug) && (
            <Link
              href={englishVersionOf(proof.slug)!}
              lang="en"
              hrefLang="en"
              className="inline-flex min-h-8 items-center px-1 text-sm text-body underline underline-offset-4 hover:text-ink"
            >
              English version
            </Link>
          )}
        </div>
      )}
      {me?.is_staff && <CourseNoteReview slug={proof.slug} published={proof.published} noun="démonstration" />}

      <Outline items={parts} />

      <div className="course-note mt-8">
        <MathMarkdown headingIds={parts.map((part) => part.id)}>{frenchSpacing(proof.body)}</MathMarkdown>
      </div>

      {proof.topic && proof.topic_name && invite && (
        <PracticeInvite topic={proof.topic} topicName={proof.topic_name} exercises={exercises} slug={proof.slug} />
      )}
      {(notes.length > 0 || (proof.topic && proof.topic_name && !invite)) && (
        <div className={`${invite ? "mt-4" : "mt-10"} space-y-2 rounded-xl bg-surface-soft px-5 py-4`}>
          {notes.map((note) => (
            <p key={note.slug}>
              <Link href={courseNotePath(note.slug)} className="font-medium text-ink underline underline-offset-4">
                Revoir le cours : {note.title}
              </Link>
            </p>
          ))}
          {proof.topic && proof.topic_name && !invite && (
            <p>
              <Link href={chapterPath(proof.topic)} className="font-medium text-ink underline underline-offset-4">
                S&apos;entraîner : {practiceLabel(proof.topic_name, exercises)}
              </Link>
            </p>
          )}
        </div>
      )}

      <PrintSource path={demonstrationPath(proof.slug)} practicePath={proof.topic ? chapterPath(proof.topic) : null} />

      {(previous || next) && (
        <nav aria-label="Démonstrations voisines" className="mt-8 flex flex-wrap justify-between gap-4 text-sm">
          {previous ? (
            <Link href={demonstrationPath(previous.slug)} className="inline-flex min-h-10 items-center text-body hover:text-ink">
              ← {previous.title}
            </Link>
          ) : (
            <span />
          )}
          {next && (
            <Link href={demonstrationPath(next.slug)} className="inline-flex min-h-10 items-center text-body hover:text-ink">
              {next.title} →
            </Link>
          )}
        </nav>
      )}
    </article>
  );
}
