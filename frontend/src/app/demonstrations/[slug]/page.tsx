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
import { figureFor } from "@/lib/figures";
import { pageDescription, pageTitle } from "@/lib/seo";
import { chapterPath } from "@/lib/seo-pages";
import { SHARE_IMAGE, SITE_URL } from "@/lib/site";
import { insecables } from "@/lib/typography";

function describeProof(proof: { title: string; programs: string }) {
  return `${proof.title} : énoncé, idée de la preuve et démonstration complète, étape par étape (niveau ${proof.programs}).`;
}

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  const proof = await fetchCourseNote(slug).catch(nullOnError);
  if (!proof || proof.kind !== "demonstration") return { title: "Démonstrations" };
  // Titre et résumé choisis pour Google quand le texte en a (en-tête titre_seo, description).
  const title = pageTitle(
    ...(proof.seo_title ? [proof.seo_title] : [`${proof.title} : démonstration (${proof.programs})`]),
    `${proof.title} : démonstration`,
    proof.title,
  );
  const description = pageDescription(proof.description || describeProof(proof));
  const english = englishVersionOf(proof.slug);
  return {
    title,
    description,
    alternates: {
      canonical: demonstrationPath(proof.slug),
      // La version anglaise, quand la démonstration en a une : chaque langue déclare l'autre.
      ...(english ? { languages: { fr: demonstrationPath(proof.slug), en: english } } : {}),
    },
    openGraph: { title: typeof title === "string" ? title : title.absolute, description, url: demonstrationPath(proof.slug) },
    // Un brouillon n'est servi qu'à l'équipe ; il ne doit jamais être indexé.
    ...(proof.published ? {} : { robots: { index: false, follow: false } }),
  };
}

export default async function DemonstrationPage({ params }: Props) {
  const { slug } = await params;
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
  // Un visiteur voit l'invitation à s'entraîner ; un membre, le simple lien.
  const invite = !me && exercises > 0;
  const { previous, next } = neighbours(proofs, proof.slug);
  const parts = outline(proof.body);
  const status = proof.status ? PROOF_STATUS[proof.status] : null;

  return (
    <article className="print-sheet">
      <PageFigure name={figureFor(topics, proof.topic ? [proof.topic] : [])} />
      <p className="print-only text-sm text-mute">XiMaths, démonstrations</p>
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
      <Trail items={[{ href: "/demonstrations", label: "Démonstrations" }, ...(proof.topic_name ? [{ label: proof.topic_name }] : [])]} />
      <h1>{insecables(proof.title)}</h1>
      <p className="mt-5 text-lg text-body">
        {status ? `${status.label}, niveau` : "Niveau"} {proof.programs}
      </p>
      <Signature updatedAt={proof.updated_at} />
      {me?.is_staff && <CourseNoteReview slug={proof.slug} published={proof.published} noun="démonstration" />}

      <ExerciceDuChapitre topic={proof.topic} slug={proof.slug} />

      <SideColumn label="Sommaire et téléchargement" className="print-hidden mt-8">
        <Outline items={parts} />
        <div className="mt-6 flex flex-wrap items-start gap-3">
          <PdfLink slug={proof.slug} published={proof.published} />
          {proof.published && (
            <>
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
        <MathMarkdown headingIds={parts.map((part) => part.id)}>{frenchSpacing(proof.body)}</MathMarkdown>
      </div>

      {proof.topic && proof.topic_name && invite && (
        <PracticeInvite topic={proof.topic} topicName={proof.topic_name} exercises={exercises} slug={proof.slug} />
      )}
      <Livres topic={proof.topic} chapter={topics.find((topic) => topic.slug === proof.topic)?.parent ?? null} />
      <SeeAlso
        items={[
          ...notes.map((note) => ({ href: courseNotePath(note.slug), kind: "Cours", title: note.title })),
          ...(proof.topic && proof.topic_name && !invite
            ? [{ href: chapterPath(proof.topic), kind: "S'entraîner", title: practiceLabel(proof.topic_name, exercises) }]
            : []),
        ]}
      />

      <PrintSource path={demonstrationPath(proof.slug)} practicePath={proof.topic ? chapterPath(proof.topic) : null} />

      <Neighbours
        label="Démonstrations voisines"
        previous={previous && { href: demonstrationPath(previous.slug), title: previous.title }}
        next={next && { href: demonstrationPath(next.slug), title: next.title }}
      />
    </article>
  );
}
