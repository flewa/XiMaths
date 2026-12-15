import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { MathMarkdown } from "@/components/MathMarkdown";
import { primaryButtonClass } from "@/components/Form";
import { englishNote, englishNotes, englishPath, frenchPathOf, languages } from "@/lib/english-notes";
import { SITE_URL } from "@/lib/site";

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
  return {
    title: note.title,
    description: note.description,
    alternates: { canonical: englishPath(note.slug), languages: languages(note) },
    openGraph: {
      title: note.title,
      description: note.description,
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
            publisher: { "@type": "Organization", name: "XiMaths", url: SITE_URL },
          },
        ]}
      />
      <nav aria-label="Breadcrumb" className="text-sm text-mute">
        <Link href="/en" className="hover:text-ink">
          XiMaths in English
        </Link>{" "}
        / {section}
      </nav>
      <h1 className="mt-3">{note.title}</h1>
      <p className="mt-3 text-mute">{note.levels}</p>
      <p className="print-hidden mt-3 text-sm">
        <Link href={frenchPathOf(note)} lang="fr" hrefLang="fr" className="text-body underline underline-offset-4 hover:text-ink">
          Version française
        </Link>
      </p>

      <div className="course-note mt-8">
        <MathMarkdown>{note.body}</MathMarkdown>
      </div>

      <section aria-labelledby="practice" className="print-hidden mt-10 rounded-2xl border border-hairline bg-surface-soft px-5 py-5">
        <h2 id="practice" className="text-lg font-semibold text-ink">
          Practise with other students
        </h2>
        <p className="mt-2 text-body">
          XiMaths is a free community for university and prépa maths students. You solve exercises by hand, upload a
          photo of your work, and three other students review it. The exercises and the community are in French.
        </p>
        <p className="mt-4 flex flex-wrap items-center gap-x-4 gap-y-2">
          <Link href="/exercices" lang="fr" className={primaryButtonClass}>
            Browse the exercises
          </Link>
          <Link href="/en" className="inline-flex min-h-8 items-center text-sm text-body underline underline-offset-4 hover:text-ink">
            More formula sheets and proofs
          </Link>
        </p>
      </section>
    </article>
  );
}
