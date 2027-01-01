import type { Metadata } from "next";
import Link from "@/components/Link";
import { notFound } from "next/navigation";

import { SideColumn, SideList } from "@/components/SideColumn";
import { PageFigure } from "@/components/MathFigure";
import { MathMarkdown } from "@/components/MathMarkdown";
import { DraftNotice, TextList } from "@/components/Texts";
import { fetchCourseNotes, fetchMe, fetchTopics, nullOnError } from "@/lib/api";
import { CONVENTIONS, CYCLES, courseNotePath, frenchSpacing, programList } from "@/lib/course-notes";
import { chapitreDe } from "@/lib/signes";

export const metadata: Metadata = {
  title: "Résumés de cours de maths : prépa et licence",
  description:
    "Les cours de maths de prépa (MPSI, PCSI, MP, PSI) et de licence, par chapitre : définitions, théorèmes avec leurs hypothèses exactes, formulaires et pièges.",
  alternates: { canonical: "/rappels" },
};

export default async function CourseNotesPage() {
  const [notes, me, topics] = await Promise.all([fetchCourseNotes(), fetchMe().catch(nullOnError), fetchTopics()]);
  // Rien de publié, et pas de l'équipe : la page n'existe pas encore pour ce visiteur.
  if (notes.length === 0) notFound();
  // L'équipe voit l'état de chaque fiche, brouillons compris.
  const review = me?.is_staff ?? false;
  const drafts = notes.filter((note) => !note.published).length;

  const cycles = CYCLES.map(({ cycle, label }) => ({
    id: `cycle-${cycle}`,
    label,
    notes: notes.filter((note) => note.cycle === cycle),
  })).filter((item) => item.notes.length > 0);

  return (
    <div className="page-wide">
      <PageFigure name="fonctions" />
      <h1>Cours</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">
        Le programme de prépa scientifique et de licence, chapitre par chapitre : définitions, théorèmes avec leurs
        hypothèses exactes, méthodes et pièges fréquents. De quoi revoir le cours avant d&apos;attaquer les exercices.
      </p>
      <SideColumn label="Années et fiches PDF" className="max-xl:mt-6">
        <SideList
          title="Années"
          wideOnly
          items={cycles.map((item) => ({ href: `#${item.id}`, label: item.label }))}
        />
        <p className="xl:mt-6 xl:text-sm">
          <Link href="/fiches-revision" className="lien">
            Toutes les fiches en PDF, à imprimer
          </Link>
        </p>
        <p className="mt-2 xl:text-sm">
          <Link href="/reviser" className="lien">
            Réviser un partiel, une colle, un concours
          </Link>
        </p>
      </SideColumn>
      {review && drafts > 0 && (
        <DraftNotice>
          {drafts} {drafts > 1 ? "fiches en brouillon, visibles" : "fiche en brouillon, visible"} de l&apos;équipe
          seulement. Ouvre une fiche, relis-la, puis publie-la depuis sa page.
        </DraftNotice>
      )}

      {cycles.map(({ id, label, notes: ofCycle }) => (
        <section key={id} aria-labelledby={id} className="mt-14">
          <h2 id={id} className="scroll-mt-20">
            {label}
          </h2>
          <TextList
            ordered
            rows={ofCycle.map((note) => ({
              key: note.slug,
              href: courseNotePath(note.slug),
              title: note.title,
              detail: note.topic_name,
              chapitre: chapitreDe(topics, note.topic),
              levels: programList(note),
              draft: review && !note.published,
            }))}
          />
        </section>
      ))}

      <section aria-labelledby="conventions" className="mt-16 max-w-[48rem]">
        <h2 id="conventions">Avant de lire</h2>
        <p className="mt-3 text-body">
          Chaque fiche indique les classes et les années de licence qu&apos;elle couvre : MPSI, MP2I, PCSI, MP, PSI, L1,
          L2 ou L3. Des fiches propres au master et aux prépas BCPST, ECG et B/L viendront ensuite ; leurs exercices
          sont déjà sur le site.
        </p>
        <details className="mt-4">
          <summary className="py-1.5 font-semibold text-ink-deep">Conventions communes aux fiches</summary>
          <div className="mt-2 text-body">
            <MathMarkdown>{frenchSpacing(CONVENTIONS)}</MathMarkdown>
          </div>
        </details>
      </section>
    </div>
  );
}
