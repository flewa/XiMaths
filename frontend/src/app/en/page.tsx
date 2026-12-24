import type { Metadata } from "next";
import Link from "next/link";

import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { SideColumn, SideList } from "@/components/SideColumn";
import { TextList } from "@/components/Texts";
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
    <div lang="en" className="page-wide">
      <JsonLd data={breadcrumb([["XiMaths in English", "/en"]])} />
      <h1>Maths formula sheets and proofs</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">
        Formula sheets and complete proofs for first- and second-year university maths, written by the XiMaths team.
        Each theorem comes with its exact hypotheses, the idea of the proof, the proof itself and the common mistakes.
      </p>
      <SideColumn label="Sections">
        <SideList
          title="Sections"
          wideOnly
          items={groups.map((group) => ({ href: `#${group.id}`, label: group.title }))}
        />
      </SideColumn>
      <p className="mt-4 max-w-[62ch] text-body">
        XiMaths is a French maths community: most of the site, including the exercises, is in French.{" "}
        <Link href="/rappels" lang="fr" hrefLang="fr" className="lien">
          Version française
        </Link>
      </p>

      {groups.map((group) => (
        <section key={group.id} aria-labelledby={group.id} className="mt-14">
          <h2 id={group.id} className="scroll-mt-20">
            {group.title}
          </h2>
          <TextList
            rows={group.notes.map((note) => ({
              key: note.slug,
              href: englishPath(note.slug),
              title: note.title,
              detail: note.levels,
            }))}
          />
        </section>
      ))}
    </div>
  );
}
