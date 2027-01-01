import type { Metadata } from "next";
import Image from "next/image";
import Link from "@/components/Link";

import { Icon } from "@/components/Icon";
import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { PageFigure } from "@/components/MathFigure";
import { OpenAtAnchor } from "@/components/OpenAtAnchor";
import { TextList } from "@/components/Texts";
import { type CourseNoteSummary, fetchCourseNotes, fetchDemonstrations } from "@/lib/api";
import { isFormulaSheet, notePath } from "@/lib/course-notes";
import { pdfPath, sheetPreview } from "@/lib/fiches-pdf";
import { plural } from "@/lib/labels";
import { insecables } from "@/lib/typography";

export const metadata: Metadata = {
  title: "Fiches de révision de maths en PDF : prépa et licence",
  description:
    "Formulaires, résumés de cours et démonstrations de maths à télécharger en PDF et à imprimer : MPSI, MP2I, PCSI, MP, PSI, licence. Gratuit, sans inscription.",
  alternates: { canonical: "/fiches-revision" },
};

type Group = { id: string; title: string; intro: string; notes: CourseNoteSummary[] };

/** Toutes les fiches en PDF sur une page : ce que cherchent les élèves (« fiche révision
 * maths prépa pdf »), et ce qu'ils s'envoient. */
export default async function RevisionSheetsPage() {
  const data = await Promise.all([fetchCourseNotes(), fetchDemonstrations()]);
  const [notes, proofs] = data.map((list) => list.filter((note) => note.published && pdfPath(note.slug)));
  const groups: Group[] = [
    {
      id: "formulaires",
      title: "Formulaires",
      intro: "Les formules à connaître par cœur, avec leurs conditions de validité.",
      notes: notes.filter((note) => isFormulaSheet(note)),
    },
    {
      id: "sup",
      title: "Résumés de cours de première année",
      intro: "MPSI, MP2I, PCSI et L1 : définitions, théorèmes avec leurs hypothèses exactes, méthodes et pièges.",
      notes: notes.filter((note) => note.cycle === "sup" && !isFormulaSheet(note)),
    },
    {
      id: "spe",
      title: "Résumés de cours de deuxième année",
      intro: "MP, PSI et L2 : réduction, séries, intégrales à paramètre, probabilités…",
      notes: notes.filter((note) => note.cycle === "spe" && !isFormulaSheet(note)),
    },
    {
      id: "licence",
      title: "Résumés de cours de licence (L3)",
      intro: "Topologie, intégrale de Lebesgue, groupes et anneaux, probabilités : le cours de L3, chapitre par chapitre.",
      notes: notes.filter((note) => note.cycle === "lic" && !isFormulaSheet(note)),
    },
    {
      id: "demonstrations",
      title: "Démonstrations",
      intro: "Les grands théorèmes prouvés pas à pas : énoncé, idée, démonstration complète.",
      notes: proofs,
    },
  ].filter((group) => group.notes.length > 0);

  return (
    <div className="page-wide">
      <JsonLd
        data={breadcrumb([
          ["Accueil", "/"],
          ["Fiches de révision en PDF", "/fiches-revision"],
        ])}
      />
      <PageFigure name="geometrie" />
      <h1>Fiches de révision en PDF</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">
        Formulaires, résumés de cours et démonstrations, à télécharger et à imprimer. C&apos;est gratuit et sans
        inscription, partage-les avec ta classe.
      </p>
      <p className="mt-4 max-w-[62ch] text-body">
        Chaque fiche renvoie, avec un QR code, à sa version en ligne et aux exercices du chapitre, que d&apos;autres
        étudiants corrigent.
      </p>
      <OpenAtAnchor />
      {/* La première partie ouverte montre à quoi ressemblent les fiches ; les autres se déplient. */}
      <div className="mt-12 divide-y divide-hairline border-y border-hairline">
        {groups.map((group, index) => (
          <details key={group.id} id={group.id} open={index === 0} className="plain group scroll-mt-20">
            <summary className="flex items-center gap-x-4 py-5">
              <h2 className="grow !text-2xl group-hover:text-accent-text">
                {group.title} <span className="font-sans text-base text-mute">{plural(group.notes.length, "fiche")}</span>
              </h2>
              <Icon name="chevron" size={20} className="shrink-0 text-mute transition-transform group-open:rotate-180" />
            </summary>
            <div className="pb-12">
              <p className="max-w-[62ch] text-body">{group.intro}</p>
              {group.notes.every((note) => sheetPreview(note.slug)) ? (
                <Sheets notes={group.notes} />
              ) : (
                <TextList
                  rows={group.notes.map((note) => ({
                    key: note.slug,
                    href: notePath(note),
                    title: note.title,
                    detail: note.programs,
                    action: <Pdf note={note} />,
                  }))}
                />
              )}
            </div>
          </details>
        ))}
      </div>
    </div>
  );
}

function Pdf({ note }: { note: CourseNoteSummary }) {
  return (
    <a
      href={pdfPath(note.slug)!}
      className="lien inline-flex min-h-8 items-center"
      data-umami-event="fiche-pdf"
      data-umami-event-fiche={note.slug}
    >
      PDF<span className="sr-only"> : {note.title}</span>
    </a>
  );
}

/** Les fiches telles qu'elles s'impriment : le haut de la première page, puis le titre. */
function Sheets({ notes }: { notes: CourseNoteSummary[] }) {
  return (
    <ul className="mt-7 grid grid-cols-2 gap-x-5 gap-y-9 sm:grid-cols-3 sm:gap-x-6 lg:grid-cols-5">
      {notes.map((note) => (
        <li key={note.slug} className="flex flex-col">
          <Link href={notePath(note)} className="group block grow">
            <Image {...sheetPreview(note.slug)!} alt="" sizes="(min-width: 1024px) 12rem, (min-width: 640px) 30vw, 45vw" className="fiche-apercu" />
            <span className="font-titre mt-3 block text-pretty leading-snug group-hover:!text-accent-text">
              {insecables(note.title)}
            </span>
          </Link>
          <span className="mt-1 block text-sm text-mute">
            <span className="block">{note.programs}</span>
            <Pdf note={note} />
          </span>
        </li>
      ))}
    </ul>
  );
}
