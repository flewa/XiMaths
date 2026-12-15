import type { Metadata } from "next";
import Link from "next/link";

import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { englishNotes, englishPath } from "@/lib/english-notes";

const description =
  "Free maths formula sheets and proofs for university students: trigonometric identities, derivatives and integrals, and step-by-step proofs of the classic theorems of first-year analysis, algebra and number theory.";

export const metadata: Metadata = {
  title: "Maths formula sheets and proofs",
  description,
  alternates: { canonical: "/en", languages: { fr: "/rappels", en: "/en" } },
  openGraph: { title: "Maths formula sheets and proofs", description, url: "/en", locale: "en_US", alternateLocale: ["fr_FR"] },
};

export default function EnglishIndexPage() {
  const notes = englishNotes();
  const groups = [
    { id: "sheets", title: "Formula sheets", notes: notes.filter((note) => note.kind === "sheet") },
    { id: "proofs", title: "Proofs of classic theorems", notes: notes.filter((note) => note.kind === "proof") },
    { id: "articles", title: "Articles", notes: notes.filter((note) => note.kind === "article") },
  ].filter((group) => group.notes.length > 0);

  return (
    <div lang="en">
      <JsonLd data={breadcrumb([["XiMaths in English", "/en"]])} />
      <h1>Maths formula sheets and proofs</h1>
      <p className="mt-4 max-w-[65ch] text-lg text-body">
        Formula sheets and complete proofs for first- and second-year university maths, written by the XiMaths team.
        Each theorem comes with its exact hypotheses, the idea of the proof, the proof itself and the common mistakes.
      </p>
      <p className="mt-3 max-w-[65ch] text-sm text-mute">
        XiMaths is a French maths community: most of the site, including the exercises, is in French.{" "}
        <Link href="/rappels" lang="fr" hrefLang="fr" className="underline underline-offset-4 hover:text-ink">
          Version française
        </Link>
      </p>

      {groups.map((group) => (
        <section key={group.id} aria-labelledby={group.id} className="mt-10">
          <h2 id={group.id}>{group.title}</h2>
          <ul className="mt-4 space-y-3">
            {group.notes.map((note) => (
              <li key={note.slug}>
                <Link href={englishPath(note.slug)} className="font-medium text-ink underline underline-offset-4">
                  {note.title}
                </Link>
                <p className="mt-1 text-sm text-mute">{note.levels}</p>
              </li>
            ))}
          </ul>
        </section>
      ))}
    </div>
  );
}
