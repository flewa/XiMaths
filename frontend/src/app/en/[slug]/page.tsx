import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { MathMarkdown } from "@/components/MathMarkdown";
import { PageFigure } from "@/components/MathFigure";
import { primaryButtonClass } from "@/components/Form";
import { SideColumn } from "@/components/SideColumn";
import { Trail } from "@/components/Texts";
import { englishNote, englishNotes, englishPath, frenchPathOf, languages } from "@/lib/english-notes";
import { EDITORS, SITE_URL } from "@/lib/site";
import { pageDescription, pageTitle } from "@/lib/seo";
import { Signature } from "@/components/Signature";
import { insecables } from "@/lib/typography";

// Les textes anglais sont des fichiers du site : toutes les pages existent dès la construction.
export const dynamicParams = false;

export function generateStaticParams() {
  return englishNotes().map((note) => ({ slug: note.slug }));
}

const KIND_LABELS = { sheet: "Formula sheet", proof: "Proof", article: "Article" } as const;

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  const note = englishNote(slug);
  if (!note) return {};
  const description = pageDescription(note.description);
  return {
    title: pageTitle(note.title),
    description,
    alternates: { canonical: englishPath(note.slug), languages: languages(note) },
    openGraph: {
      title: note.title,
      description,
      url: englishPath(note.slug),
      type: "article",
      locale: "en_US",
      alternateLocale: ["fr_FR"],
    },
  };
}

export default async function EnglishNotePage({ params }: Props) {
  const { slug } = await params;
  const note = englishNote(slug);
  if (!note) notFound();
  const section = { sheet: "Formula sheets", proof: "Proofs", article: "Articles" }[note.kind];

  return (
    <article lang="en" className="print-sheet">
      <PageFigure name="accueil" />
      <JsonLd
        data={[
          breadcrumb([
            ["XiMaths in English", "/en"],
            [note.title, englishPath(note.slug)],
          ]),
          {
            "@context": "https://schema.org",
            "@type": "LearningResource",
            name: note.title,
            description: note.description,
            url: `${SITE_URL}${englishPath(note.slug)}`,
            inLanguage: "en",
            learningResourceType: KIND_LABELS[note.kind],
            educationalLevel: note.levels,
            isAccessibleForFree: true,
            translationOfWork: { "@type": "LearningResource", url: `${SITE_URL}${frenchPathOf(note)}`, inLanguage: "fr" },
            ...(note.updated ? { dateModified: note.updated } : {}),
            author: EDITORS,
            publisher: { "@type": "Organization", name: "XiMaths", url: SITE_URL },
          },
        ]}
      />
      <Trail label="Breadcrumb" items={[{ href: "/en", label: "XiMaths in English" }, { label: section }]} />
      <h1>{insecables(note.title)}</h1>
      <p className="mt-5 text-lg text-body">{note.levels}</p>
      <Signature updatedAt={note.updated} english />
      <SideColumn label="Contents" className="print-hidden mt-6">
        <p className="xl:text-sm">
          <Link href={frenchPathOf(note)} lang="fr" hrefLang="fr" className="lien">
            Version française
          </Link>
        </p>
      </SideColumn>

      <div className="course-note mt-12">
        <MathMarkdown>{note.body}</MathMarkdown>
      </div>

      <section aria-labelledby="practice" className="panneau print-hidden mt-16">
        <h2 id="practice">
          Practise with other students
        </h2>
        <p className="mt-2 max-w-[56ch] text-body">
          XiMaths is a free community for university and prépa maths students. You solve exercises by hand, upload a
          photo of your work, and three other students review it. The exercises and the community are in French.
        </p>
        <p className="mt-4 flex flex-wrap items-center gap-x-4 gap-y-2">
          <Link href="/exercices" lang="fr" className={primaryButtonClass}>
            Browse the exercises
          </Link>
          <Link href="/en" className="lien inline-flex min-h-10 items-center">
            More formula sheets and proofs
          </Link>
        </p>
      </section>
    </article>
  );
}
